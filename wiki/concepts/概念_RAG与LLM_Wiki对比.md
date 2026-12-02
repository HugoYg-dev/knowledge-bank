---
type: concept
tags:
- AI-Agent/skill
summary: RAG（检索增强生成） 与 LLM Wiki（大模型维基范式） 是当前 AI 知识管理与应用的两大技术路线，二者非简单的取代关系，而是适用场景与本质思维的不同。
sources:
- wiki/sources/Claude Code与Obsidian飞书知识库搭建实践.md
- wiki/sources/Karpathy推文引发的LLM_Wiki知识库搭建实践.md
- wiki/sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md
- "wiki/sources/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md"
updated: '2026-12-02'
aliases:
- RAG vs LLM Wiki
- RAG与LLM Wiki对比
- 写时编译 vs 读时推理
---
# 概念：RAG 与 LLM Wiki 对比

## 定义与核心差异

**RAG（检索增强生成）** 与 **LLM Wiki（大模型维基范式）** 是当前 AI 知识管理与应用的两大技术路线，二者非简单的取代关系，而是适用场景与本质思维的不同。

| 对比维度 | RAG（检索增强生成） | LLM Wiki（大模型维基） |
|---|---|---|
| **核心适用场景** | 几万份合同、几千份技术文档的**大规模精确检索** | 持续阅读学习、记笔记、概念沉淀与**个人/团队知识积累** |
| **工作发生时机** | **查询时（Query-time）**：临时切块检索、现场拼凑回答 | **摄入时（Ingestion-time）**：预先结构化拆解、编译与链接 |
| **知识复利效应** | **零积累**：每次查询从零开始，搜完即散 | **高复利**：新素材自动关联既有概念，网络越密价值越大 |
| **存储与依赖** | 依赖外部向量数据库与 Embedding 服务（基建成本高） | 仅需本地文件夹与 Markdown 纯文本（零基建依赖） |
| **底层思维方式** | 被动检索：“我有一堆文档，AI 帮我搜” | 主动编译：“AI 帮我整理与链接知识，我随时看” |

## 量化基准与经济回本线（Anthropic `knowledge-wiki` 实证，2026-11）

在 [[entities/实体_Anthropic|Anthropic]] 开源的 [[entities/实体_knowledge-wiki|knowledge-wiki]]（Squarespace 并购 SEC 语料，2.8 MB，21 道尽调题 × 27 轮评测）中，两种路线的算力经济差异得到量化验证：
- **准确率与单次成本**：Haiku 5.5 查预编译 Wiki 得分 **91.9 ± 0.7**（单次 **$0.0056**），仅比 Sonnet 5.5 搜原文（**92.8 ± 0.5**，**$0.086**）低 0.9 分，单次答题成本降低约 **15 倍**；且显著优于 Haiku 5.5 自行搜原文（**88.9 ± 0.6**，**$0.0066**）。
- **建库摊销回本线**：一次全量编译建库成本均值约 **$19**（实跑一轮 $16.02，其中第 3 阶段交叉核验占 71.8%），以 Haiku 查 Wiki 替代 Sonnet 搜原文约 **240 问回本**。
- **工程红线**：高频实时变动文档（建库难以回本）、单文件超 100 KB 的超大实体、零容错数据（并发写最忙共享页存在约 5% 覆写丢行率）以及 ZDR/HIPAA 强合规场景仍不适合直接套用该编译式架构。

## 来源与参考

- [[Claude Code与Obsidian飞书知识库搭建实践]]
- [[sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍]]
- [[概念_LLM_Wiki范式]]