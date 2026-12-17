---
type: entity
tags:
- AI-Agent/coding
- AI-Agent/context-engineering
- AI-Agent/multi-agent
summary: Google 推出的专业级 AI Coding Agent 与开发环境（CLI 工具 agy），支持深度项目编排、Hooks 扩展机制、长程会话管理及基于三文件共享黑板的 /swarm 多智能体协同。
sources:
- wiki/sources/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md
- wiki/sources/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md
- "wiki/sources/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md"
- "wiki/sources/Google悄悄大改了多智能体架构！.md"
updated: '2026-12-04'
---

# 实体：Antigravity

## 简介

**Antigravity** 是 Google 推出的专业级 AI 编程助手与智能体开发套件（包含核心命令行工具 `agy` 与深度集成的桌面开发环境）。它与 [[entities/实体_Claude_Code|Claude Code]]、[[entities/实体_Codex|Codex]] 并列为主流的高自主性 AI Coding Agent 基础设施。

## 核心系统架构与交互机制

### 1. 运行时会话管理与日志流水
- **会话持久化**：以会话 ID（`conversation-id`）为单位存储于 `~/.gemini/antigravity-cli/brain/<cid>/` 目录；
- **真实流水记录**：通过 `.system_generated/logs/transcript_full.jsonl` 逐步（`step_index`）无损记录所有交互步骤，包含 `USER_INPUT`、模型思维过程与工具调用轨迹；
- **分叉机制（/fork）**：支持从现有会话分叉创建新分支，分叉后新分支从分叉步号开始记录独立会话。

### 2. Hooks 扩展机制与生命周期
Antigravity 提供了强大的零侵入扩展机制（配置文件为 `~/.gemini/config/hooks.json`），允许开发者在 Agent 关键生命周期注入自定义逻辑：
- **`PreInvocation` 钩子**：在每次模型推理前触发，支持动态向当前上下文中注入指令或状态（如 `injectSteps -> systemMessage`）；
- **应用场景**：可用于实现 [[concepts/概念_Post_Compact_Rehydration_压缩后状态回水|Post-Compact Rehydration]]（压缩后无损状态回水）、工作区安全规则前置拦截与外部状态同步。

### 3. 上下文压缩机制（Compaction）
- **触发阈值**：当上下文窗口累计达到约 256K tokens（262,144）或用户输入 `/compact` 时触发；
- **表现形态**：生成 `type == "CHECKPOINT"` 记录，并以一段 `<CONTEXT_SUMMARY>` 概括历史，可通过外挂回水机制进一步消除压缩带来的上下文衰退（Context Rot）。

### 4. 多智能体并发协作体系与 `/swarm` 黑板架构
据 [2026-11-27 来源] 结合社区源码拆解（Chasen `@chasen_liao` 2026-11-22 对 `swarm_board` 插件与内置 Skill 的分析）：
- **四种多 Agent 模式分工**：
  - **普通 Subagent（`invoke_subagent`）**：单线外包，仅将结论交回主 Agent；
  - **`/boost`**：单点死磕，围绕同一疑难问题或单模块多轮接力挑错与重测；
  - **`/teamwork`**：分阶段大迁移，在专用目录按里程碑推进并由独立角色分阶段审核；
  - **`/swarm`**：跨线并行加交叉返工，两条以上独立工作线并行推进，验收员核对共享黑板后直接点名作者返工，不打扰主会话。
- **`/swarm` 三文件共享黑板**：状态保存在协调者大脑目录下的 3 个纯文本文件中——`board.jsonl`（Append-Only 日志，记录 `seq` 楼层号与 `control` 频道控制帧）、`members.json`（花名册、4 个进度游标及拆分 `desired_model`/`applied_model` 支持热切模型）、`swarm.json`（版本号、`swarm_id` 与后端类型，预留 `remote_board` 接口）。
- **0 Token 休眠与防漏帖三层机制**：`swarm_wait{since: N}` 触发 `wait-check hook` 终结当前回合实现待机 0 Token，仅被 `@name`、`@all` 或 `@#channel` 唤醒；Stop Hook 竞态闸机拦截“刚闭眼来新帖”并更新 `last_park_blocked_seq`；侧边栏 `statusOf()` 直接检查各成员 `transcript.jsonl` 尾部判活。
- **工程护栏与权限边界**：支持 `workspace: "share"` 独立工作副本（`kill` 会连带删除副本，需先合并）、`fork` 克隆会话、`swarm{action:"model"}` 保留记忆原地热切模型、`monitor` 巡检员（每 3 分钟依 `last_post_seq` 判卡死，连续约 15 分钟静默则自休眠）、以及用静态 `plan.json` + 确定性前端 `hive.js` 替代旧版常驻 LLM 解说员 `narrator`。Swarm Worker 默认**无 `<subagents>` 权限**，浏览器或生图子代理需留给 Coordinator 代调。

- **单会话双模型协作模式 `Orchestrator`（2026-11-12）**：同一轮任务内由规划模型（默认 Gemini 4 Neon，可选 Carbon 或 Claude Opus 5.5）先只读查看代码并制定方案与重规划条件，再交由轻量执行模型（默认 Gemini 4 Hydrogen）改代码与跑测试；若同一测试连续两次失败、接口返回不符或遇到未决设计选择，控制权自动交回规划模型（`Terminal-Bench 4.0/4.1` 平均配额降 24%、速度提 19%）。
- **五层集群架构与工程细节（2026-12-02 对 `2.35.2` 桌面端与 `agy 1.5.6` CLI 静态分析）**：
  - **指挥与通信**：Coordinator 仅调用 `swarm`、`post_message`、`read_board`、`swarm_wait` 四个工具；`board_cache.mjs` 核对 `inode` 与首尾校验字节后按 `since: lastSeq` 增量读取 `board.jsonl`；前端提供带权重有向箭头的 `Graph` 视图回放。
  - **执行、验收与保障**：Go 运行时提供 `inherit`（默认共享）、`share`（独立工作树）与 `branch`（完整克隆）三种 `workspace` 模式；每 2–4 个执行成员配 1 名只读 `@verifier` 跨模型交叉验收；`@monitor` 针对 5 类停滞每 3 分钟巡检（同停滞约 10 分钟内仅提醒 1 次，连续 3 次无响应或约 15 分钟无新消息休眠）。
  - **实证与成本边界**：相同 Gemini 4 Neon 权重下，从 `Mini-SWE harness`（12.8%）切换至 Antigravity 原生 `Provider harness` 后，`SWE-sweep` 得分升至 **39.0%**；实际项目中 5 成员集群配额消耗约为单智能体的 **4–5 倍**，仅适合可按目录/模块无冲突拆分且有自动化测试与 `@verifier` 兜底的任务。

## 关联

- [[entities/实体_Claude_Code|实体_Claude_Code]]
- [[entities/实体_Codex|实体_Codex]]
- [[concepts/概念_多智能体协调|概念_多智能体协调]]
- [[concepts/概念_Post_Compact_Rehydration_压缩后状态回水|概念_Post_Compact_Rehydration_压缩后状态回水]]
- [[concepts/概念_上下文工程|概念_上下文工程]]
- [[sources/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案|Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案]]
- [[sources/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂|反重力 /swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂]]

- [[sources/Google悄悄大改了多智能体架构！|Google悄悄大改了多智能体架构！]]
