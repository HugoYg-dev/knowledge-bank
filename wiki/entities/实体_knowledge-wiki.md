---
type: "entity"
tags:
  - "RAG/retrieval"
  - "AI-Agent/memory"
  - "AI-Agent/multi-agent"
  - "AI-Agent/context-engineering"
summary: "Anthropic 在 claude-quickstarts 开源的 Managed Agents 知识库示范项目，采用四阶段多 Agent 将原始文档预编译为带来源与冲突标记的 Markdown Wiki，使 Haiku 5.5 查库成本降至 Sonnet 搜原文的 1/15。"
sources:
  - "wiki/sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md"
updated: "2026-12-02"
---

# 实体：knowledge-wiki

## 基本信息

- **开发者**：[[entities/实体_Anthropic|Anthropic]]
- **开源位置**：`anthropics/claude-quickstarts` — `managed-agents/knowledge-wiki`
- **运行底座**：Claude Managed Agents（Beta），核心依赖 **Memory Store** 与 **Dynamic Workflows**。

## 核心机制与流水线

- **Agent Knowledge 格式**：以“写时编译”取代传统向量 RAG 的“读时推理”，通过按实体建页（YAML 归并别名）、双链（wikilinks）、`[source | as-of]` 来源与时间邮戳、`valid_to` 历史封存及 `CONFLICT` 冲突明牌保留事实脉络。
- **四阶段单 Session 流水线**（Lead Agent `wiki-builder` 用 Sonnet 5.5 编排，其余均用 Haiku 5.5）：
  1. `wiki-extractor`（25 并行）：按 `_schema.md` 初轮抽取事实；
  2. `wiki-resolver`（1 线程）：定向消解高优先级开放问题（默认上限 10 个，无解标 `CONFIRMED UNRESOLVABLE`）；
  3. `wiki-analyzer`（25 并行）：对照原文交叉复核、打通双链与生成 `escalations.md`（占总构建成本约 71.8%）；
  4. `wiki-organizer`（1 线程独占）：合并重复页、规范命名并更新 `_index.md` 与 `SKILL.md`。
- **工程防呆与边界**：包含残缺语料熔断、写后回读乐观并发协议（最忙共享页存在约 5% 覆写丢行率）、问答阶段 `read_only` 只读挂载、前 60 行摘要省 Token 排版，以及 Lead 隔离原文的沙箱约束；受限于 Memory Store 单文件 100 KB 上限且暂不支持 ZDR/HIPAA 合规。

## 基准表现（Squarespace 并购 SEC 语料，2026-11 来源）

- 2.8 MB 语料（8 份 SEC 公告 + 2 份合成冲突文件）构建实跑耗时约 17 分钟、费用 **$16.02**（基准 27 轮均值约 **$19**），产出 212 个 Markdown 文件。
- **Claude Haiku 5.5 查 Wiki** 得分 **91.9 ± 0.7**（单次 **$0.0056**），逼近 **Sonnet 5.5 搜原文**（**92.8 ± 0.5**，**$0.086**），成本降低约 **15 倍**，约 **240 问**回本。

## 关联与来源

- [[entities/实体_Anthropic|Anthropic]]
- [[concepts/概念_LLM_Wiki范式|LLM Wiki 范式]]
- [[concepts/概念_RAG与LLM_Wiki对比|RAG 与 LLM Wiki 对比]]
- [[concepts/概念_Dreaming_智能体离线记忆整理|Dreaming 智能体离线记忆整理]]
- [[sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍|传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍]]
