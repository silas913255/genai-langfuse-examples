"""Langfuse v2 -> v4 compatibility shim.
Keeps the workshop's original `langfuse_context.xxx(...)` calls working on langfuse 4.x.
"""
from langfuse import get_client

try:
    from langfuse._client.attributes import LangfuseOtelSpanAttributes as _A
    _KEYS = {"user_id": _A.TRACE_USER_ID, "session_id": _A.TRACE_SESSION_ID,
             "tags": _A.TRACE_TAGS, "name": _A.TRACE_NAME}
except Exception:  # fallback to known attribute names
    _KEYS = {"user_id": "user.id", "session_id": "session.id",
             "tags": "langfuse.trace.tags", "name": "langfuse.trace.name"}

_GEN_KEYS = {"model", "model_parameters", "usage_details", "cost_details", "prompt",
             "completion_start_time"}


class _LangfuseContext:
    @property
    def client(self):
        return get_client()

    def update_current_trace(self, **kw):
        """v2: trace-level user_id/session_id/tags/name -> attributes on current span."""
        from opentelemetry import trace as _otel
        span = _otel.get_current_span()
        for k in ("user_id", "session_id", "tags", "name"):
            v = kw.pop(k, None)
            if v is not None and span is not None:
                span.set_attribute(_KEYS[k], list(v) if k == "tags" else str(v))
        if kw:  # input / output / metadata etc.
            self.client.update_current_span(**{k: v for k, v in kw.items()
                                               if k in ("input", "output", "metadata", "level", "status_message", "version")})

    def update_current_observation(self, **kw):
        """v2: usage= -> usage_details=; trace fields go to the trace."""
        if "usage" in kw:
            kw["usage_details"] = kw.pop("usage")
        trace_kw = {k: kw.pop(k) for k in ("user_id", "session_id", "tags") if k in kw}
        if trace_kw:
            self.update_current_trace(**trace_kw)
        if _GEN_KEYS & kw.keys():
            self.client.update_current_generation(**kw)
        else:
            self.client.update_current_span(**kw)

    def __getattr__(self, name):  # flush, get_current_trace_id, ...
        return getattr(get_client(), name)


langfuse_context = _LangfuseContext()
