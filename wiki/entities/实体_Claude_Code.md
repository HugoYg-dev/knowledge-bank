---
type: entity
tags:
- AI-Agent/coding
- Skill/claude-code
summary: Claude Code 是由 Anthropic 推出的一款基于终端命令行（CLI）的深度工程化 AI Coding Agent 工具。它以顶级大模型（Claude
  3.5 Sonnet / Claude 3.7 Sonnet）为引擎，可以直接在开发者的本地代码库或知识库中深度工作。
sources:
- wiki/sources/Anthropic x ClaudeCode 官方插件：AI Agent 的领域知识插件——鸟窝.md
- wiki/sources/Anthropic多智能体研究系统构建.md
- wiki/sources/Claude Code与Obsidian飞书知识库搭建实践.md
- wiki/sources/Claude_Agent_Skills_从第一性原理深入剖析.md
- wiki/sources/Firecrawl 新工具开源，anydoc，将各种输入转换为md.md
- wiki/sources/Karpathy推文引发的LLM_Wiki知识库搭建实践.md
- wiki/sources/Manus创始人手把手拆解上下文工程.md
- wiki/sources/OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重.md
- wiki/sources/一个半月高强度Claude_Code使用后感受.md
- wiki/sources/也许当前最好的上下文工程讲解_LangChain联合Manus.md
- wiki/sources/从第一性原理深度拆解_Claude_Agent_Skill_宝玉.md
- wiki/sources/写好CLAUDE.md_HumanLayer最佳实践.md
- wiki/sources/刚刚，DeepSeek Harness震撼开源：一切皆插件.md
- wiki/sources/实测腾讯开源的 BrowserSkill：让 AI 直接用你登录好的浏览器.md
- wiki/sources/浅谈上下文工程_Claude_Code_Manus_Kiro.md
- wiki/sources/阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施.md
- wiki/sources/Anthropic 重磅发布：AI Native 软件开发方法论.md
- wiki/sources/万字复盘Codex_模型公司如何做产品的典型故事.md
- "wiki/sources/Agent时代，RAG怎么选？这份指南一次讲清！.md"
- "wiki/sources/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md"
- "wiki/sources/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md"
- "wiki/sources/Loop Engineering 详解：从管理执行到设计自收敛的循环.md"
- "wiki/sources/Meta复盘Muse_Agent怎么才能像一个人长期存在.md"
- "wiki/sources/yetone 的魔法：magpie 是怎么让 AI 自己维护项目的.md"
- "wiki/sources/再见RAG！AI知识库还得是SAG，又快又准～.md"
- "wiki/sources/强烈推荐mattpocock(grill-me)系列skill，分享下我的使用心得.md"
- "wiki/sources/更好的替代品早已存在，Jev 留给研究的只剩时机.md"
- "wiki/sources/腾讯开源 LoopForge.md"
- "wiki/sources/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md"
- "wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md"
updated: "2026-12-02"
---
# 实体：Claude Code

## 简介

**Claude Code** 是由 Anthropic 推出的一款基于终端命令行（CLI）的深度工程化 AI Coding Agent 工具。它以顶级大模型（Claude 3.5 Sonnet / Claude 3.7 Sonnet）为引擎，可以直接在开发者的本地代码库或知识库中深度工作。

## 核心特性与在知识库中的定位

### 1. 知识库管理员（LLM Wiki 的“大脑”）
在 [[概念_LLM_Wiki范式]] 中，Claude Code 不是单纯的问答助手，而是扮演**知识编译与维护者**的角色。通过读取工程根目录下的 `CLAUDE.md`（作为规章制度与行为准则），它能自动执行：
- 抓取外部文献（并对微信反爬等复杂场景调用 Playwright 浏览器）。
- 提炼核心观点，编写或更新结构化的 Markdown 词条。
- 维护双向链接，解决知识图谱死链与矛盾冲突。
- 自动更新全局索引 `INDEX.md` 与操作流水 `LOG.md`。

### 2. 本地化与多端联动
- **零基建依赖**：直接操作本地文件系统，配合 [[实体_Obsidian]] 实现“可读可编可查”。
- **IM 远程调用**：通过 `Claude-to-IM` 等开源桥接项目，可与飞书、微信、Slack 打通，实现移动端随时发消息即由工作站后台触发入库与编译。


### 3. AI-Native SDLC 原生落地基座
在 Anthropic 提出的 [[concepts/概念_AI_Native_SDLC_AI原生软件开发生命周期|AI-Native SDLC]] 范式中，Claude Code 作为官方参考实现与执行中枢：
- **计划模式（Plan Mode）**：深入代码库分析改动并生成 `plan.md`，经人类审批后方可动工，严格遵循“计划未过不写代码”纪律。
- **三层规则落地**：会话初始化加载项目根目录 `CLAUDE.md`（项目宪法），按需装配 `.agents/skills/`（专项操作规程），并受操作触发的 `Hook` 脚本硬性阻断保护。
- **本地搜索基建接入**：除内置文件搜索外，可接入如 [[entities/实体_zvec-grep|zvec-grep (zg)]] 等本地优先混合检索层，高效桥接自然语言意图与代码标识符，减少无效 Tool Calls 与 Token 浪费。

### 4. 发布时点与本地优先的先发优势（Codex 视角的竞争基准）
- **发布时点**：2025-02-24 随 Claude 3.7 Sonnet 同步推出研究预览版，是首批跑通「终端 + 本地文件直操 + 沿用既有工具与上下文」形态的 Coding Agent，开发者接受速度快（Every 团队 2025-03 即评价「在 Agent 这件事上，Claude Code 比我用过的任何东西都好」）。
- **作为竞品的对照价值**：[2026-10-21 来源] 的 Codex 万字复盘显示，Claude Code 的本地优先形态是 [[entities/实体_Codex|Codex]] 全程追赶的基准——OpenAI 先押注 Codex Cloud 失败，2025 年中转回本地并用 Rust 重写底层 Agent 后才追平；至 2026 年夏风向再变，不少团队把主力工具切到 Codex（其桌面端周活 2026-06 突破 500 万）。这段拉锯是「产品形态与模型能力代际匹配」的典型样本。

## 来源与参考

- [[Claude Code与Obsidian飞书知识库搭建实践]]
- [[sources/Anthropic 重磅发布：AI Native 软件开发方法论]]
- [[sources/阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施]]
- [[概念_LLM_Wiki范式]]