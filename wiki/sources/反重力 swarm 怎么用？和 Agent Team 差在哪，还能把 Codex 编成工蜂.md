---
type: "source"
tags: ["AI-Agent/multi-agent", "AI-Agent/coding"]
summary: "解析 Google Antigravity /swarm 的 3 文件共享黑板与 0 Token 休眠机制、与 Agent Team 的架构差异，以及将本机 Codex CLI 编入蜂群的工程实战。"
sources: ["raw/articles/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md"]
updated: "2026-11-30"
---

# 反重力 /swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂

## 来源信息
- **作者**：翻斗花园二蛋
- **发布时间**：2026-11-27
- **原文链接**：[微信公众号](https://mp.weixin.qq.com/s/GZxr8BdmRDIh1OiqHc8HiA)
- **社区源码线索**：Chasen（`@chasen_liao`）2026-11-22 X 长文对 [[entities/实体_Antigravity|Antigravity]] `swarm_board` 插件源码、4 份内置 Skill 与本机 6 场日志的拆解（未直接翻阅官方闭源后端，细节以其所读当前版本源码为准）。

## 核心要点

1. **Antigravity 四种并发协作模式边界**：
   - **普通 Subagent（`invoke_subagent`）**：单线外包，子代理仅将结论交回主 Agent，复测需由主 Agent 转手派发。
   - **`/boost`**：单点死磕，围绕同一疑难问题或单模块深设计多轮接力（首轮找根因修补，后续轮次挑漏洞重测）。
   - **`/teamwork`**：分阶段大迁移，先对齐范围和验收标准，不同角色在专用目录按里程碑推进，每阶段交独立角色审核。
   - **`/swarm`**：跨线并行加交叉返工，适用于至少能拆出两条不抢同一文件的独立线、且需要第三人拿同一份样本交叉实测的场景；成员将证据贴到共享黑板，验收员按楼层号核对后直接点名作者打回返工，不打扰主 Agent。

   ![Antigravity 四种多 Agent 模式对比](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbyxsGZJPia2KMw4jdkV8h9HjbujeA0kLugtnxDBJXljPup9hgyl7YYDB3icpia775jQOslz7Mx1iazWj5Se3heKKGa9dylIXRCt0PU/640?from=appmsg&watermark=1#imgIndex=1)
   *图注：Antigravity 中 Subagent、/boost、/teamwork 与 /swarm 四种协作模式的边界划分*

2. **三文件共享黑板与 0 Token 休眠不漏帖机制**：
   - 协调者大脑目录下的 **3 个纯文本文件** 支撑整个 Swarm 状态：`board.jsonl`（只追加的 Append-Only 日志，记录全局递增楼层号 `seq`、`agent`、正文、时间戳；超 8 人拆多频道时通过 `control` 控制帧事件溯源重放可见性）、`members.json`（花名册与签到表，含会话 ID、角色、工作区模式、4 个进度游标，并将 `desired_model` 与 `applied_model` 拆分以支持热切模型）、`swarm.json`（记录版本号、`swarm_id` 与 `local` 等后端类型，`main.mjs` 亦预留了 `remote_board` 远端 NDJSON 增量流与断线 `resync` 接口）。
   - **三层防空转与防漏帖配合**：① `swarm_wait{since: N}` 触发 `wait-check hook` 直接终结当前回合，会话挂起实现待机 **0 Token** 消耗，仅在被 `@name`、`@all` 或 `@#channel` 时注入消息唤醒；② **Stop Hook 竞态闸机** 在成员读完准备休眠但恰好有新帖落板时拦下休眠请求，更新 `last_park_blocked_seq` 并提示先 `read_board`；③ 侧边栏 `statusOf()` 不盲信登记簿 `wake_mode`，直接读取各成员 `transcript.jsonl` 尾部判活。

   ![Swarm 三文件共享黑板与 0 Token 休眠机制](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFby8s3GDvvsY4f4iciaVPxYqINHZUFiaat8ibEW4DZTsLkowUESn3fhX6AKK37T3GZzanKR3P4o7PZtuAHI0dvT0jC8b6vffn9gVG4E/640?from=appmsg&watermark=1#imgIndex=2)
   *图注：Swarm 底层三文件结构与 0 Token 休眠防漏帖机制*

3. **`/swarm` 与 Agent Team 的核心架构差异**：
   - 常见 Agent Team（参见 [[concepts/概念_Claude_Code多智能体协同机制|Claude Code 多智能体协同机制]]）采用**“共享任务单 + 点对点私信信箱（Mailbox）”**；Antigravity `/swarm` 采用**“公开黑板 + 楼层号留证 + 点名唤醒”**。
   - 具体差异体现在四点：① 信息集中在单一 `board.jsonl` 按 `#seq` 回看，无需翻多个信箱拼现场；② `swarm_wait` 挂起至 0 Token 并由 Stop Hook 防竞态漏帖；③ 运行时内置 `workspace: "share"` 独立工作副本、`fork` 克隆会话历史与保留记忆原地热切模型；④ 界面将楼层帖子与 `Hive / Graph` 时间轴联动回放。

   ![Swarm 与 Agent Team 架构对比](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbzial6kDmFViahHficc5NjTREQ43P8JC3tPCBx5IhJibQ58uXwiaYDbreZMqd8LHCcZoXWHJlybpWrf1icB7ms0EfgR1T99Wgf4fFib5I/640?from=appmsg&watermark=1#imgIndex=3)
   *图注：Antigravity /swarm 与常见 Agent Team 协作底座对比*

4. **五条官方工程护栏与权限边界**：
   - **用 `#seq` 指针替代大段转述**：禁止复制长报告传话，直接引用楼层号并由验收员/同伴互点返工。
   - **并发改码用 `share`，清理前先合并**：只读排查用 `inherit`，多人改码用 `workspace: "share"`（类似 `git worktree`）或 `branch`；`kill` 成员会连带删掉其独立工作区，且被 `kill` 的名字不可复用。
   - **额度耗尽原地热切模型**：工蜂回到 `waiting` 后调用 `swarm{action:"model"}` 保留记忆换模型续跑。
   - **长任务挂 `monitor` 防静默卡死**：每 3 分钟检查一次，依据真实发帖号 `last_post_seq` 判活；黑板连续约 15 分钟无动静时自行停闹钟休眠。
   - **砍掉常驻 LLM 解说员 `narrator`**：改用静态 `plan.json` + 确定性前端 `hive.js` 渲染进度视图。此外，Swarm Worker 默认**无 `<subagents>` 权限**，浏览器或生图等子代理调用必须留给主会话 Coordinator。

5. **把本机 Codex CLI 编成 `@codex-bee` 工蜂**：
   - 利用 Worker 的本机 Shell 权限，以最轻量的 `gemini-4-hydrogen` 作为薄壳，调用本机 [[entities/实体_Codex|Codex]] CLI（`codex exec -s read-only` / `-s workspace-write`，`-o` 捕获输出），既节省 Antigravity 第三方模型额度，又引入异构模型家族的交叉审查视角。
   - 派活书（Brief）需强制约束“先发短帖报备防 `monitor` 3 分钟告警误判、严禁臆测代替输出、发完结果帖才允许调 `swarm_wait`”；返工时可通过去掉首轮 `--ephemeral` 并记录 `session id`，后续用 `codex exec resume <session_id> -` 热续接。

   ![Codex CLI 编入 Antigravity Swarm 工蜂工作流](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbxDXSGCOcO5SNicgocekf5aWcKdjWwk4J4jAjEpxarcH1vsATpMUNPT6bzWIKRNKmA3cmGnGrA2xRicuWf3tNRkeLwgoV9t7Kria0/640?from=appmsg&watermark=1#imgIndex=4)
   *图注：使用 gemini-4-hydrogen 薄壳将本机 Codex CLI 编排为 /swarm 审查工蜂*

## 关键引文

> "Agent Team 像‘看板领任务 + 内部发私信’的敏捷小组；`/swarm` 像‘共用一块大白板 + 按楼层留证打回’的作战室。如果任务需要密集交叉复核，又在意待机成本和写盘隔离，`/swarm` 会更顺手。"

> "能靠协议和代码算出来的视图，绝不多养一个常驻 LLM 去盯。"

## 关联页面
- [[entities/实体_Antigravity|Antigravity]]
- [[entities/实体_Codex|Codex]]
- [[concepts/概念_多智能体协调|多智能体协调]]
- [[concepts/概念_Claude_Code多智能体协同机制|Claude Code 多智能体协同机制]]

> 📎 **物理文献**：[[raw/articles/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md]]
