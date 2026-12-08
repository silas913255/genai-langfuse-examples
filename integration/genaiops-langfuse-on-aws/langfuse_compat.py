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


# ---- Langfuse v4 events_only: /api/public/traces is gone. Rebuild "traces" from observations. ----
class _TraceView:
    """Looks like a v2 trace object (id/input/output/...) built from the root observation."""
    def __init__(self, obs):
        self._obs = obs
        self.id = _get(obs, "trace_id")
    def __getattr__(self, k):
        return _get(self._obs, k)


def _get(o, k):
    if isinstance(o, dict):
        return o.get(k, o.get({"trace_id": "traceId", "parent_observation_id": "parentObservationId",
                               "start_time": "startTime", "session_id": "sessionId"}.get(k, k)))
    return getattr(o, k, None)


class _Page:
    def __init__(self, data):
        self.data = data


def list_traces(page=1, limit=50, name=None, session_id=None, user_id=None, tags=None,
                from_timestamp=None, to_timestamp=None, **_):
    """Drop-in replacement for v2 `langfuse.fetch_traces(...)` on Langfuse v4 servers.
    Filters on the root observation name (v4 stores trace name on the root span)."""
    import json as _json
    if page and page > 1:
        return _Page([])
    flt = []
    if name:
        flt.append({"type": "string", "column": "name", "operator": "=", "value": name})
    if user_id:
        flt.append({"type": "string", "column": "userId", "operator": "=", "value": user_id})
    kw = {"fields": "core,basic,io", "limit": 1000}
    if flt:
        kw["filter"] = _json.dumps(flt)
    obs = get_client().api.observations.get_many(**kw).data or []
    roots = {}
    for o in obs:
        tid = _get(o, "trace_id")
        if not tid:
            continue
        if _get(o, "parent_observation_id") is None or tid not in roots:
            roots[tid] = o
    out = list(roots.values())
    def _ts(o):
        t = _get(o, "start_time")
        try:
            return t.timestamp()
        except Exception:
            return 0
    if from_timestamp is not None:
        out = [o for o in out if _ts(o) == 0 or _ts(o) >= from_timestamp.timestamp()]
    if to_timestamp is not None:
        out = [o for o in out if _ts(o) == 0 or _ts(o) <= to_timestamp.timestamp()]
    out.sort(key=_ts, reverse=True)
    return _Page([_TraceView(o) for o in out[: (limit or len(out))]])
