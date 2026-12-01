---
title: "Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯"
source: "https://mp.weixin.qq.com/s/a33xF7XR_6JLKb9acKxTjA"
author:
  - "[[翻斗花园二蛋]]"
published:
created: 2026-11-27
description: "换用 Gemini 4 Neon 后，沿用旧模型攒下的厚重规则、few-shot 和自动压缩反而拖慢思考。结合自身 Neon 控 Codex 审查的体验，拆解 DeepMind 资深工程师 Philipp Schmid 改掉的 5 个..."
tags:
  - "clippings"
---
翻斗花园二蛋 翻斗花园二蛋 *2026年11月26日 12:21*

我最近也把日常主力切到了 Gemini 4 Neon，用下来体验很好。最直观的一点是它讲人话，思路和改动过程都能让我一眼看懂；平时拿 Neon 当主力推进开发，关键改动再让它去调 Codex 帮忙做代码审查，是目前用着最顺手的搭配。

可切过来之后，很多开发者第一件事就是把攒了几个月的 `CLAUDE.md`、`AGENTS.md`、工具示例和自动压缩配置原样搬过去。

搬完之后，常见一个反直觉的现象：模型明明更强了，跑起来却变慢，遇到边缘场景还容易钻牛角尖。

2026 年 11 月 25 日，Google DeepMind 资深工程师（Staff Engineer，前 Hugging Face 技术负责人）Philipp Schmid 在个人博客发了《How my context engineering changed for Gemini 4 Neon》。他用 Gemini 4 Neon 连续跑了几周评测和日常开发，发现拖后腿的往往不是模型，而是过去为了防老模型犯错写下来的规则和护栏。

于是他把自己的整套上下文配置拆开重做，改掉了 5 个旧习惯。

先把材料边界交代清楚：这篇文章是 Philipp Schmid 的一线工程复盘，不是带跑分对照表的受控实验，原文没有给出“省了多少百分比 Token”的量化数字。它的价值在于讲透一件事——旧模型时代好用的“最佳实践”，到了强推理模型上为什么会反噬。

如果你最近刚切到 Gemini 4 Neon，或者在用 Antigravity 跑日常开发，正好可以拿这 5 层改动给自己的配置目录做一次体检。

## 旧规则为什么会反噬：补丁越厚，冲突越多

用编程 Agent 干活时，你敲进去的那句话只占上下文窗口的一小块。真正塞满窗口的，是系统指令、仓库文件、工具定义、Skill 和历史对话。

单次 Prompt 写坏了，下一轮改掉就行。系统指令和项目规则文件不一样，它们会自动注入到后面的每一次请求里。

以前模型爱写废话注释，大家就在全局规则里加一句“禁止写注释”。模型顺手改了无关文件，再补一句“严禁触碰需求以外的任何行”。半年攒下来，用户规则、项目规则和当前任务迟早打架。

规则一打架，推理模型最吃亏。

原文举了个很常见的例子：全局规则写死了“禁止写注释”，结果你今天让 Agent 给一个公开函数补文档注释。Gemini 4 Neon 撞上互相矛盾的指令，会多烧不少思考 Token 去权衡该听谁的，最后还常常服从旧规则，而不是你眼前的请求。

过去给弱模型打的补丁，在强模型上变成了噪声源。Philipp Schmid 在原文里用一张对比图把新旧两套上下文栈摊开：左侧旧栈塞满了风格禁令、工具示例、全量预加载 Skill 和重复规则，把真正要干活的任务挤在最底下一小条；右侧精简后的 Gemini 4 Neon 栈只留角色安全底线和轻量索引，把绝大部分空间腾给代码、终端输出、视觉检查和推理。

![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbymnibAjhabNgnruibzJQyhBEemibpbibOIKwYdNkcu9G7UGQwFbrVRDn9XqHu9mnicyhHwKic81c7Vll0icWbGOZFI0iaO78VvSjNNlBo/640?from=appmsg&watermark=1#imgIndex=0)

## 1\. 全局规则层：删掉风格禁令，只留硬底线和一屏偏好

全局 `GEMINI.md` 是最先动刀的地方。Philipp Schmid 把它一路砍到一屏以内。

长串的代码风格禁令全部删掉，换成简单的判断线索。比如不再死规定“不准写注释”或“必须用哪种命名”，而是让模型匹配周边代码库现有的风格、命名和注释密度。

他在测试中发现，过去那套长篇禁止清单，在调试阶段本来也未必能管住旧模型只读不改。换成 Gemini 4 Neon 后，清掉冗余禁令，代码改动反而更老实地留在任务范围内。

最终留在全局 `GEMINI.md` 里的，只有跨所有会话都成立的硬安全底线和回复偏好。原文公开了这 5 条摘录：

```
<!-- Excerpt from my user-level GEMINI.md -->
- Draft locally and show diffs or commands before pushing, deploying, opening PRs, or editing shared docs.
- Verify claims, numbers, quotes, and URLs against primary sources or raw outputs instead of guessing.
- Set a monitoring timer with progress updates for long evals or background jobs.
- Front-load answers in Simplified Technical English using short sentences, active voice, and honest phrasing.
- Avoid inline backticks, bold text, em dashes, horizontal dividers, and parenthetical clutter in prose.
```

前三条管安全和工作习惯：推送、部署、开 PR 或改共享文档前，先在本地起草并展示 diff 或命令。写到主张、数字、引文和链接时，必须核对一手来源或原始输出。长评测或后台任务则设监控定时器回报进度。后两条是他个人习惯的回复格式。

这里有一个容易走偏的误区：做减法不等于清空全局规则。该删的是会和具体任务打架的代码细节禁令。不可退让的安全边界（比如禁止未经确认直接 `git push` 或删库）和统一的输出习惯，照样要留着。

## 2\. 工具接口层：规则只写进 Schema 一次，删掉 Few-shot 示例

前几代模型用工具时，开发者常要把同一条规则说两遍。

工具定义里先写一遍描述，系统指令里还得再叮嘱一遍：“改代码尽量用 `edit_file` 局部修改，不要整文件重写”“动手前先调 `update_plan`，一次只留一个 `in_progress`”。怕模型传错参数，旁边往往还要塞几个 few-shot 示例。

换成 Gemini 4 Neon 后，系统指令里重复的工具说明可以全删，few-shot 示例也可以一起清掉。

这里藏着一个写 Agent 常踩的坑：few-shot 示例对常见输入确实管用，但碰到边缘场景反而会把模型框死。任务稍微偏离示例，模型就会机械照抄示例里的多余字段或旧参数结构，发出一堆无效调用。

更稳的做法，是把规则只写一次，直接放进表达清晰的接口定义里。如果你基于 Gemini API 自建 Agent，就把参数类型、枚举值、`required` 字段和 `additionalProperties: false` 写进工具的 JSON Schema。原文给了 `update_plan` 的例子：

```
{
  "name": "update_plan",
  "description": "Update the task checklist. Keep only one step in_progress at a time.",
  "parameters": {
    "type": "object",
    "properties": {
      "steps": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "title": { "type": "string" },
            "status": {
              "type": "string",
              "enum": ["pending", "in_progress", "done", "skipped"]
            }
          },
          "required": ["title", "status"],
          "additionalProperties": false
        }
      }
    },
    "required": ["steps"],
    "additionalProperties": false
  }
}
```

如果你不自己写 Agent 框架，只在日常用编程工具，同样的思路落在仓库的辅助脚本和 CLI 上。把命令行参数设计清楚，选项收严，报错信息写直白，比在系统提示词里贴几大段调用示例更管用。

工具面也要顺手收窄。删掉功能重叠的搜索工具，把冗长的命令日志重定向到文件，别把整块 `stdout` 直接灌进上下文。按原文的实测反馈，Gemini 4 Neon 即使在长会话里，也能稳稳遵守写在 Schema 里的单次规则。

前提是你对工具接口有控制权。如果调用的是第三方 MCP 或封装粗糙的内部老接口，参数说明本来就含糊，就不能硬删外部提示。更现实的做法，是先把那部分调用规矩收进按需加载的 Skill，等有机会再修接口。

## 3\. 项目与 Skill 层：删掉厚重的项目文档，流程改按需加载

项目级的 `AGENTS.md` 和 `GEMINI.md`，Philipp Schmid 几乎全删了。

原因很直接。绝大多数项目规则文件都在做两件事：要么复述模型扫一眼目录就能看懂的结构，要么变成只增不删的备忘录，过两个月就和最新代码脱节。

他现在的项目指令文件极短，只留两样东西：一句项目简介，外加模型从代码里推不出来的真实坑点。比如一条非标准的测试命令，或者“所有共享类型必须统一写在某一个文件里”这种硬规矩。

长文编辑、UI 规范、API 审查、CLI 使用指南这类领域工作流，全部迁进 Skill，在索引里只留一行简介。单个 Skill 变长后，再拆成带链接的小文件树，让 Agent 只读当前用得着的那一页。

这套做法在变化快的 CLI、SDK 和内部 API 上最划算。按需加载最新文档后，模型不用靠记忆去猜已经废弃的参数或接口。试错轮次降下来，哪怕算上加载 Skill 本身的开销，总 Token 消耗反而更低。原文的这张路由图展示了他的按需加载链路：首轮上下文只放各 Skill 的单行索引，Gemini 4 Neon 根据任务意图只拉取匹配的 `ui-craft/SKILL.md` 和延迟工具 `render_preview()`，其余无关项全部跳过。

![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbxyAFxfrwL6hdRebltCP1GTaCwB4noiaSPnicuPL18vYNyySjyVibLpfPfsJfiauvfHpFcwcVHGaGBHjSgFsomk1GUVy4dvMYLA1iaY/640?from=appmsg&watermark=1#imgIndex=1)

这条改动要看团队环境。如果你一个人主力用 Gemini 4 Neon，可以放心大删项目文档。如果仓库是多人共用，同事还在用工具发现能力较弱的模型，或者旧版 CLI 不支持按需加载 Skill，那项目文件至少要保住核心构建和测试命令。

## 4\. 视觉验收层：UI 和图表别靠文字硬描，直接给图和录屏

改后端逻辑时，几句短文本通常就够了。一旦涉及页面布局、信息图或者动效，光靠文字描述很容易走样。

换成 Gemini 4 Neon 后，Philipp Schmid 在输入和验收两头都加大了图片和视频的比重：

- • **输入端给参考** ：不再写两段 CSS 规则去描述间距和风格，直接丢一张参考截图或短录屏，让模型看清楚目标长什么样。
- • **输出端做自检** ：要求 Agent 改完后自己渲染出页面、图表或视频帧，直接打开生成的 PNG 或片段检查，确认无误再交差。

看一眼渲染成品，就能揪出文字裁切、标签异常换行和元素错位。这类视觉 Bug，在构建日志和单元测试里几乎永远不会报错。

多模态验证也要算投入产出比。额外渲染和看图都会花时间和 Token。纯后端重构、数据处理脚本或无界面 CLI，没必要硬加截图环节；把视觉自检留给前端页面、SVG/Canvas 图表、排版产物和交互动效才划算。

## 5\. 会话生命周期层：用交接文件和分叉，替代中途自动压缩

哪怕 Gemini 4 Neon 自带 100 万 Token 上下文窗口，长会话跑久了依然会变脏、变慢，最后撞上自动压缩（Compaction）。

原文对中途压缩的判断很明确：压缩一定会伤效果。

Agent 在任务做到一半时总结历史会话，会直接打断 Prompt Cache，丢掉代码行级的细节。接下来几轮，模型往往要花额外步骤，重新读取它早就打开过的文件。

为了绕开有损压缩，Philipp Schmid 改掉了“一条对话从头跑到尾”的习惯，改用两个主动动作：

1. 1\. **阶段切换时写交接文件（Handoff）** ：一个阶段收尾，让 Agent 写一份简短的交接文件，只记当前目标、已确认决策和精确文件路径。下一阶段直接带着这份文件开新会话。
2. 2\. **中途分出副线时直接分叉（Fork）** ：做到一半想并行处理另一件事，不再把两件事硬塞进同一条线程串行跑，而是当场 fork 出一个新会话。原文给了一个具体例子。他在一条线程里跑完 eval 套件、查完失败日志后，先写一份 handoff 文件开新会话写文章；同时直接 fork 原来的 eval 线程，趁结果还在上下文里，顺手生成和检查图表。
![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbzedpwj99Pks9xI4ZibmTgicUpibaOsgQFLyaTHdvSjxhVRfy9IM38icJp52woW1hxDW8qrNty9J6HkqB6iaW8Z2jJ92EmjBokbKuRs/640?from=appmsg&watermark=1#imgIndex=2)

如果你是自己写 Agent Loop，确实需要自动压缩兜底，原文也给了一条实操线：别过早触发，他自己把目标设在 **500k tokens 左右** 。让窗口多跑一段，能避开过早打断缓存和反复重读；真正触发压缩时，把活跃文件路径和已确认决策钉死在摘要里。

要注意的是，500k tokens 是他在 100 万窗口下的个人经验值。如果你的任务对单轮费用敏感，或者工具输出里堆了大量无用日志，还是先用第 2 条把 `stdout` 重定向到文件，不要硬扛到 500k 再处理。

## 换到 Gemini 4 Neon 后，可以马上做的一轮配置体检

把这 5 个改动合在一起看，动作其实很统一：撤掉原来给弱模型兜底的冗余补丁，让 Gemini 4 Neon 把思考 Token 花在真正要解决的任务上。

如果你最近刚把主力模型切到 Gemini 4 Neon，可以按这 5 步给自己的配置目录做一轮瘦身：

1. 1\. **检查全局 `GEMINI.md` 或用户规则** ：标出超过一屏的部分，删掉细碎的代码风格禁令，只留安全审批底线、核验习惯和少量回复偏好。
2. 2\. **清理仓库里的 `AGENTS.md`** ：模型读两眼目录就能知道的介绍全删掉，只留非标准命令、隐藏耦合和真踩过的坑；特定工作流拆成带单行简介的按需 Skill。
3. 3\. **巡检仓库脚本和自定义工具** ：删掉系统提示词里重复的工具用法和 few-shot，把约束收进 JSON Schema 或清晰的 CLI 参数和报错里；长日志改写文件。
4. 4\. **给前端和图表任务加视觉自检** ：明确要求 Agent 渲染出成品图并自己打开检查后再汇报完成，少写几百字排版描述。
5. 5\. **长任务别死等自动压缩** ：调研完、评测完或大重构切阶段时，主动要一份带精确文件路径的 handoff 文件重开会话；要并行干副线任务就及时 fork。

如果你手头的 `CLAUDE.md` 或 `AGENTS.md` 已经攒了几百行，不妨今天挑一个常用仓库删掉一半试试——很多你以为离了规则就会乱跑的地方，新模型其实早就能自己处理好了。

---

## 主要参考资料

- • **一手原文** ：Philipp Schmid，How my context engineering changed for Gemini 4 Neon（2026-11-25）——本文 5 项改动、全局 `GEMINI.md` 摘录、`update_plan` JSON Schema、500k tokens 压缩参考线及 handoff/fork 工作流的原始出处。

**微信扫一扫赞赏作者**

复制 LaTeX 公式