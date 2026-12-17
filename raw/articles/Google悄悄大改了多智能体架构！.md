---
title: Google悄悄大改了多智能体架构！
source: https://mp.weixin.qq.com/s/KWO0LidKz5r283rUoxJJNw
author:
  - "[[Datawhale]]"
published:
created: 2026-12-03
description:
tags:
  - clippings
  - AI-Agent/multi-agent
---
Datawhale Datawhale *2026年12月2日 23:56*

Datawhale干货

******深度： **谷歌 Swarm 集群拆解********

同一套大模型权重，不做任何微调，只把单智能体运行框架换成平台原生的多智能体框架，复杂软件工程基准测试得分就从 12.8% 升至 39.0%。

这是谷歌近期在 AI 编程平台 Google Antigravity 中公布的一组对比测试结果。过去半个多月里，谷歌接连发布新模型，并把一整套多智能体协作机制直接内置到了桌面端和命令行工具中。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cSib8VCHapYKp9TD3n4F7Vvq4iaN6hQ3d4rftdGJ44QnH9wGaf3s4APqpe8yvLgCD49vgq4ictejl6dOSof1iaBuHAHEg1NbQxLv3pU/640?wx_fmt=png&from=appmsg#imgIndex=0)

这篇文章我们就结合谷歌官方文档、本地客户端与命令行工具的静态分析，以及配套的研究论文，把谷歌这套 Swarm 多智能体集群拆开来看：它最近上线了哪些能力，内部架构分成了哪几个部分，以及在基准测试与实际项目中的表现究竟如何。

一、两周三连发，谷歌悄悄把多智能体集群做成了原生功能

用过早期多智能体工具的开发者常遇到两个棘手问题：一是子智能体把大量搜索日志和报错信息返回主会话，几轮下来就把主会话的上下文占满；二是一个智能体刚改完代码文件，另一个智能体紧接着又覆盖了它的改动。

围绕这两个问题，谷歌在 11 月中旬连续推出了三项核心更新。

11 月 10 日，`@antigravity` 官方账号率先宣布在桌面端和 CLI 上线内置命令 `/swarm`。用户只需要输入一句任务描述，系统就能自动组建集群并为各成员分配职责，在同一个实时消息看板上并行完成规划、编码与测试核验，还支持为不同角色指定不同的模型。

![Image](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cSicnTKNd25TkcyB0xjc0LcpkV9m7qOXOnucwGCQHHPzPR70U9A0IpOvbK5D3reIo1iatdW9N8D1Pj2ZMR2vbt1p7IvnCyhVOCXVo/640?wx_fmt=png&from=appmsg#imgIndex=1)

紧接着在 11 月 12 日，谷歌官方账号 `@Google` 又发布了轻量执行模型 Gemini 4 Hydrogen 与双模型协作模式 `Orchestrator`，让单个会话也能由推理能力较强的模型制定计划、响应较快的模型修改代码。官方博客同步披露，`/swarm` 上线两天后，开发者已在 Antigravity 上启动了数万个智能体集群。

![Image](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cSicQCIuMcB5Lq3LnzZXowBXErBsJ4UiaPnURomCur5eQVObqiapejiazfp27hrLwRjFMa4HVr6icB2sibqdnPXfPhs3ToP31EW4BthOg/640?wx_fmt=png&from=appmsg#imgIndex=2)

到了 11 月 18 日，Google DeepMind 正式发布面向多步骤复杂软件工程任务的 Gemini 4 Neon，并将其设为 `Orchestrator` 的默认规划模型。次日，`@googlecloud` 官方账号又发出长文，系统介绍了支撑这套设计的 5 种多智能体编排模式及相关学术研究。

短短十来天，这几次更新把轻量执行模型、规划模型和集群调度器三个关键部分全部补齐了。

二、拆出 Swarm 集群五层架构

结合 Antigravity 官方技术文档，以及我们对本地桌面端（`2.35.2` 版）与命令行工具（`agy 1.5.6` 版，由 Electron 界面层、负责看板功能的 Node.js 辅助服务与 Go 原生运行时构成）所做的静态分析， ==这套集群架构可以分为== ==指挥层、通信层、执行层、验收层和保障层== ==五个部分。==

1\. 指挥层：由协调器派活并自动交接双模型

当你在对话框输入 `/swarm` 和任务要求后，当前会话就会承担集群协调器（`Coordinator`）的工作。

==协调器只调用四个工具：用== `==swarm==` ==管理成员列表与模型配置，用== `==post_message==` ==向看板发消息，用== `==read_board==` ==读取进度，以及用== `==swarm_wait==` ==挂起等待结果。==

协调器自己不直接修改业务代码。它的全部职责是把大任务拆成互不重叠的独立模块、指派专职成员、检查成员提交的结果并向用户汇报。正因为它的上下文不会被繁琐的编译报错和大文件内容占满，后台几个成员并行工作时，你依然能随时在主窗口向协调器询问进度或调整需求范围。

而在单个智能体的会话中，Antigravity 还支持 `Orchestrator` 双模型协作机制。它并不是在收到提问时只做一次前置路由、把整项任务交给单一模型处理，而是在同一轮任务里让两个模型按阶段自动交接：

![Image](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cS9LVOaicBDmsVSicy3lrq2eAQ1lK2ibEfwKoX9j0m9FtSQNz3eIoFRicJn41CW6ADgXiaYMe9D9iaN2hYXy2PbLHdFyYJS2A6ApSlAHY/640?wx_fmt=png&from=appmsg#imgIndex=3)

每次收到指令后，先由推理能力较强的规划模型（默认为 Gemini 4 Neon，也可选 Carbon 或 Claude Opus 5.5）以只读方式查看代码，理清结构并写出一份实施方案，同时注明哪些情况下需要重新制定计划；方案确定后，再由响应更快的轻量执行模型（默认为 Gemini 4 Hydrogen）查找文件、修改代码，并运行构建和测试。

一旦执行途中遇到阻碍，比如同一项测试连续两次没过、接口实际返回与预期不符，或者遇到原计划未解决的设计选择，控制权就会自动交回给 Gemini 4 Neon，由它检查当前执行情况、调整方案后再交给执行模型继续处理。

==2\. 通信层：== ==靠共享看板沟通且等待期间零开销==

==为了让并行成员共享进度，又避免重复占用上下文，Swarm 不让智能体之间私下点对点通信，而是统一通过一块实时消息看板交换信息。==

从本地运行时目录可以看到，看板消息保存在 `board.jsonl` 文件中，新消息只追加到文件末尾。每条消息都有递增的序号（`seq`），并记录发送者、正文、时间戳和所属频道。

![Image](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cSicCr1Uia9dn02oIJAq7evia2orR2yNFU7pEpMCxzNcqSOnpQ6gbbnBnLQT2qSASsSbiath4rdicIK79V8qYzjSNib6eI8pqPtP91T6c/640?wx_fmt=png&from=appmsg#imgIndex=4)

==看板累积上百条消息后，每次恢复成员运行都重读整个文件会重复占用上下文空间。负责缓存看板消息的== `==board_cache.mjs==` ==为此做了只读末尾新增内容的优化：每次读取时先核对文件的== `==inode==` ==和首尾校验字节，确认文件未被截断或重写后，只把该成员上次读到的序号（==`==since: lastSeq==`==）之后新增的消息加入上下文。== 除了全员可见的 `main` 主频道，成员还可以创建 `#parser`、`#ui` 等自定义子频道讨论局部细节，并用 `@#channel` 唤醒对应小组；系统会拦截 `@#main`，以免意外唤醒所有成员。

另一个关键设计是等待期间不消耗 Token。暂时没有待办任务的成员（比如等待编码完成的测试验证员）调用 `swarm_wait` 后会进入 `waiting` 状态，等待期间消耗 0 个 Token。只有当新消息通过 `@` 提及该成员或使用 `@all` 时，运行时才会恢复其执行。

![Image](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cS9klcnSeLusYXb7X6dAyLa3ib3GOgmN5fwUnk8UBaFDhDC2HUtdbnpSr01nenGZEOHNNd3c1ZuwnybkbQIbWdCdpcrUolPBUAbY/640?wx_fmt=png&from=appmsg#imgIndex=5)

配套的前端面板还提供了实时的 `Graph` 关系视图，用带权重的有向箭头标出谁提及了谁以及往来次数，开发者可以随时拖动顶部进度条回看整个团队的消息协作过程。

==3\. 执行层：== ==为各成员建独立工作树防止互相覆盖==

在执行层，系统内部规范明确禁止起 `agent-1`、`worker-1` 这类看不出职责的笼统名字，要求按负责的具体模块给成员命名，比如 `@parser`、`@api-tests`、`@docs`；把同类任务拆成多份时，可以用 `@fix-1` 到 `@fix-4` 这样的编号。

==每个成员都从独立的新对话上下文启动。协调器发在看板上的公开任务说明（Brief）要写清三件事：== ==负责哪些文件或目录、哪些目录不得修改、满足什么条件才算完成== ==。因为任务说明全员公开可见，每个成员动手前都清楚其他成员负责哪些文件。==

为了减少多个成员同时修改文件时的读写冲突，Go 原生运行时在底层提供了三种工作区模式（`workspace` 参数）：

`inherit`（默认共享模式）：与主会话共用同一个本地目录，无需另建工作副本，适合只读代码检查、性能审计和验收等任务。

`share`（独立工作树模式）：共享主仓库的 Git 对象，为每个编写成员建立独立的工作副本（原理类似 `git worktree`）。多个成员可以同时修改代码、各自构建测试而互不干扰，并在各自的独立分支上提交改动。

`branch`（完整克隆模式）：从父工作区克隆出独立的仓库副本，供需要彻底隔离依赖或高风险改动的任务使用。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cSibt5wc0UZHNOTNcCAuYjkrx6QNVvwVp52uuPxoBoKmeWeYRJ2O05lEoGdLiaO1MleYL4Roic20G5A6peLibwicSgKibe6aGXYbcE8ib8/640?wx_fmt=png&from=appmsg#imgIndex=6)

需要注意的是，当协调器移除（`kill`）某个成员时，系统会一并清理它的独立工作副本，所以标准流程要求成员先合并已通过验证的改动，随后再做清理。

4\. 验收层：派只读验证员做跨模型交叉检查

让编写代码的智能体在原会话中自查，往往会沿用写代码时的错误假设，从而漏掉逻辑问题。

Swarm 在架构上把编码和验收彻底拆开：每安排 2 到 4 个成员执行任务，协调器通常会配 1 个专职的只读验证员 `@verifier`。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/zW6S9vt0cSicaBQycAjFOXEz4aPuwEOThmofickzUqUGt9XCKB8ed7icMwjD2SQn09WTibTHHLJVd3hDZUtX28LkMgWIdPicetUyZjsibxo2Cw8wM/640?wx_fmt=jpeg&from=appmsg#imgIndex=7)

`@verifier` 在全新的独立上下文里启动，没有修改业务代码的权限。它的任务只有三件：逐行审阅执行成员提交的 `diff`、核对报告里引用的文件路径和行号是否准确、重新运行单元测试或竞态检测（如 `go test -race ./...`）。

此外，Antigravity 支持通过 `model` 参数为 `@verifier`指定与执行者不同的模型。例如让执行成员用 Gemini 4 Hydrogen 编写代码，验证员用 Gemini 4 Carbon 或 Claude Opus 5.5 检查。用不同模型交叉验收，能避开同一款模型固有的盲区；一旦测出问题，验证员直接在看板上通知对应成员修改，所有检查通过后再向协调器报告验收结果。

==5\. 保障层：== ==配两个后台角色防止集群停滞卡死==

==多个异步智能体靠== `==@==` ==提及驱动时，交接可能中断：比如== `==@parser==` ==提交改动后忘了在看板上提及== `==@verifier==`==，导致验证始终未启动，协调器也在等验证结论，整个集群陷入无人推进的停滞状态。==

==为了解决这个工程隐患，协调器创建集群时会默认启动两个不参与编码的后台角色：==`==@monitor==` ==和== `==@narrator==`==。==

`@monitor` 负责定期检测集群是否停滞。它每 3 分钟（`*/3 * * * *`）检查一次成员状态：只要还有成员处于 `working` 状态，本轮检查就结束；只有当任务尚未标记为 `[done]`，且包括协调器在内的所有现有成员都处于 `waiting` 或 `stopped` 状态时，它才会介入排查。

==内置规则将停滞细分为五种常见情形：提交结果时未提及接收者、协调器结束本轮执行前未处理新消息、被提及的成员迟迟未回复、成员之间相互等待，或者协调器尚未分派下一步工作。==`@monitor` 会找出能继续推进任务的成员，发消息将其唤醒。为避免反复提醒同一问题而消耗配额，同一停滞在约 10 分钟（3 个检查周期）内只提醒一次；连续告警 3 次仍无响应，或者看板约 15 分钟（5 个周期）没有新消息，它就会自动停止巡检进入休眠。

`@narrator` 则在后台记录全局进度。它只读取 `board.jsonl` 中的新消息，不向看板发消息。它会把当前阶段、各条并行工作流（`workstreams`）的状态、已完成的阶段目标以及需要开发者决定的问题，整理写入大小不超过 64 KB 的 `view.json` 状态文件，前端概览面板据此实时更新。

三、官方跑分与真实项目下的 Swarm 表现

了解这五部分设计后，接下来看实际效果：官方评测表、相关学术研究以及开发者的公开项目测试，分别给出了具体量化结果。

1\. 同一模型使用原生运行框架，软件工程测试得分升至三倍以上

Google DeepMind 发布的基准测试对比表，列出了 Gemini 4 Neon 在两种不同运行框架（`Harness`）下的得分差异。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cS9rkly0esjJaQzdKSLkiabkHPD5xx5IeQWR97bKdWP67RhoOicoicpsRS3o4WZYGPTxlAoS3ZN8DFPQVEJ0mUdYP4vnqeiau4lfjpw/640?wx_fmt=png&from=appmsg#imgIndex=8)

在考察跨仓库多文件重构与实际缺陷修复的 `SWE-sweep` 测试中：

在极简的单智能体环境（`Mini-SWE harness`）中，Gemini 4 Neon 的得分为 12.8%（同一测试环境中 Claude Opus 5.5 为 3.6%，GPT-6.2 Sol 为 11.6%）。

模型权重保持不变，改用 Google Antigravity 原生运行框架（表中 `Provider harness`）后，Gemini 4 Neon 的得分升至 39.0%，达到极简环境下的 3 倍以上（同表各自原生 `Provider harness` 下，Claude Opus 5.5 为 10.1%，GPT-6.2 Sol 为 8.3%）。

在第三方评测榜单 Artificial Analysis Coding Agent Index 上，Gemini 4 Neon 也以 58.6 分排在首位；在默认的 `high` 推理设置下，单项任务的综合成本比 Gemini 4 Carbon 低 32%。

双模型协作方面，谷歌在官方博客与 `@Google` 账号公布了 `Orchestrator` 的测试结果：在 `Terminal-Bench 4.0` 与 `4.1` 终端工程评测中，`Orchestrator` 的任务成功率接近单独使用 Gemini 4 Carbon 时的水平，同时平均配额消耗降低 24%，平均完成速度提升 19%。默认执行模型 Gemini 4 Hydrogen 本身在 `Terminal-Bench 4.1` 上也取得了 57% 的通过率，是前代轻量模型 Gemini 3.8 Flash（18.2%）的三倍以上。

2\. 研究论文揭示多智能体为什么要拆分范围并独立验收

Swarm 避免多个成员同时修改同一文件，并把编写和检查放在不同会话中，这些设计在多智能体研究中都有对应的实验支撑。Google Cloud 高级开发者关系工程师 YK Sugi 在 X 发布的文章中梳理了以下几项关键结果：

为什么避免多个智能体同时修改同一片代码？2026 年斯坦福大学与 SAP Labs 联合发表的 `CooperBench` 研究（`arXiv:2601.13295`），从 12 个主流开源库中提取了 652 个真实编码任务。测试结果显示，当两个智能体修改存在重叠的代码区域时，与由一个智能体完成两项任务相比，整体成功率反而低了约 30%。因此在看板上写明各成员可修改的范围，并为其分配各自的 Git 工作树十分必要。

哪些任务适合交给多个智能体并行处理？Google 联合 MIT 发表的多智能体扩展规律研究（`arXiv:2512.08296`）发现，在子模块彼此独立的财务推理基准上，多智能体团队的得分最多比单智能体高 80.8%；但在各步骤必须依次完成的规划基准上，拆给多个智能体后，得分反而下降了 39% 至 70%。

为什么需要独立检查和自动化测试？Google DeepMind 的自我纠错研究（`arXiv:2310.01798`）与自评偏差研究（`arXiv:2404.13076`）表明，模型较难在同一上下文中发现并纠正先前的推理错误，自评时也倾向于给自己生成的内容更高评价。而在能够用自动化测试验证结果的情况下，并行生成多个候选方案再从中筛选（`Large Language Monkeys`，`arXiv:2407.21787`），能让实际 GitHub 问题的解决率从单次尝试时的 15.9% 升至 250 次尝试时的 56%；同时，经典软件评审实验（`IEEE 10.1109/32.391380`）与多模型评审研究（`arXiv:2404.18796`）也显示，让不同评审者分别检查特定类型的问题（如安全漏洞、边界条件、交互体验），比让所有人使用同一份通用检查表能多发现约 35% 的缺陷。

![Image](https://mmbiz.qpic.cn/mmbiz_jpg/zW6S9vt0cS8aweGyftiah7w6mEPpXGs2qyCg6CzLCKHafWkwHqlsx2rR7E8wicgsciaXic82USZeYSeb98Mic6RKF2kXYBD0kuh7dTbPKpOJ7lEc/640?wx_fmt=jpeg&from=appmsg#imgIndex=9)

3\. 开发者在实际项目中的公开测试结果

除了基准评测，也有开发者公开了在实际项目中使用 Swarm 的测试记录。

知名开发者、T3 Chat 创始人 Theo Browne（`@theo`）在公开评测中，用 Gemini 4 Neon 搭配 Antigravity 的 `/swarm` 优化他用 Rust 移植 TypeScript 编译器的项目 `ts-rust`。根据公开测试记录，这套集群在不到 10 小时内完成了此前另一款模型执行超过 7 天仍未达到的缩小构建产物与加快构建目标：相比 `v0.8.0` 基准提交，编译生成的二进制文件由 47.44 MB 减至 7.97 MB（约为原来的 16.8%），打包后的 npm 包由 19.19 MB 减至 5.03 MB，缓存预热后的增量构建耗时降至 46.2 毫秒（约为基准版本的 1/21），完整测试套件的运行耗时缩短了 48.6%。同时他也在评测中指出了局限：在没有借助工具核对的架构问答中，模型给出的 72 条判断仍有 10 条出错；而在包含实际验证步骤的代码审查中，模型报告的 21 个主要问题均经核实且无误报，再次说明了独立验证环节的作用。

另一位技术作者 Flavio Copes 则在个人博客中记录了一个由 5 个成员组成的集群如何检查网站（其中 3 个只读成员分别检查内部链接、图片资源和构建脚本，另外 2 个成员为 `@verifier` 和 `@monitor`）。

![Image](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cS9Tw0ZmMLdAYYpsVbiaBpUADRLhnFgadQoPhBECQicnlzUlmJnmicibnjEVoLxDUXibDKXibIHueZ1Licqol92Q8V7vSCxSJPwwb6qIjI/640?wx_fmt=png&from=appmsg#imgIndex=10)

整轮检查历时 9 分 42 秒，看板共记录 14 条消息。在验收阶段，`@verifier` 在独立会话中核对了文件路径和统计口径，发现 `@links-auditor` 的初版报告有 2 处统计错误并要求重新计算，最终汇总出 10 项优化建议；这一轮 5 个成员完成任务消耗的配额，大约是普通单智能体对话的 4 到 5 倍。

写在最后

结合这套架构设计与实测中的配额消耗来看，它的适用边界很清楚：Swarm 集群并不是用来替代日常单智能体对话的默认选项。在前面的网站检查案例中，5 个成员跑完一轮消耗的配额约为普通单智能体对话的 4 到 5 倍；如果只改几行代码，或者任务各步骤必须按顺序依次完成，启动集群不仅消耗更多 Token，协调多名成员还可能降低任务成功率。

它真正适合的场景有两个前提：一是任务能按目录、业务模块或检查对象分成几项互不冲突的子任务；二是有自动化测试和独立 `@verifier` 检查结果。开发常规功能或修复局部缺陷时，使用单会话的 `Orchestrator` 让规划模型与轻量执行模型配合就已经很高效；需要跨模块改造、大范围补充测试或并行排查多个问题时，再用 `/swarm` 启动集群，额外投入的配额才能换来更短的完成时间。

![图片](https://mmbiz.qpic.cn/mmbiz_png/vI9nYe94fsGxu3P5YibTO899okS0X9WaLmQCtia4U8Eu1xWCz9t8Qtq9PH6T1bTcxibiaCIkGzAxpeRkRFYqibVmwSw/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp#imgIndex=12) **一起“**点** **赞”** **三连** ↓**

复制 LaTeX 公式