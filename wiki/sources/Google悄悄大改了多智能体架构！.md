---
type: "source"
tags: ["AI-Agent/multi-agent", "AI-Agent/coding", "AI-Agent/context-engineering"]
summary: "拆解 Google Antigravity 2026 年 11 月上线的原生多智能体架构：/swarm 五层集群设计（Coordinator、共享看板增量缓存、独立工作树、跨模型只读 @verifier、@monitor/@narrator 保障）、Orchestrator 双模型交接，以及 SWE-sweep 从 12.8% 跃升至 39.0% 的实测边界。"
sources: ["raw/articles/Google悄悄大改了多智能体架构！.md"]
updated: "2026-12-04"
---

# Google悄悄大改了多智能体架构！

## 来源信息
- **作者**：Datawhale
- **发布时间**：2026-12-02（剪藏于 2026-12-03）
- **原文链接**：[微信公众号原文](https://mp.weixin.qq.com/s/KWO0LidKz5r283rUoxJJNw)
- **分析依据**：谷歌官方技术文档、本地桌面端（`2.35.2`）与命令行工具（`agy 1.5.6`，含 Electron 界面层、Node.js 看板辅助服务与 Go 原生运行时）静态分析，以及配套学术论文与开发者实测。

## 核心要点

1. **两周三连发补齐原生多智能体工具链**：
   - 2026 年 11 月 10 日，`@antigravity` 在 [[entities/实体_Antigravity|Antigravity]] 桌面端和 CLI 上线内置 `/swarm` 命令，上线两天即启动数万个智能体集群；
   - 11 月 12 日，`@Google` 发布轻量执行模型 Gemini 4 Hydrogen 与单会话双模型协作模式 `Orchestrator`；
   - 11 月 18 日，[[entities/实体_DeepMind|Google DeepMind]] 发布面向复杂软件工程的 [[entities/实体_Gemini|Gemini 4 Neon]] 并设为 `Orchestrator` 默认规划模型；次日 `@googlecloud` 发文阐述支撑该设计的 5 种多智能体编排模式。

2. **指挥层：协调器轻量调度与 `Orchestrator` 双模型自动交接**：
   - **Swarm 协调器（`Coordinator`）**：主会话仅调用 `swarm`（管理成员与模型）、`post_message`（向看板发消息）、`read_board`（读取进度）和 `swarm_wait`（挂起等待）四个工具，不直接改写业务代码，避免编译报错与大文件占满主上下文。
   - **`Orchestrator` 双模型协作**：同一轮单会话任务内，先由规划模型（默认 Gemini 4 Neon，可选 Carbon 或 Claude Opus 5.5）只读分析代码并输出方案及重规划触发条件，再交由轻量执行模型（默认 Gemini 4 Hydrogen）修改文件与运行测试；若同一测试连续两次失败、接口返回不符或遇到未决设计选择，控制权自动交回规划模型调整方案。

   ![Orchestrator 双模型协作交接机制](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cS9LVOaicBDmsVSicy3lrq2eAQ1lK2ibEfwKoX9j0m9FtSQNz3eIoFRicJn41CW6ADgXiaYMe9D9iaN2hYXy2PbLHdFyYJS2A6ApSlAHY/640?wx_fmt=png&from=appmsg#imgIndex=3)
   *图注：`Orchestrator` 在单次任务中于规划模型与轻量执行模型之间按状态自动交接*

3. **通信层：Append-Only 共享看板、增量缓存与 0 Token 休眠**：
   - 禁止成员私下点对点通信，统一通过追加写入的 `board.jsonl`（含递增序号 `seq`、发送者、正文、时间戳与频道）共享进度，并支持 `#parser`、`#ui` 等自定义子频道（用 `@#channel` 唤醒，系统拦截 `@#main`）。
   - `board_cache.mjs` 在恢复成员运行时先核对 `inode` 与首尾校验字节，确认未被截断或重写后仅加载 `since: lastSeq` 之后的新增消息，避免重读全量历史；待命成员调用 `swarm_wait` 后进入 `waiting` 状态，等待期间消耗 **0 Token**，仅在被 `@` 或 `@all` 提及时恢复；前端提供带权重有向箭头的 `Graph` 视图回放协作过程。

4. **执行层、验收层与保障层的工程护栏**：
   - **执行层（独立工作区防覆盖）**：禁止 `agent-1`/`worker-1` 等笼统命名，要求按职责命名（如 `@parser`、`@api-tests`），Brief 须写明负责目录、禁改目录与完成条件。Go 运行时提供三种 `workspace` 模式：`inherit`（默认共享，适合只读审查）、`share`（独立工作树，共享 Git 对象、独立分支提交，类似 `git worktree`）和 `branch`（完整克隆隔离）。`kill` 成员时会连带清理独立副本，须先合并已验证改动。
   - **验收层（跨模型只读 `@verifier`）**：每 2–4 个执行成员通常配 1 名只读验证员 `@verifier`，在全新上下文中逐行审阅 `diff`、核对文件路径与行号并重跑单测/竞态检测（如 `go test -race ./...`），支持指定与执行者不同的模型（如 Hydrogen 执行 + Carbon/Claude Opus 5.5 验收）实现 [[concepts/概念_Self_Verification_模型自验证|独立交叉验证]]。
   - **保障层（防停滞与全局视图）**：默认启动两个不参与编码的后台角色——`@monitor` 每 3 分钟（`*/3 * * * *`）排查全员卡在 `waiting`/`stopped` 的 5 类停滞情形并唤醒（同一停滞约 10 分钟/3 周期内仅提醒 1 次，连续告警 3 次无响应或约 15 分钟/5 周期无新消息自动休眠）；`@narrator` 增量读取 `board.jsonl` 并将全局进度写入不超过 64 KB 的 `view.json`。

5. **基准评测与学术研究实证（[[concepts/概念_Harness_Engineering_宿主编排工程|Harness]] 决定性能上限）**：
   - **SWE-sweep 基准**：[[entities/实体_Gemini|Gemini 4 Neon]] 权重不变，仅将极简单智能体环境（`Mini-SWE harness`，**12.8%**）换为 Antigravity 原生框架（`Provider harness`），得分跃升至 **39.0%**（3 倍以上；同表各自原生框架下 Claude Opus 5.5 为 10.1%、GPT-6.2 Sol 为 8.3%）；Gemini 4 Neon 在 Artificial Analysis Coding Agent Index 以 58.6 分居首，默认 `high` 推理下单项成本比 Gemini 4 Carbon 低 32%。
   - **Orchestrator 实测**：在 `Terminal-Bench 4.0/4.1` 上成功率接近单用 Gemini 4 Carbon，平均配额消耗降低 **24%**，完成速度提升 **19%**；Gemini 4 Hydrogen 在 `Terminal-Bench 4.1` 通过率达 **57%**（为 Gemini 3.8 Flash 18.2% 的三倍以上）。
   - **论文依据**：斯坦福与 SAP Labs 的 `CooperBench`（`arXiv:2601.13295`，652 个真实编码任务）证明重叠代码修改会使整体成功率下降约 **30%**；Google 与 MIT 的多智能体扩展规律研究（`arXiv:2512.08296`）表明独立子任务（财务推理）得分可高出单智能体达 **80.8%**，但强顺序依赖的规划任务拆分后反而下降 **39%–70%**；DeepMind 自纠错/自评偏差研究（`arXiv:2310.01798`、`arXiv:2404.13076`）与多候选测试筛选（`Large Language Monkeys`，`arXiv:2407.21787`）、多模型专向评审（`arXiv:2404.18796`，多发现约 35% 缺陷）解释了独立验收的必要性。

   ![SWE-sweep 不同 Harness 框架得分对比](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cS9rkly0esjJaQzdKSLkiabkHPD5xx5IeQWR97bKdWP67RhoOicoicpsRS3o4WZYGPTxlAoS3ZN8DFPQVEJ0mUdYP4vnqeiau4lfjpw/640?wx_fmt=png&from=appmsg#imgIndex=8)
   *图注：同一模型权重下从 Mini-SWE harness 切换至 Antigravity 原生 Provider harness 的 SWE-sweep 得分跃升*

6. **真实项目表现与适用边界**：
   - **正面实测（`ts-rust`）**：Theo Browne（`@theo`）使用 Gemini 4 Neon + `/swarm` 在不到 10 小时内将二进制产物从 47.44 MB 减至 7.97 MB、npm 包从 19.19 MB 减至 5.03 MB、增量构建耗时降至 46.2 ms、完整测试耗时缩短 48.6%，带验证的代码审查报告 21 个主要问题均无误报（无工具核对的架构问答 72 条仍有 10 条出错）。
   - **成本与边界**：Flavio Copes 的 5 成员网站审计集群耗时 9 分 42 秒、看板 14 条消息，`@verifier` 纠出 2 处统计错误，但配额消耗约为单智能体对话的 **4–5 倍**。因此常规局部改造宜用单会话 `Orchestrator`，仅当任务可按目录/模块无冲突拆分且具备自动化测试与独立 `@verifier` 时才应启动 `/swarm`。

## 关联实体与概念

- [[entities/实体_Antigravity|Antigravity]]
- [[entities/实体_Gemini|Gemini]]
- [[entities/实体_DeepMind|Google DeepMind]]
- [[concepts/概念_多智能体协调|多智能体协调]]
- [[concepts/概念_Harness_Engineering_宿主编排工程|Harness Engineering]]
- [[concepts/概念_Orchestrator_Worker_编排工模式|Orchestrator-Worker 编排工模式]]
- [[concepts/概念_Self_Verification_模型自验证|模型自验证]]

> 📎 **物理文献**：[[raw/articles/Google悄悄大改了多智能体架构！.md]]
