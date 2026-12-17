---
type: concept
tags:
- AI-Agent/coding
summary: 围绕基础大模型构建的宿主与编排系统（Harness Engineering），负责编排执行、思考规划、工具行动、上下文感知管理、产物存储与评估。
sources:
- wiki/sources/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a.md
- wiki/sources/2026-07-03_Prompt,-context,-harness-&-loop-engineering_19f29f.md
- wiki/sources/2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57.md
- wiki/sources/2026-07-27_Graph-engineering-clearly-explained_19fa57.md
- wiki/sources/Brownfield_Agentic_Engineering.md
- wiki/sources/DeepSeek_Harness_插件生态解析.md
- wiki/sources/OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重.md
- wiki/sources/刚刚，DeepSeek Harness震撼开源：一切皆插件.md
- wiki/sources/搜索没有变便宜，但 Agent 把它拆成了新的供应链.md
- wiki/sources/深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md
- wiki/sources/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md
- wiki/sources/从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md
- wiki/sources/告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness.md
- wiki/sources/Piccolo：递归自我进化的决策模型.md
- wiki/sources/深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路.md
- wiki/sources/Super-agent 设计探索：迈向更自主的 Agent 系统.md
- wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md
- "wiki/sources/AI应用后训练纯幽默.md"
- "wiki/sources/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md"
- "wiki/sources/Loop Engineering 详解：从管理执行到设计自收敛的循环.md"
- "wiki/sources/yetone 的魔法：magpie 是怎么让 AI 自己维护项目的.md"
- "wiki/sources/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md"
- "wiki/sources/从OpenClaw，怎么走到了Super Agent？.md"
- "wiki/sources/新模型Jev_爆红一周_不生成文字只输出概率却被玩出了花.md"
- "wiki/sources/腾讯开源 LoopForge.md"
- "wiki/sources/这是一篇把RSI讲明白的科普级综述.md"
- "wiki/sources/Google悄悄大改了多智能体架构！.md"
- "wiki/sources/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md"
updated: '2026-12-17'
aliases:
- Harness Engineering
- 宿主系统工程
- 宿主编排工程
- 外壳工程
- 概念_Harness_Engineering
---

# 概念：Harness Engineering

## 定义

**Harness Engineering（外壳工程 / 宿主工程）** 是围绕基础模型（Raw Model）构建的那套系统工程。它编排 Agent 的执行逻辑，决定模型如何思考规划、调用工具行动、感知管理上下文、存储中间产物以及评估输出结果。

在行业中存在一个经典共识：**“如果你不是模型，你就是 Harness（If you’re not the model, you’re the harness）”**。

Beren Millidge 将其进行了精确的硬件系统类比：
- **Raw LLM**：CPU（无 RAM、无 Disk、无 I/O）
- **Context Window（上下文窗口）**：RAM（高速但空间受限）
- **External Databases（外部数据库）**：Disk（容量大但速度慢）
- **Tool Integrations（工具集成）**：Device Drivers（设备驱动）
- **Harness（宿主系统）**：Operating System（操作系统 / OS），负责调度和管理上述所有部件，如同 Lilian Weng 所说，它封装了复杂的底层逻辑，保持接口规范简洁。

## Harness 的三大设计模式

1. **工作流自动化（Workflow Automation）**：目标导向的计划-执行-观察-改进循环，驱动模型自主分析运行轨迹与失败原因。
2. **文件系统即持久记忆（Filesystem as Persistent Memory）**：避开受限的上下文窗口，将实验日志、代码 diff、错误追踪落盘为物理文件，利用 shell/bash 标准接口进行读写。
3. **子代理与后台任务（Sub-agents & Background Tasks）**：主代理派生子代理进行并行任务分工，配套显式的进程管理（启动、查看日志、取消、合并结果）。

## 编码智能体标准工具箱

一个完备的编码 Harness 包含：文件系统工具（glob/grep/read/write/edit）、shell/git、MCP 协议组件、搜索与浏览器、后台任务与子代理委托。

## 可靠执行控制

生产级 Harness 必须明确将**状态（State）与记忆（Memory）解耦管理**。状态绑定于当前 Run，通过在每个超级步骤（Superstep）后写入 Checkpoint 记录执行进度以防意外崩溃，支持中断恢复和新分支分叉（Fork）；而记忆则跨 Runs 留存，多智能体协同下需通过 Scope 机制进行隔离（如 `memory.scope("/agent")`）以防认知冲突。详见 [[概念_Agent内存与状态管理]]。

### 棕地系统的纠偏沉淀法则（Harness as Accumulated Defenses）

在老旧遗留代码库的智能体工程中（详见 [[concepts/概念_Brownfield_Agentic_Engineering_棕地智能体工程]]），Addy Osmani 提出：**“每一次重复出现的人工 Review 纠偏，都是 Harness 缺失的一块拼图（Every repeated correction is a missing piece of the harness）”**。
- **职责清晰分层**：Instructions（指令）记录仓库特有反直觉事实与历史约束；Skills（技能）封装可复用操作流程（如爆炸半径检查、Schema 校验）；Harness（宿主）提供工具、权限、门禁与恢复环境。
- **机制机械化下沉**：反复出现的人工审查意见不应寄希望于大模型在长上下文中自发记忆，而应及时下沉为 Lint 规则、Git Hook、类型契约、CI 测试或确定性阻断逻辑，使 Harness 成为团队决定不再为相同错误支付二次代价的沉淀集合。

### 分层早停与防路径震荡控制

在生产级 Agent Loop 设计中，Harness 需具备细粒度的运行时控制机制：
1. **分层早停（Hierarchical Early Stopping）**：由“模型 Thought 置信度打分”、“连续步信息增益（Embedding 相似度）”和“任务类型步数上限”构成；关键依赖工具返回的**确定性硬信号**（明确答案、非空数据、单元测试通过）作为早停终极锚点，防范模型置信度幻觉。
2. **失败记忆（Failure Memory）遏制路径震荡**：针对反复调用相同失败 Action 的问题，Harness 在内存中维护带滑动时间窗口（TTL）的 `(tool_name, params_hash)` 失败字典；当窗口期内相同工具及参数连续失败达阈值（如 $\ge 2$ 次），强行阻断执行并注入反思提示词，驱动 Agent 探索替代分支。
3. **无人值守安全审批矩阵**：将操作分级为只读（自动执行）、低风险（异步报告与事后复核）与高风险（阻断等待人工确认），配合全局 Token/资金预算限额与高危模式自动熔断。

### 专用决策模型嵌入与六类子场景控制（Piccolo 范式）

针对高频状态机流转与策略判断，将通用大模型与专用判断模型（System 1 Decision Model）解耦成为主流趋势。以 [[entities/实体_Piccolo|Piccolo]] 为代表，专用决策模型深度嵌入 Harness 编排流，在六类子场景提供百毫秒级的确定性判断与校准概率：
1. **工具选择**：结合任务意图与参数依赖，在候选工具池中选择最佳 API（如查交付日期调用订单系统）；
2. **模型路由**：结合任务复杂性与成本预算分配基座模型；
3. **上下文与记忆**：过滤噪声与过期事实（如历史天气），持久化关键用户偏好与状态（如食物过敏史）；
4. **权限与信任**：安全策略门禁拦截（如仅允许保存草稿，阻止直接对外发布）；
5. **完成验收**：评估工具产物与事实证据是否达成目标终止条件；
6. **失败恢复**：面对执行异常或超时，判断是否触发重试、回退或人工介入。
配套开源的场景基准 **HarnessJevBench** 为评测 Harness 内部各环节的决策质量提供了标准化量化工具。

## 生产级 Harness 的 11 大核心组件

根据业界前沿实践（如 Anthropic Claude Code、OpenAI Agents SDK 等），一个生产级的 Harness 包含以下 11 个核心模块：

1. **Orchestration Loop（编排循环）**：系统的“心脏”，实现 Thought-Action-Observation (TAO) / ReAct 心跳循环，管理 Turn 轮次。
2. **Tools（工具层）**：定义工具 Schema（参数与描述），负责沙箱执行、结果捕获与格式化反馈。
3. **Memory（记忆层）**：包含单会话短期记忆（聊天历史）和跨会话长期记忆（如 `CLAUDE.md` 项目索引、JSON Store 等）。
4. **Context Management（上下文管理）**：对抗“上下文 rot（退化）”，通过压缩历史、Observation 遮蔽、懒加载等手段筛选最高信号的 Token。
5. **Prompt Construction（提示词构建）**：分层堆叠系统提示词、工具定义、记忆文件和历史，保证关键上下文放置在两端。
6. **Output Parsing（输出解析）**：配合原生工具调用（tool_calls），基于 Pydantic 等 Schema 进行强约束解析，辅以重试机制。
7. **State Management（状态管理）**：利用图/字典维护运行状态，支持 super-step 级别的 Checkpoint 与断点恢复。
8. **Error Handling（错误处理）**：对故障进行分类处理（瞬时退避重试、LLM 反馈可恢复、用户干预、确定性崩溃），防范 Compound Error。
9. **Guardrails（护栏与安全）**：输入/输出/工具执行的多级审核与 tripwire 瞬间熔断机制，实现权限隔离。
10. **Verification Loops（校验回路）**：整合静态测试/Lint/推理校验，给 Agent 自我纠错与验证机会，能显著提升交付质量。
11. **Subagent Orchestration（子代理编排）**：支持 Fork（同上下文拷贝）、Teammate（多终端协作）与 Worktree（独立 Git 分支隔离）等协同模式。

## Ralph Loop 工程协作模式

针对长生命周期且跨 context window 的复杂任务，业界提出了 **Ralph Loop（双阶段协作模式）**：
1. **Initializer Agent（初始化阶段）**：负责一次性地设置开发脚手架，包括运行初始化脚本、建立进度追踪文件（Progress File）、列出功能清单，以及提交初始 Git commit。
2. **Coding Agent（增量迭代阶段）**：在后续的每个会话中，该 Agent 通过读取物理文件（Git 日志、进度文件）来恢复上下文，挑选优先级最高且未完成的任务进行编码、验证与 Commit，并在退出前更新进度摘要。

该模式利用**物理文件系统（Filesystem）**作为跨上下文窗口的连续性载体，极大地增强了智能体长周期复杂任务的完成率。

## 现代 Harness 架构演进：微内核、插件模型与权威事件流

随着以 [[entities/实体_DeepSeek_Harness|DeepSeek Harness]] 与 [[entities/实体_Codex|Codex]] 为代表的现代生产级智能体框架开源，Harness Engineering 进一步确立了以下关键架构范式：

1. **声明式 vs 命令式两种插件世界观**：
   - **声明式模型（如 Codex）**：插件为磁盘静态资源（Markdown Skill、MCP JSON 配置、外部 Shell 脚本），由操作系统管理外部进程生命周期。门槛低且简单，但无法在 Harness 进程内注册带状态服务；
   - **命令式微内核模型（如 DSH / Cordis）**：插件直接运行在 Harness 进程中，持有内部状态并支持跨插件直接函数调用与依赖注入。依托 [[entities/实体_Cordis|Cordis]] 运行时的副作用跟踪、撤销条（Disposer）与事务性 HMR（热模块替换），保障进程内热更新不留悬空引用。
2. **一切皆插件与 Agent Loop 控制流解耦**：
   - 将能力严格拆分为**接口（Interface）**、**实现（Implementation）**与**消费者（Model Tool）**三层；
   - 传统 Harness（如 Codex）将 `run_turn()` 控制流硬编码在核心二进制中，仅提供固定 Hook 插槽；而现代微内核 Harness 将 Agent Loop 自身解耦为可插拔插件（如 DSH `ctx.agentLoop`），允许在运行时动态将控制流替换为多 Agent 协作循环或并行流式调度，为 [[concepts/概念_RSI递归自我改进|Self-Harness（外壳自进化）]] 提供了物理插槽。
3. **权威会话流（Session Log 即唯一事实源）**：
   - 坚持“凡是模型看见的内容，都必须能从日志中重建”原则。系统提示词组装、环境变量、流式 Chunk、工具调用与结果、权限切换全量写入追加式事件流，作为界面回放、持久化（JSONL/SQLite）、Resume 和 Fork 的统一事实基础，彻底解决调试与审计黑盒难题。
4. **运行时交通规则与单调安全守卫**：
   - 交互严格拆解为 Turn 与 Step；
   - 工具调用经过前置策略、单调不可逆守卫（被拒绝的操作不得被后续插件重新放行）、执行包装与后置处理；
   - 调度器允许连续只读调用并行，写操作自动成为独占屏障（Barrier）；支持运行中消息排队与带回执的实时转向（Steering）。
5. **PTC 模式（Programmatic Tool Calling）**：
   - 通过 Code Mode SDK 向模型暴露代码运行环境，模型可编写 TypeScript/Python 脚本在单次 `run_code` 中批处理多步工具调用，显著削减多轮往返的 Token 与延迟开销。
6. **Fail-Closed 默认安全原则与插件权限隔离**：
   - 默认采用 `workspace-write` 沙箱并配合审批机制；当系统无法确认隔离策略完全生效时，主动拒绝执行（Fail-Closed）而非静默降级为无保护运行。在插件化微内核中，工具审批机制无法自动等同于插件代码沙箱，需配备可插拔权限门禁（如能力锁与静态审计）防范凭据泄露。
7. **宿主外壳扩展范式（从单体工具到二级总线与远程管道）**：
   - 现代 Harness 的 UI 与交互层正向“扩展总线”演进（如侧边栏作为插件挂载中心，承载文档预览、任务看板与子 Agent 管理）；
   - 面对长时程无人值守任务，审批通道从本地交互向多端远程（如移动端/IM 审批卡片）延伸，使 Harness 具备长链路脱机运行的管控能力。
8. **强制模块化解耦与 Crate 隔离（Codex Harness 实践）**：
   - [[entities/实体_Codex|Codex Harness]] 将底层源码解耦为约 118 个独立的 Rust Crate，并在 `AGENTS.md` 中立下“**Resist adding code to codex-core**”（禁止往 codex-core 里面写代码）的防膨胀工程铁律；
   - 将最易恶性膨胀的 Core 逻辑与数据协议层（`codex-protocol` 规范 Op/Event）、服务层（`codex-app-server` 暴露标准 JSON-RPC 接口抹平 TUI 终端与 Desktop 桌面端差异）、会话持久层（`codex-rollout` 存为 Trace 文件或 SQLite）彻底解耦，改动局部仅局部增量编译；
   - 在执行流上建立 Task $\to$ Turn $\to$ Sampling 三层嵌套循环与 `FuturesOrdered` 并发执行+时序回写拼装机制；同时引入 World State 增量 Diff 补丁保护 Prefix KV Cache，并以跨窗口 **Token Budget**（Thread Hint 便签 + Notes 虚拟文件系统 + History 轨迹回溯）替代传统破坏性 Compaction，为超大型生产级 Harness 树立了高内聚、低耦合与高确定性的架构典范。
9. **Super-agent 架构：存算分离、BYOM 与外部自愈回路（DeepSeek Harness 实践）**：
   - **两层解耦实现存算分离与 Bring Your Own Machine（BYOM）**：第一层将推进 Agent Loop 的计算（云端无状态弹性容器）与会话状态（持久化数据库）解耦，摆脱单机生命周期限制；第二层将云端 Agent Loop 与用户重状态物理执行环境（未提交修改、内网凭据、本地工具链）解耦，端侧仅需部署轻量无状态 daemon（手）负责执行命令与回传结果，支持日常个人电脑接入及间歇在线设备任务自动唤醒；
   - **双层架构与 Thread 订阅直通**：常驻 Router 层负责跨信道全局交互与分派（支持 Prefill 并行批处理），独立 Worker 层专注单任务高质量执行；同一 Thread 连续事件由程序建立**直接直通（Fast Path）**发往 Worker，避免 Router 中心节点性能拥堵（实证减少 30% 路由决策并节约 37% 读缓存 Token）；
   - **全双工异步 ReAct 与外部 Watchdog Control Loop**：以异步 `start()` / `stop()` 消除前台对话阻塞；在主系统外配置独立的 **Watchdog Session** 作为外部控制回路，兼顾基础设施状态与任务语义进展监控，并支持自然语言在线热修提示词与规则。
10. **端到端效率函数与三层优化范式（MiniMax Code 实践）**：
    - MiniMax Code 确立了以 $\text{Efficiency} = \frac{\text{交付的有效工作}}{\text{付出的稀缺成本}}$ 为核心的 Harness 优化目标函数，在与 Claude Code 跑分打平的前提下将 Token 消耗降低 57%：
      - **Token Efficiency**：首创 **Window Freeze**（字节级冻结系统提示词与工具目录，变更仅后置追加，保住前缀缓存，未命中减少 95%）、**Tool Search**（高频常驻、低频按需动态查询，开销降 23 倍）、**PTC 沙盒过滤**（QuickJS 沙盒就地消化复杂多步调用结果）、**60% 水位提前历史压缩**（保留走通的命令与试错教训）及**网页/桌面语义差异（Semantic Diff）批处理**；
      - **Attention Efficiency**：**Bunny 主管**（Coordinator + Worker 模式），拆解多任务并跟盯进度，支持 `/btw` 终端旁路插问，建立外置 500-token 规矩账本防漂移，并发现多智能体“大带小”（M4 总管 + Flash 工蜂）省 55%~77% 成本；
      - **Leverage Efficiency**：开放 `mcode-stack` 研发技能库，首创 **Mini Apps** 人机双轨模式（人看可视化界面，AI 走底层工具接口）。

## MEA 循环与审计驱动状态转换（LongHorizon-Harness 范式）

针对长时跨界面/长链路复杂任务，[[entities/实体_LongHorizon-Harness|LongHorizon-Harness]] 提出了突破传统单会话轨迹中心模型的 **Manage-Execute-Audit (MEA)** 状态机范式：

1. **从“长上下文轨迹”转向“审计状态机”**：
   - 传统单会话 Harness 将执行、状态记录与自评全揉在同一条不断变长的轨迹中，引发 Compounding Errors（滚雪球偏差）、Goal Drift（目标漂移）与 [[concepts/概念_Context_Rot_上下文衰退|Context Rot]]。
   - MEA 循环将长任务重定义为**环境状态转换管理**：每轮抛弃上一轮高噪声的原始工具轨迹，仅跨轮沉淀由 Requirement、Artifact、Fact 构成的受审计状态账本。
2. **三角色结构隔离与外层包裹定位**：
   - **Manager**：持有状态账本与原始需求，无环境直接操作权限，动态生成有界子任务契约（Subtask Contract）；
   - **Executor**：唯一被允许修改环境的主体，在每轮全新受限上下文中运行，包裹 [[entities/实体_Claude_Code|Claude Code]] 或 [[entities/实体_Codex|Codex]] 作为底层执行引擎；
   - **Auditor**：仅具只读权限，从外部物理环境重新取证，基于完成度（Completion）、完整性（Integrity）与契约合规（Contract Audit）三维控制信号硬性决定是否提交状态；
   - **定位边界**：底层 Coding Agent 负责单轮将代码/操作做出来，MEA 外层循环负责把守状态门禁，决定哪些局部产物有资格累积进长期可信进度。

## 代表实践

- [[entities/实体_Claude_Code|Claude Code]]：Anthropic CLI 编码智能体，高度集成了 Harness 工程哲学。
- [[entities/实体_Codex|Codex]]：OpenAI 编码智能体系统，代表了经典的声明式插件模型。
- [[entities/实体_DeepSeek_Harness|DeepSeek Harness (DSH)]]：DeepSeek 开源的命令式微内核智能体框架。
- [[entities/实体_LongHorizon-Harness|LongHorizon-Harness]]：阿里高德开源的审计状态机长时 Agent 编排框架，通过 MEA 三角色解耦与外层契约包裹底层 Coding Agent。
- [[entities/实体_AutoResearch|美团 AutoResearch Harness]]：算法模型自主研究系统，通过无状态触发+有状态文件、Spawn-Converge 图探索与二级人机校验 Skill 草稿机制，解决长周期异步训练与可信度防线。
- [[entities/实体_方舟AI会场_Harness|淘天方舟 AI 会场 Harness]]：支持 C 端投放与真实货品运营的业务 Harness，通过会场域三维认知、OSS 虚拟工作区与确定性质检自迭代环境，突破 AI 生成仅停留在静态 Demo 页面的局限。
- [[entities/实体_Piccolo|Piccolo]]：专为 Harness 六类子场景与游戏/数据流提供快速确定性判断的专用决策模型。

- [[entities/实体_Antigravity|Google Antigravity Harness]]：在 `SWE-sweep` 基准上，保持 Gemini 4 Neon 权重不变，仅将 `Mini-SWE harness`（12.8%）替换为原生 `Provider harness`，得分跃升至 **39.0%**（3 倍以上）；单会话 `Orchestrator` 模式通过规划模型（Neon）与轻量执行模型（Hydrogen）按失败/未决条件自动交接，在 `Terminal-Bench 4.0/4.1` 上平均配额降 **24%**、速度提 **19%**。
- [[entities/实体_MiniMax_Code|MiniMax Code]]：MiniMax 开源的编程智能体系统，首创 Window Freeze 字节级前缀保活、QuickJS 沙盒 PTC 程序化工具调用与 Bunny 协调者架构，在任务评测与 Claude Code 持平的同时降低 57% Token 开销。

## 来源与参考

- [[sources/刚刚，DeepSeek Harness震撼开源：一切皆插件|刚刚，DeepSeek Harness震撼开源：一切皆插件]]
- [[sources/深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子|深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子]]
- [[sources/DeepSeek_Harness_插件生态解析|DeepSeek Harness 插件生态解析]]
- [[从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队]]
- [[告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness]]
- [[OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重]]
- [[wiki/sources/Piccolo：递归自我进化的决策模型.md|Piccolo：递归自我进化的决策模型]]
- [[wiki/sources/深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路.md|深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路]]
- [[wiki/sources/Super-agent 设计探索：迈向更自主的 Agent 系统.md|Super-agent 设计探索：迈向更自主的 Agent 系统]]
- [[concepts/概念_RSI递归自我改进]]
- [[concepts/概念_Harness优化阶梯]]
- [[concepts/概念_RSI递归自我改进|Self-Harness (RSI 自主外壳进化)]]
- [[sources/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a|The Anatomy of an Agent Harness]]
- [[sources/2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57|Agent memory and state are not the same thing!]]
- [[wiki/sources/Brownfield_Agentic_Engineering.md|Brownfield Agentic Engineering]]
- [[wiki/sources/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md]]
- [[wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md|Loop engineering, clearly explained!]]

- [[wiki/sources/Google悄悄大改了多智能体架构！.md]]
- [[wiki/sources/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md]]
