---
type: "source"
tags: ["AI-Agent/context-engineering", "AI-Agent/coding", "AI-Agent/prompt-engineering"]
summary: "拆解 Google DeepMind 资深工程师 Philipp Schmid 切换至 Gemini 4 Neon 后重构上下文工程的 5 项核心减法：精简全局规则、规则单次写入 Schema、按需加载 Skill、多模态视觉自检与 Handoff/Fork 替代中途压缩"
sources: ["raw/articles/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md"]
updated: "2026-11-30"
---

# Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯

## 来源信息
- **标题**：Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯
- **作者 / 来源**：翻斗花园二蛋（转述 [[entities/实体_DeepMind|Google DeepMind]] Staff Engineer Philipp Schmid 原文《How my context engineering changed for Gemini 4 Neon》，2026-11-25）
- **发布时间**：2026-11-26（剪藏于 2026-11-27）
- **原文链接**：https://mp.weixin.qq.com/s/a33xF7XR_6JLKb9acKxTjA

## 核心要点
1. **核心机制洞察——旧模型的防御性补丁会反噬强推理模型**：面向弱模型积累的 `CLAUDE.md`、`AGENTS.md`、风格禁令、Few-shot 示例与自动压缩配置会自动注入每次请求。当切换至 [[entities/实体_Gemini|Gemini 4 Neon]]（100 万 Token 上下文窗口）等强推理模型时，全局死规则常与当前具体任务打架（例如全局“禁止写注释”与“给公开函数补文档注释”冲突），迫使模型消耗大量思考 Token 权衡指令优先级，甚至盲从旧规则，反而导致变慢与边缘场景钻牛角尖。

![新旧上下文栈对比](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbymnibAjhabNgnruibzJQyhBEemibpbibOIKwYdNkcu9G7UGQwFbrVRDn9XqHu9mnicyhHwKic81c7Vll0icWbGOZFI0iaO78VvSjNNlBo/640?from=appmsg&watermark=1#imgIndex=0)

2. **习惯一（全局规则层）——删掉细碎风格禁令，缩至一屏硬底线**：将全局 `GEMINI.md` 砍到一屏以内，删除“不准写注释”或固定命名等代码细节禁令，改由模型自适应匹配周边代码库现有风格；仅保留跨所有会话成立的硬安全边界（如变更共享文档/推送前先本地起草并展示 diff、基于一手来源核验主张与数字、长任务设监控定时器）及少量输出偏好。
3. **习惯二（工具接口层）——规则单次写入 Schema，清除重复说明与 Few-shot**：系统提示词中不再重复叮嘱工具用法，同时清除易在边缘场景框死模型导致机械照抄的 Few-shot 示例。约束直接通过表达清晰的 JSON Schema（`required`、`enum`、`additionalProperties: false`）或严谨的 CLI 参数与直白报错单次表达；同时收窄重叠搜索工具面，将冗长 `stdout` 重定向至文件。（例外：若调用封装粗糙且无法修改的第三方 MCP，则暂时将调用规矩收进按需加载的 Skill）。
4. **习惯三（项目与 Skill 层）——精简 `AGENTS.md`，工作流迁移至按需 Skill**：删掉项目级 `AGENTS.md` / `GEMINI.md` 中模型扫一眼目录即可推知的结构介绍与极易过时的备忘录，仅保留一句项目简介与从代码中推不出来的真实坑点（如非标准测试命令、硬性类型约束）。将长文编辑、UI 规范等工作流拆进 [[concepts/概念_Agent_Skills元工具架构|Agent Skills]]，首轮上下文仅留单行索引，由模型按意图[[concepts/概念_渐进式披露|按需加载]]（若多人仓库仍共用弱模型或旧版 CLI，则需保住核心构建与测试命令）。

![Skill 按需加载路由图](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbxyAFxfrwL6hdRebltCP1GTaCwB4noiaSPnicuPL18vYNyySjyVibLpfPfsJfiauvfHpFcwcVHGaGBHjSgFsomk1GUVy4dvMYLA1iaY/640?from=appmsg&watermark=1#imgIndex=1)

5. **习惯四（视觉验收层）——UI 与图表改用多模态参考与渲染自检**：前端布局、SVG/Canvas 图表与动效任务中，输入端直接给出参考截图或短录屏替代大段 CSS 文字描述；输出端要求 Agent 自行渲染出成品 PNG 或视频帧并打开核验，捕获构建日志与单元测试无法发现的文字裁切、异常换行与错位（纯后端重构与无界面 CLI 无需硬加）。
6. **习惯五（会话生命周期层）——用 Handoff 与 Fork 替代中途自动压缩**：即便拥有 100 万窗口，长会话跑久仍会退化（参见 [[concepts/概念_Context_Rot_上下文衰退|Context Rot]]）。中途自动压缩会打断 Prompt Cache 并丢失代码行级细节，迫使后续轮次重复读文件。应改为：**阶段切换时写简短的 Handoff 交接文件**（仅记当前目标、已确认决策与精确文件路径）重开新会话；**中途并行副线任务时直接 Fork 分叉线程**。若自建 Agent Loop 必须保留自动压缩兜底，在 100 万窗口下可将阈值设为 **500k tokens 左右**，并在摘要中钉死活跃文件路径与已确认决策。

![Handoff 与 Fork 会话生命周期图](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbzedpwj99Pks9xI4ZibmTgicUpibaOsgQFLyaTHdvSjxhVRfy9IM38icJp52woW1hxDW8qrNty9J6HkqB6iaW8Z2jJ92EmjBokbKuRs/640?from=appmsg&watermark=1#imgIndex=2)

## 关键引文
> “拖后腿的往往不是模型，而是过去为了防老模型犯错写下来的规则和护栏。”
> “做减法不等于清空全局规则。该删的是会和具体任务打架的代码细节禁令。不可退让的安全边界和统一的输出习惯，照样要留着。”

## 关联概念与实体
- **实体**：[[entities/实体_DeepMind|Google DeepMind]]、[[entities/实体_Gemini|Gemini 4 Neon]]、[[entities/实体_Codex|Codex]]、[[entities/实体_Antigravity|Antigravity]]
- **概念**：[[concepts/概念_上下文工程|上下文工程]]、[[concepts/概念_CLAUDE.md最佳实践|CLAUDE.md 最佳实践]]、[[concepts/概念_Agent_Skills元工具架构|Agent Skills]]、[[concepts/概念_渐进式披露|渐进式披露]]、[[concepts/概念_Context_Rot_上下文衰退|Context Rot]]、[[concepts/概念_Harness_Engineering_宿主编排工程|Harness Engineering]]

> 📎 **物理文献**：[[raw/articles/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md]]
