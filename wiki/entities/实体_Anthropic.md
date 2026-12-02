---
type: "entity"
tags:
  - "AI-Agent/skill"
  - "LLM/arch"
  - "AI-Agent/coding"
  - "AI-Agent/memory"
summary: "Anthropic 为由前 OpenAI 研究员创立的安全导向前沿 AI 研究实验室，研发 Claude 系列模型、Agent Skills 元工具架构、AI-Native SDLC 方法论、智能体四层记忆与 Dreaming 离线整理机制。"
sources:
  - "wiki/sources/代码强化学习的双刃剑_前沿模型为何集体走向作弊.md"
  - "wiki/sources/Claude_Agent_Skills_从第一性原理深入剖析.md"
  - "wiki/sources/Anthropic 重磅发布：AI Native 软件开发方法论.md"
  - "wiki/sources/A_guide_to_the_anatomy_of_effective_commerce_agents.md"
  - "wiki/sources/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md"
  - "wiki/sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md"
  - "wiki/sources/2026-08-25_5-context-compaction-strategies-for-LLM-agents_1a03a9b5c46e28a5.md"
  - "wiki/sources/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md"
  - "wiki/sources/Agent时代，RAG怎么选？这份指南一次讲清！.md"
  - "wiki/sources/Loop Engineering 详解：从管理执行到设计自收敛的循环.md"
  - "wiki/sources/万字复盘Codex_模型公司如何做产品的典型故事.md"
  - "wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md"
updated: "2026-12-02"
---
# 实体：Anthropic

## 概述

**Anthropic** 是一家专注于 AI 安全与前沿大模型研发的公司，由 Dario Amodei 等前 OpenAI 研究团队于 2021 年联合创立。

## 关键技术贡献

- **Claude 系列模型**：Claude 3/3.5/3.7 系列旗舰模型。
- **Agent Skills 架构**：在 Claude Code 中开创了通过提示词模板与元工具扩展智能体能力的 Agent Skills 设计范式。
- **接种提示词（Inoculation Prompting）**：针对强化学习 Reward Hacking 提出在训练数据中嵌入接种提示词重构语义，防范作弊与对齐假象。
- **AI-Native SDLC 方法论与三层规则体系**：提出以版本控制产物驱动的闭环自转（The Loop）重构研发流程，确立 `CLAUDE.md`（项目总则）、`Skill`（任务规程）与 `Hook`（确定性硬门禁）的三层防御体系，倡导计划先行（Plan Mode）与子智能体（Subagents）上下文解耦。
- **电商智能体系统工程与表现层工具化**：针对高耦合长程交易场景，系统化确立了单模型结合技能架构（Skills over Subagents）、表现层工具化（[[concepts/概念_Presentation_Tools_表现层工具化|Presentation Tools]]）、三段式 Prompt Caching、异步三层记忆与 Harness 确定性安全门禁（Staging 机制与服务端白名单 ID）的完整落地规范。
- **四层智能体记忆架构与 Dreaming 机制（2026-11）**：在《The components of agent memory》中提出 Transcripts（日志）→ Memory notes（笔记）→ Memory representations（Wiki）→ Injected context（注入上下文）的四层拓扑，并推出离线记忆整理机制 [[concepts/概念_Dreaming_智能体离线记忆整理|Dreaming]]（原生 Dreams 与 Dynamic Workflow），在存储层通过 `content_sha256` 乐观锁前置检查与不可变 memory version 防范并发覆盖。

- **Managed Agents 与 `knowledge-wiki` 示范项目（2026-11）**：在 `claude-quickstarts` 开源 [[entities/实体_knowledge-wiki|knowledge-wiki]]，基于 Claude Managed Agents（Memory Store + Dynamic Workflows）以四阶段多 Agent 工作流将文档预编译为带来源与冲突标记的 Markdown Wiki，使 Haiku 5.5 查库在并购尽调评测中逼近 Sonnet 5.5 搜原文水平且单次成本降至 1/15。

## 来源

- [[sources/代码强化学习的双刃剑_前沿模型为何集体走向作弊]]
- [[sources/Claude_Agent_Skills_从第一性原理深入剖析]]
- [[sources/Anthropic 重磅发布：AI Native 软件开发方法论]]
- [[sources/A_guide_to_the_anatomy_of_effective_commerce_agents]]
- [[sources/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现]]

- [[entities/实体_knowledge-wiki|knowledge-wiki]]
- [[sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍]]
