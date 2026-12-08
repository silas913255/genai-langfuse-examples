<<<<<<< HEAD
# GenAIOps - 使用 Amazon Bedrock 和 Langfuse 实现生成式 AI 应用的可观测性

## 欢迎

本动手 workshop 将教你如何使用 Amazon Bedrock 和 Langfuse 为生成式 AI 应用实现全面的可观测性。随着企业将生成式 AI 部署到生产环境，完善的可观测性、监控和评估对于理解模型行为、识别性能瓶颈以及确保质量稳定至关重要。

## 你将学到什么

通过五个循序渐进的实验，你将获得生成式 AI 可观测性的实践经验——从追踪基础交互到监控生产级 Agent。你将学习追踪 LLM 交互、高效管理提示词、系统地评估模型输出，并放心地监控 AI Agent。

## 关键技术

- **Amazon Bedrock**：完全托管的服务，通过统一 API 提供基础模型访问，包括 Nova Pro、Lite 和 Micro 模型，并内置 Knowledge Base、Guardrails 和 Agent 等能力
- **Langfuse**：开源 LLM 工程平台，为 AI 应用提供全面的可观测性、追踪、提示词管理和评估能力
- **RAGAS**：用于评估 RAG 管道的框架，使用基于 LLM 的指标，无需人工标注的标准答案数据
- **Strands Agents**：采用模型驱动方式构建 AI Agent 的开源 SDK，开发者只需定义提示词和工具，由 LLM 负责规划和编排
- **Model Context Protocol (MCP)**：开放标准，为 AI 系统连接外部数据源和工具提供通用接口
- **Amazon Bedrock AgentCore**：用于部署和运行 AI Agent 的基础设施，提供无服务器运行时、自动扩缩容、会话隔离和企业级安全控制

## 前提条件

- 拥有 Amazon Bedrock 及相关服务相应权限的 AWS 账户（workshop 讲师可能会提供临时账户）
- 具备 Python 编程基础
- Python 3.9+
- Langfuse 实例（自托管或云端）
- 已启用以下模型的访问权限：
  - Amazon Nova 模型（Pro、Lite、Micro）
  - Cohere Embed 模型
  - Claude 模型（可选）

**预计完成时间**：全部五个实验约 3-4 小时
## 设置

### 1. 环境配置

复制示例环境文件并配置 Langfuse 凭证：

```bash
cp .env.example .env
```

编辑 `.env`，填入你的 Langfuse 凭证：

```
LANGFUSE_PUBLIC_KEY=pk-lf-your-actual-public-key
LANGFUSE_SECRET_KEY=sk-lf-your-actual-secret-key
LANGFUSE_HOST=https://your-langfuse-instance.com
```

> **重要**：从 Langfuse 门户复制凭证时请注意，较新版本的 Langfuse 显示的是 `LANGFUSE_BASE_URL`。但这些实验使用的是较旧版本的 Langfuse 库，需要的是 `LANGFUSE_HOST`。请在 `.env` 文件中使用 `LANGFUSE_HOST` 而非 `LANGFUSE_BASE_URL`。值（URL）保持不变，只是变量名不同。

### 2. 安装依赖

每个实验都有各自的依赖要求。请按照 Jupyter Notebook 中的说明安装依赖。

## 实验

### Lab 1：使用 Amazon Bedrock 和 Langfuse 进行追踪与提示词管理
**位置**：`lab1/lab1-langfuse-basics.ipynb`

聚焦于使用 Langfuse 和 Amazon Bedrock 进行追踪与提示词管理的核心内容：
- 通过全面的埋点追踪和调试基于 LLM 的工作流
- 为 Bedrock Nova 模型管理和优化提示词
- 使用内置指标监控提示词性能和输出质量
- 单轮与多轮对话
- 多模态能力（文本 + 图像）
- 通过函数调用使用工具
- 提示词版本控制与管理

**你将构建**：对提示词设计、管理和 LLM 交互追踪的理解

### Lab 2：使用 Amazon Bedrock 和 Langfuse 实现检索增强生成
**位置**：`lab2/lab2-rag-langfuse.ipynb`

探索结合 Bedrock LLM 的 RAG 技术，实现上下文感知和知识增强：
- 使用 Bedrock Knowledge Bases 搭建 RAG 管道
- 使用 Langfuse 监控和追踪 RAG 管道性能
- 使用 RAGAS 指标（Faithfulness、Response Relevancy、Context Precision）进行评估
- 将评估结果关联到 Trace
- 实施评分策略：逐条 Trace 评分与抽样评分

**你将构建**：具备监控和评估能力的完整 RAG 管道

### Lab 3：使用 Amazon Bedrock Guardrails 和 Langfuse 进行生成式 AI 评估
**位置**：`lab3/`

深入了解生成式 AI 应用的评估：
- **Lab 3.1**：实现基于指标和 LLM-as-a-judge 的评估方法
- **Lab 3.2**：集成 Bedrock Guardrails 以满足伦理和安全标准
  - 内容过滤
  - PII 检测与脱敏
  - 提示词注入防护
  - 拒绝主题限制
- 使用 Langfuse 监控和分析性能
- 跟踪关键质量指标

**你将构建**：带有安全 Guardrails 的评估框架

### Lab 4：使用 Langfuse 实现 Strands Agent 的可观测性
**位置**：`lab4/lab4-langfuse-strands-mcp.ipynb`

使用 Strands Agent 框架探索具备全面可观测性的 Agentic AI：
- 构建将基础模型连接到 AWS 服务的智能 AWS 助手
- 为 Agentic AI 系统实现端到端可观测性
- 配置不同类型的 Agent 工具：内置工具、自定义工具和 MCP 工具
- 通过全面追踪监控、调试和优化 Agent 性能

**你将构建**：具备 Langfuse 可观测性的 Agentic AI

### Lab 5：使用 AgentCore 进行生产环境 Agent 部署
**位置**：`lab5/lab5-langfuse-agentcore.ipynb`

通过三个循序渐进的练习，将 AI Agent 部署到 Amazon Bedrock AgentCore Runtime：
- 使用 AgentCore 的无服务器运行时部署 Agent，支持自动扩缩容
- 配置双重可观测性：AgentCore Observability 与 Langfuse 集成
- 使用 Strands 框架开发自定义工具
- 通过 Model Context Protocol 集成外部服务
- 通过 CloudWatch GenAI Observability 仪表板和 Langfuse Trace 监控性能

**你将构建**：具备全面可观测性和安全控制的企业级 Agent 部署

## 区域配置

所有实验均使用 `us-west-2` 区域。Nova 模型通过跨区域推理（CRIS）访问，使用 `us.` 前缀（例如 `us.amazon.nova-pro-v1:0`）。

## 故障排查

### Langfuse 连接问题
- 检查 `.env` 文件中的凭证
- 确认 `langfuse.auth_check()` 返回 `True`
- 确保 Langfuse 主机 URL 可访问

### 模型访问错误
- 在 [Bedrock 模型访问控制台](https://console.aws.amazon.com/bedrock/home#/modelaccess)中确认模型访问权限
- 确认区域设置为 `us-west-2`
- 通过 `list_inference_profiles()` 确认 Nova 模型可用

### Knowledge Base 设置
- 确保具备 OpenSearch Serverless 的 IAM 权限
- 检查 S3 存储桶权限
- 检查数据源同步状态

## 你将构建什么

完成本 workshop 后，你将获得构建具备生产就绪可观测性的完整生成式 AI 应用的实践经验：
- 捕获 AI 应用执行每一步的追踪
- 带有版本控制和性能跟踪的系统化提示词管理
- 使用自动化指标和 LLM-as-judge 方法评估模型输出
- 防止有害输出的安全 Guardrails
- 处理复杂多步骤任务的自主 Agent
- 具备企业级安全与监控的生产环境 Agent 部署

## 资源

- [Langfuse 文档](https://langfuse.com/docs)
- [Amazon Bedrock 用户指南](https://docs.aws.amazon.com/bedrock/latest/userguide/)
- [RAGAS 文档](https://docs.ragas.io/)
- [Bedrock Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html)
- [Strands Agents GitHub](https://github.com/awslabs/strands)
- [Model Context Protocol](https://modelcontextprotocol.io/)

---

**准备好了吗？** 从 Lab 1 开始，学习追踪与提示词管理的基础知识。
=======
# genai-langfuse-examples
>>>>>>> 0e0a154fffc464d04b11a8096c0d6d9f67282399
