---
type: "source"
tags:
  - "CaseStudy/data-agent"
  - "AI-Agent/tool-calling"
  - "RAG/retrieval"
summary: "NVIDIA 开源 Auto Ontology（Apache 2.0），从企业元数据自动编译可追溯业务本体并通过 MCP/CLI/REST API 暴露给 Agent，在 BIRD-Interact 与 BEAVER Text-to-SQL 交互评测中排名第一。"
sources:
  - "raw/articles/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md"
updated: "2026-12-02"
---

# NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent

## 来源信息

- **标题**：NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent
- **作者**：winkrun（微信公众号：AI工程化）
- **发布时间**：2026-11-29 19:55（剪藏于 2026-11-30）
- **原文链接**：[微信公众号](https://mp.weixin.qq.com/s/IWenqgvP2isfRskbANznFQ)
- **开源仓库**：[NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology)（Apache 2.0 许可证）

## 核心要点

1. **定位与基准表现**：[[entities/实体_NVIDIA|NVIDIA]] 开源的 [[entities/实体_Auto_Ontology|Auto Ontology]] 能够从企业数据库元数据自动生成业务本体，回答六个核心问题——业务概念是什么意思、存在哪张表、怎么关联、怎么计算、来自哪里、能不能信。其在 **BIRD-Interact** 和 **BEAVER** 两个聚焦模糊输入与脏乱大库的 [[concepts/概念_Text2SQL_自然语言转SQL|Text-to-SQL]] 交互评测中均排名第一；越是问题模糊、数据源杂乱、口径冲突或上下文装不下整本文档的场景越有效（若是单一建模良好的库与固定问题，直接写 SQL 即可）。

![Auto Ontology 概览与核心能力](https://mmbiz.qpic.cn/sz_mmbiz_jpg/rY5icXvTTrJ9VLgO4aibGZNGRclSDXoF1OB0wsG7ic3G8Bbhn8V5Q1UDMgyv670iadmlNfuFPNcEpPAywpagCLNHYqp5hKVUQWJIybzJIJaqOAM/640?wx_fmt=jpeg#imgIndex=0)

2. **混合编译阶段（SQL/规则 + 模型）**：生成阶段读取表、列、键、视图与历史查询，为表和列建立向量索引、做值分布画像（profile）、挖掘外键候选与桥表、撰写列描述并分组术语，推断的链接需经数据确认。架构上明确区分确定性 SQL/规则步骤与模型调用步骤，而非全交由模型猜测。编译结果存储在 **Postgres + pgvector** 中，支持按 Apache Ossie 的 YAML 格式导入导出（Wide World Importers 示例编译产出 31 个术语）。

![Auto Ontology 编译与回答两阶段流程](https://mmbiz.qpic.cn/sz_mmbiz_png/rY5icXvTTrJicRE6SVOM13wFYgWIOibKTd18MpwJWxJm7ET1GyF88wj8yx4ueicts5WZ7xtIRU9Y05PXuIwJZeUul2jhEFiaxGwc9cKRT2cJNu7k/640?wx_fmt=png#imgIndex=1)

3. **可回答性前置校验与确定性工具循环**：回答前先调用 `check_answerable` 判断本体是否覆盖问题（例如询问广告支出回报率时覆盖度仅 0.5 且无 `ad spend` 术语，Agent 会直接告知数据缺失并询问是否换题或接入其他数据源）。随后进入单步工具选择循环：`retrieve` 按语义和名称检索概念、列、指标与 join 路径；`run_sql` 查询存储值或测试草稿，执行前将表名、列名与 catalog 对照校验；`submit` 提交最终查询与解释，出错则返回模型修复。除可选的 `predict` 预测功能外，这些工具本身不调用语言模型；达到工具调用上限仍未通过校验时直接报告无法回答。

![可回答性判断与系统交互界面](https://mmbiz.qpic.cn/sz_mmbiz_png/rY5icXvTTrJ98f5bJ8j5UDnfFVBsicab6QpH495swX3X3sUfk7FygS80NFomGrlgJdotLtY9A3jichwo986XjR7u6mDU5R6LnJ9Y5A8dwwGOn0/640?wx_fmt=png#imgIndex=2)

4. **微服务部署架构与模型/数据源生态**：系统包含 Next.js 前端与 API 网关（3000 端口）、FastAPI 后端（3001，建议内网）、ingestion 服务（3002，接口无鉴权，建议内网）、MCP server（3003）以及 Postgres + pgvector（连接凭证可选存 HashiCorp Vault）。模型分为四个角色，默认走 NVIDIA NIM（REASONING 与 NON_REASONING 使用 `nemotron-3.5-lightning-30b-a3b`，EMBED 使用 `embed-1b`，RERANK 使用 `rerank-8b`），支持切换自托管 NIM 或任意 OpenAI 兼容端点。连接器支持 11 种数据源（含 PostgreSQL、MySQL、Databricks、Snowflake、ClickHouse、Trino、BigQuery 等；DuckDB 与 SQLite 仅支持连接串）。

5. **三种 Agent 对接方式与增量维护**：
   - **MCP Server**：提供只读工具（`check_readiness`、`search_terms`、`get_term`、`check_answerable`、`ask_question` 等），用户需先登录并携带各自权限调用，兼容 Cursor 与 Claude Desktop（参见 [[concepts/概念_MCP协议|MCP 协议]]）。
   - **REST API**：通过 `POST /api/chat/completions`（`x-api-key` 认证）返回 SSE 流，`result` 事件携带答案与 `sql_code`。
   - **Agent Skills**：内置 3 个 Skill，分别负责安装、建模认证与提问验证。
   - **增量演化**：认证修正与使用反馈会折回本体；每次重新编译除语义外键的 join 会重新选择外，其余人工编辑均予以保留。

## 关联实体与概念

- [[entities/实体_NVIDIA|NVIDIA]]
- [[entities/实体_Auto_Ontology|Auto Ontology]]
- [[concepts/概念_Data_Agent_数据智能体|Data Agent 数据智能体]]
- [[concepts/概念_Text2SQL_自然语言转SQL|Text2SQL 自然语言转SQL]]
- [[concepts/概念_AI_Ready_Data_AI就绪数据|AI-ready data (AI就绪数据)]]
- [[concepts/概念_MCP协议|MCP 协议]]

> 📎 **物理文献**：[[raw/articles/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md]]
