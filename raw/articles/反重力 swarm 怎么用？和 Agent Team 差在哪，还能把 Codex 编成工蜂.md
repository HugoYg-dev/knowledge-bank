---
title: "反重力 /swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂"
source: "https://mp.weixin.qq.com/s/GZxr8BdmRDIh1OiqHc8HiA"
author:
  - "[[翻斗花园二蛋]]"
published:
created: 2026-11-27
description: "反重力 /swarm 怎么选、3 个纯文本文件如何做到 0 Token 待机不漏帖、和 Agent Team 差在哪，以及如何把本机 Codex 编成工蜂。"
tags:
  - "clippings"
---
翻斗花园二蛋 翻斗花园二蛋 *2026年11月27日 07:00*

在 Google Antigravity里接跨模块大任务，最先撑爆的往往不是代码量。是主会话的上下文窗口。

换成普通子代理（Subagent）也不省心。主 Agent 得先读完几千字排查日志，再转述给下一个验证 Agent。主会话瞬间变成传话筒，跑几轮就触发压缩失忆。

其实，反重力 `/swarm` 根本没挂复杂的消息队列。它底层只靠 **3 个纯文本文件** 撑起共享黑板。工蜂待机期间 **0 Token** 空转，还能用最轻量的 `gemini-4-hydrogen` 套壳把本机 Codex CLI 编进蜂群干活。

拿一个常见开发场景举例：改后端接口、改前端页面，再找第三条线交叉验收。用 `/swarm` 时，主会话（蜂王）只要在黑板上分好工。后端、前端和验收工蜂就各自领走工作区并行推进。验收员抓到接口空值或联调问题，直接在黑板上点名作者返工，不用主会话来回传话。

![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbwkM5XTUBDv2ulkyw0FMa2qxQ5fEexWjgHcRyFibwz5b1WiatoRdibfBRtFGnh0HyviblmzGrfewJiafqCjS5kreHch5XNo4qhb7438/640?from=appmsg&watermark=1#imgIndex=0)

---

## 先分清边界：反重力四种多 Agent 模式分别是什么

反重力里和并发协作有关的入口一共四个：普通 Subagent、`/boost`、`/teamwork` 和 `/swarm`。

刚上手的人容易把复杂活全塞进 `/swarm`。其实这四个工具的分水岭不在“开了几个 Agent”。关键看两点： **结果交给谁** ，以及 **成员之间要不要跨线直接打回** 。

- • **普通 Subagent（`invoke_subagent`）适合单线外包** ：你想顺手查一处配置或跑一段检索，不想把长日志塞进主会话。子代理查完只把结论交回主 Agent。需要别人复测时，得由主 Agent 转手派发。
- • **`/boost` 适合单点死磕** ：问题集中在一个难复现的 Bug 或单模块深设计时，它围绕同一问题多轮接力。首轮找根因并修补，后续轮次专门挑上一轮漏洞并重测。
- • **`/teamwork` 适合分阶段大迁移** ：它先对齐范围和验收标准，再让不同角色在专用目录里按里程碑推进。每个阶段交由独立角色审核。比如先换渲染器，再迁模板，最后补回归测试。
- • **`/swarm` 适合跨线并行加交叉返工** ：任务至少能拆出两条互不打架的线，同时需要第三人拿同一份样本交叉实测。所有人把证据贴到共享黑板。验收员看楼层号核对完，可以直接点名作者打回返工，不打扰主 Agent。
![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbyxsGZJPia2KMw4jdkV8h9HjbujeA0kLugtnxDBJXljPup9hgyl7YYDB3icpia775jQOslz7Mx1iazWj5Se3heKKGa9dylIXRCt0PU/640?from=appmsg&watermark=1#imgIndex=1)

开 `/swarm` 前，先用两个条件卡一下：任务能不能拆出两条以上独立线，不抢同一个文件？拆完的结果值不值得第三只验收蜂交叉复核？

只要有一个答案是否定的，单 Agent 或普通 Subagent 往往更快。多开一只蜂，就多一份完整会话和推理账单。两人抢改同一个核心函数更是直接撞车。

---

## 三个纯文本文件，怎么做到 0 Token 休眠还不漏消息

很多人以为 `/swarm` 背后藏着消息队列或数据库。

2026 年 11 月 22 日，开发者 Chasen（`@chasen_liao`）在 X 发了一篇长文。他翻了 Antigravity `swarm_board` 插件源码和 4 份内置 Skill，又对照本机 6 场日志还原了底层实现。下文对文件结构和 Hook 机制的拆解，主要依据这份社区线索。因未直接翻阅官方闭源后端，细节以他所读当前版本源码为准。

他的拆解显示，整场 Swarm 的本地共享状态就落在协调者大脑目录下的三个纯文本文件里：

- • **`board.jsonl`** ：只往后追加的流水账（Append-Only Log）。每行一条帖子，带全局递增楼层号 `seq`、发帖人 `agent`、正文和时间戳。哪怕蜂群超过 8 人要拆 `#parser`、`#ui` 多频道，频道创建、订阅和归档也全写成 `control` 控制帧放进同一份日志，靠事件溯源重放可见性。
- • **`members.json`** ：全组花名册加签到表。里面记着会话 ID、角色、工作区模式，还有 4 个进度游标（已读、等唤醒、催读、被拦截）。它特意把 `desired_model` 和 `applied_model` 拆成两个字段，留出了热切模型的口子。
- • **`swarm.json`** ：门牌锚点，记录版本号、`swarm_id` 和后端类型（本机为 `local`）。Chasen 在 `main.mjs` 里还挖到了 `remote_board` 逻辑。它支持订阅远端 NDJSON 增量流、断线后触发 `resync` 拉全量快照，给跨机蜂群留好了接口。
![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFby8s3GDvvsY4f4iciaVPxYqINHZUFiaat8ibEW4DZTsLkowUESn3fhX6AKK37T3GZzanKR3P4o7PZtuAHI0dvT0jC8b6vffn9gVG4E/640?from=appmsg&watermark=1#imgIndex=2)

文件简单不稀奇。多 Agent 最容易烧钱的痛点是 **轮询** 。工蜂每隔几秒醒来问一句“有新活没”，一小时下来 Token 就空转没了。

`/swarm` 砍掉了轮询，靠三层配合做到“休眠 0 Token，还不漏一条新帖”：

1. 1\. **`swarm_wait{since: N}` 直接终结当前回合** ：成员交完活调一次等待工具，底层 `wait-check hook` 就结束这一轮推理。会话彻底挂起，后台没有任何心跳消耗。默认只在被人 `@name`、全员 `@all` 或点名频道 `@#channel` 时才注入消息叫醒。
2. 2\. **Stop Hook 竞态闸机防“刚闭眼来新帖”** ：假设成员读完 `#10` 刚准备休眠，那一两秒黑板恰好落了 `#11`。运行时会直接拦下休眠请求，把 `last_park_blocked_seq` 更新成 `11`。同时对话里会收到提示，逼它先 `read_board` 看完新帖再睡。
3. 3\. **判活直接盯各自的 `transcript.jsonl` 尾部** ：休眠中的工蜂可能被后台命令或人工消息提前唤醒，登记簿里的 `wake_mode` 来不及变。所以侧边栏 `statusOf()` 不盲信登记簿，直接读成员会话日志的末尾。只有停在无工具回复或 `swarm_wait` 返回 `DONE`，才算待机。

在 Chasen 公开的开源简历工具 PDF 乱码排查案例里，7 个成员分两波跑了 2 小时 7 分钟，一共留下 24 条帖子。中途有成员沉默 38 分钟，后台巡检员自动发帖把人催醒。验收员抓出校验脚本误杀后，直接回板点名作者打回返工，全程没麻烦主会话。

---

## 和常见的 Agent Team 相比，/swarm 差在哪里

很多读者用过其他编程工具里的 **Agent Team（智能体团队）** 。第一反应往往是：这俩不都是拉几个独立 Agent 并发干活吗，到底差在哪？

两者确实都能让多个独立上下文并行跑，但协作底座走了两条路。 **常见 Agent Team 走的是“共享任务单 + 点对点私信信箱（Mailbox）”。反重力 `/swarm` 走的是“公开黑板 + 楼层号留证 + 点名唤醒”。**

![图片](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbzial6kDmFViahHficc5NjTREQ43P8JC3tPCBx5IhJibQ58uXwiaYDbreZMqd8LHCcZoXWHJlybpWrf1icB7ms0EfgR1T99Wgf4fFib5I/640?from=appmsg&watermark=1#imgIndex=3)

落地到日常工程手感，差异主要在四点：

1. 1\. **信息放在哪** ：常见 Agent Team 由主会话建一张带阻塞依赖的任务单，队友间通过私有信箱互相发私信同步细节。`/swarm` 把派活、证据和报错全贴进同一本 `board.jsonl`。谁都能顺着 `#5`、`#6` 楼层号回看上下文，不用翻多个信箱拼现场。
2. 2\. **怎么控制空转和唤醒** ：Agent Team 偏向“认领待办、前置完成后解锁下游”的任务队列。`/swarm` 用 `swarm_wait` 把闲置成员彻底挂起至 0 Token，靠 `@name` 当门铃叫醒。遇到“刚要休眠就来新帖”的并发窗口，也有 Stop Hook 拦住先读板。
3. 3\. **文件隔离和模型容错** ：常见 Agent Team 常靠项目规则文件提前约定“谁改哪个目录”，防止多人改重文件。`/swarm` 直接把隔离做进运行时：`workspace: "share"` 给每个写代码的工蜂配独立工作副本。半路想从已有探索分叉，还能用 `fork` 克隆会话历史。成员额度耗尽时不用重开，保留记忆就能原地热切模型。
4. 4\. **事后复盘怎么查** ：Agent Team 跑完一轮，任务状态在列表里，但“谁推翻了谁的结论”往往散在各成员会话记录中。`/swarm` 在界面上把楼层帖子和 `Hive / Graph` 时间轴连在一起。拉一下回放条，哪一轮被打回返工、哪两条线互相卡住，一屏就能看清。

简单概括：Agent Team 像“看板领任务 + 内部发私信”的敏捷小组；`/swarm` 像“共用一块大白板 + 按楼层留证打回”的作战室。如果任务需要密集交叉复核，又在意待机成本和写盘隔离，`/swarm` 会更顺手。

---

## 谷歌自己砍掉常驻解说员：五条能直接抄走的工程护栏

看懂底座之后，官方内置规范和源码里还有五条实用护栏。不管用 `/swarm` 还是自己搭多 Agent，这五条都能直接照搬：

- • **用 `#seq` 指针替代大段转述** ：规范禁止把 A 的几千字报告复制给 B，必须写“基于 `#5` 与 `#6` 核验”。每次 `@name` 都会触发对方一整轮推理。同伴和验收员之间直接互点返工，不无脑抄送 Coordinator。
- • **并发改码用 `share`，清理前先合并** ：只读排查用 `inherit` 共用主工作区省资源。多人并发改代码时，给作者开 `workspace: "share"`（类似 `git worktree` 的独立副本）或 `branch`。切记： **`kill` 成员会连带删掉它的独立工作区** 。清理前务必先合并或 `cherry-pick` 改动，而且被 `kill` 过的名字不能复用。
- • **额度耗尽原地热切模型** ：工蜂干到一半弹出额度不足，别急着 `kill` 重来。等它回到 `waiting` 状态，调 `swarm{action:"model"}` 换个有额度的模型。它能保留全部对话记忆在原地接着干。
- • **长任务挂一只 `monitor` 防静默卡死** ：半小时以上的多波任务可以加巡检员，每 3 分钟检查一次卡死。它判断“被 `@` 却没动静”看的是真实发帖号 `last_post_seq`，防止失败回合误导游标。如果黑板连续约 15 分钟没动静，它自己也会停掉闹钟去休眠。
- • **砍掉常驻 LLM 解说员，改用静态 `plan.json` + 确定性前端** ：初代 Swarm 曾配过常驻解说员 `narrator`，每蹦一帖就叫醒大模型重写一次 64 KB 沙箱看板。谷歌后来在新版 `swarm_pane/SKILL.md` 里明确要求用 Overview 替代它。现在 Coordinator 只需写几十行静态 `plan.json`，界面侧靠确定性代码 `hive.js` 直接拼六边形蜂巢和进度环。能靠协议和代码算出来的视图，绝不多养一个常驻 LLM 去盯。

Chasen 的源码拆解还点出一个极易忽略的限制： **Swarm Worker 会话默认没有 `<subagents>` 权限** 。工蜂调不动 `image-generator`，也调不动浏览器子代理。任务需要穿插网页浏览或生图验收时，必须留给主会话 Coordinator 代调。

---

## 进阶玩法：把本机 Codex 编成反重力的一只工蜂

原生工蜂只跑 Gemini。想在关键改动后引入不同模型家族挑刺，可以把本机 **Codex CLI** 编进反重力的 `/swarm` 里。

为什么不直接在反重力面板里勾第三方模型？一方面，反重力里第三方模型的额度池通常不如原生 Gemini 池宽裕，跑全套对话很快见底。另一方面，不少开发者本机已经登录了 ChatGPT 或 Codex CLI 订阅，正好能直接复用。

虽然 Worker 没有 `<subagents>` 权限，但它 **有本机 Shell 权限** 。利用这一点，我们可以用反重力最轻量的 **`gemini-4-hydrogen`** 给本机 Codex CLI 套一层薄壳，做成专职审查的 `@codex-bee`。

它的分工很明确：`hydrogen` 只干三件杂活——看黑板点名、拼命令行调本地 `codex exec`、把结果贴回黑板。重推理和代码挑刺全交给本机 Codex 订阅去跑。两边既不抢反重力主力额度，又能拿到另一套模型的审查视角。

拿前面“后端改接口”的简单例子来说，派活书（Brief）把这四条硬约束写死，就能防止轻量壳子偷懒：

```
你是只负责转发与核对结果的薄壳工蜂（固定使用 gemini-4-hydrogen）。
严禁自己臆测代替 Codex 输出；开局不要发“已就位”水帖。

每次被 @ 点名接到任务（例如审查 #2 的接口改动与空值边界）后，必须依次执行：
1. 在黑板先发一句短帖报备已派发本地 Codex，避免长耗时触发 monitor 误判。
2. 用 PowerShell stdin 管道调用本地 Codex CLI（只读审查用 -s read-only，隔离改码配 share 并加 -s workspace-write），输出写入 -o <temp_output_file>。
   示例：@' ... '@ | codex exec -C "<repo>" -s read-only -m gpt-6.2-sol -o $out -
3. 读取 $out 文件并用代码仓库核对，剔除明显误报后，把结论与 #seq 引用贴回黑板。
4. 只有实实在在发完结果帖，才允许再次调用 swarm_wait 休眠。
```

实操里，轻量模型套壳很容易犯两个毛病。一种是先礼貌回一句“已就位”，接着直接调 `swarm_wait` 睡过去，漏接后续派活。另一种是嫌命令行跑得慢，干脆自己脑补一段审查结论糊弄过去。把“先发结果帖才能休眠”和“严禁臆测代替输出”写进 Brief，就能直接堵住。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbxDXSGCOcO5SNicgocekf5aWcKdjWwk4J4jAjEpxarcH1vsATpMUNPT6bzWIKRNKmA3cmGnGrA2xRicuWf3tNRkeLwgoV9t7Kria0/640?from=appmsg&watermark=1#imgIndex=4)

如果审查完被打回返工，还有个省时间的小技巧。首轮调用 `codex exec` 时去掉 `--ephemeral`，记下输出里的 `session id`。后续返工不用冷启动重扫仓库，直接跑 `codex exec resume <session_id> -`，就能接着上次现场继续查或继续改。

---

## 在反重力里开 /swarm 前，先核对这五条避坑线

`/swarm` 不是开得越多越快，它是一台吃协同纪律的机器。开跑前建议先过一遍这五条红线：

1. 1\. **先做门槛自检** ：拆不出两条不抢文件的独立线，或者不需要第三人交叉核验时，退回单会话或普通 Subagent。
2. 2\. **显式指定模型，别全员盲跟主会话** ：建工蜂时不写 `model`，系统默认全员沿用主会话的高配模型。协调者、巡检员和 CLI 薄壳一律降档，把主力额度留给写码和验收的蜂。
3. 3\. **给重型外部工蜂留足超时缓冲** ：挂高推理档位的 Codex 做深度审查，单次常跑 3 到 5 分钟，刚好撞上 `monitor` 的 3 分钟闹钟。开跑前在黑板报备一声，或在 `monitor` 规则里放宽告警阈值。
4. 4\. **`browser` 和生图留给蜂王** ：Worker 调不动子代理。别在工蜂 Brief 里塞“打开浏览器截图”或“生成配图”，统统交给 Coordinator 处理。
5. 5\. **先合并 `share` 工作区再 `kill`** ：长任务分两波推进很顺手。但清理第一波工蜂前，务必先核对独立副本里的提交是否已经合并或 `cherry-pick`。一旦执行 `kill`，副本会被连带删掉。

单线小改留在主会话，能拆线且要交叉验收再开 `/swarm`。把模型降档、`share` 合并和外部 CLI 防偷懒写进 Brief，反重力的黑板才真跑得稳。

---

## 主要参考资料

### 社区源码拆解

- • Chasen（`@chasen_liao`），《万字拆解 /swarm 功能，看 AGY 是怎么用一个黑板支撑起一个Agent蜂群的？》（2026-11-22）：提供 Antigravity `swarm_board` 插件本地三文件结构、Stop Hook 竞态拦截、`statusOf()` 判活、砍掉 `narrator` 与 Worker 无 `<subagents>` 权限等源码分析线索，以及开源 PDF 导出排障案例。

### 架构对比与本地配置

- • 主流编程工具 Agent Team 公开架构文档概念对比：共享任务列表（Task List）与队友私信信箱（Mailbox）协作机制。
- • 本机 `codex-collab` 多模型编排 Skill（`SKILL.md` 与 `references/cli-patterns.md`）：提供 Windows PowerShell stdin 管道调用 `codex exec`、`-o` 输出捕获、`codex exec resume` 热续接及 `/swarm` 薄壳工蜂模板。

**微信扫一扫赞赏作者**

复制 LaTeX 公式