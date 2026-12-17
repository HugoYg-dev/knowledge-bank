---
type: entity
tags:
- AIGC
- LLM/arch
summary: Gemini 是 Google 旗下的旗舰级原生多模态大模型与智能助手产品体系，具备深度研究、PPT/Canvas 生成与多模态感知能力。
sources:
- wiki/sources/DeepResearch的概念、核心挑战与进化路径.md
- wiki/sources/Gemini的PPT生成技巧与模板提示词.md
- wiki/sources/Nano-Banana_Pro论文绘图教程.md
- wiki/sources/RL环境与智能体能力金字塔.md
- wiki/sources/一篇95页最新80种Deep Research系统全面综述.md
- wiki/sources/关于Nano_Banana的一些浅思.md
- wiki/sources/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md
- "wiki/sources/RSI，先会verify的模型先享受.md"
- "wiki/sources/万字复盘Codex_模型公司如何做产品的典型故事.md"
- "wiki/sources/Google悄悄大改了多智能体架构！.md"
updated: '2026-12-04'
---

# 实体：Gemini

## 简介

**Gemini** 是 Google 旗下的旗舰级原生多模态大模型与智能助手生态体系，具备文本、音频、图像与视频的联合感知理解能力，并深度打通 Google 搜索、Workspace 与 Veo 视频生成生态。

---

## 关键能力与应用

- **PPT 与结构化物料生成**：通过前端 HTML/Canvas 渲染模式实现高精细度的多风格卡片与幻灯片排版，可用提示词细粒度控制视觉风格。
- **深度研究（Deep Research）**：支持长程自治检索与多源信息综合，并将调研结论直接结构化导出为完整报告或演示文稿。
- **多模态生态协同**：深度集成 Google Workspace、Veo 视频生成与云端模型服务。
- **Gemini 4 Neon（2026-11）**：具备 100 万 Token 上下文窗口与强推理/编码能力，能够自适应匹配周边代码库风格并遵循单次写入 JSON Schema 的工具约束；配合按需加载 Skill、视觉自检与 Handoff/Fork 会话工作流可显著减少旧规则冲突带来的思考损耗。

---

- **Gemini 4 Neon & Gemini 4 Hydrogen（2026-11 双模型协同）**：Gemini 4 Neon 为 [[entities/实体_Antigravity|Antigravity]] `Orchestrator` 默认规划模型，Artificial Analysis Coding Agent Index 达 58.6 分居首，默认 `high` 推理下单项成本比 Gemini 4 Carbon 低 32%；同一权重从 `Mini-SWE harness`（12.8%）切至 Antigravity 原生 `Provider harness` 后 `SWE-sweep` 跃升至 **39.0%**。轻量执行模型 Gemini 4 Hydrogen（2026-11-12 发布）在 `Terminal-Bench 4.1` 达 **57%** 通过率（为 Gemini 3.8 Flash 18.2% 的三倍以上）。

## 相关概念与链接

- [[wiki/concepts/概念_PPT生成提示词|概念_PPT生成提示词]]
- [[wiki/concepts/概念_HTML代码方式生成视觉物料|概念_HTML代码方式生成视觉物料]]
- [[wiki/entities/实体_Gemma系列|Gemma系列]]