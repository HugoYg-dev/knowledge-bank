---
type: "entity"
tags:
  - "CaseStudy/data-agent"
  - "AI-Agent/tool-calling"
  - "RAG/retrieval"
summary: "NVIDIA 开源的企业元数据自动本体编译与 Agent 暴露工具（Apache 2.0），通过混合规则与模型编译生成 Postgres+pgvector 本体并在 BIRD-Interact 与 BEAVER 评测中排名第一。"
sources:
  - "wiki/sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md"
updated: "2026-12-02"
---

# 实体：Auto Ontology

## 基本信息

- **开发者**：[[entities/实体_NVIDIA|NVIDIA]]
- **开源仓库**：`https://github.com/NVIDIA/auto-ontology`（Apache 2.0 许可证）
- **核心定位**：面向企业数据仓库的自动本体生成与查询暴露系统，回答业务概念的含义、所在表、关联路径、计算口径、数据来源及可信度六个核心问题。

## 核心技术特性

- **两阶段混合架构**：
  - **编译阶段**：读取表、列、键、视图与查询历史，结合确定性 SQL/规则步骤与 LLM 推理，完成向量索引、值分布画像、外键候选与桥表发现、列描述与术语分组，产出存储于 Postgres + pgvector，支持 Apache Ossie YAML 导入导出（Wide World Importers 示例编译产出 31 个术语）。
  - **回答阶段**：前置 `check_answerable` 评估本体覆盖度（未覆盖直接拒答并提示原因），随后进入 `retrieve`、`run_sql`（对照 catalog 校验表名列名）与 `submit` 的确定性工具循环。
- **微服务与生态集成**：包含 Next.js 前端与网关（3000）、FastAPI 后端（3001）、ingestion 服务（3002）、只读 MCP Server（3003）及 Postgres + pgvector；默认接入 NVIDIA NIM（`nemotron-3.5-lightning-30b-a3b`、`embed-1b`、`rerank-8b`），支持 11 种主流数仓连接器（PostgreSQL、MySQL、Databricks、Snowflake、ClickHouse、Trino、BigQuery 等）。
- **Agent 对接与增量演进**：提供只读 [[concepts/概念_MCP协议|MCP]] 工具（携带登录用户权限，兼容 Cursor 与 Claude Desktop）、SSE REST API（`POST /api/chat/completions`）及 3 个 Agent Skill；重新编译时除语义外键 join 重新选择外，其余人工认证与编辑均保留。

## 基准表现

- 在聚焦模糊输入与脏乱大库问答准确率的 **BIRD-Interact** 与 **BEAVER** Text-to-SQL 交互评测中均排名第一（来源：2026-11-29 公开资料）。

## 关联与来源

- [[entities/实体_NVIDIA|NVIDIA]]
- [[concepts/概念_Data_Agent_数据智能体|Data Agent 数据智能体]]
- [[concepts/概念_Text2SQL_自然语言转SQL|Text2SQL 自然语言转SQL]]
- [[concepts/概念_AI_Ready_Data_AI就绪数据|AI-ready data (AI就绪数据)]]
- [[sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent|NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent]]
