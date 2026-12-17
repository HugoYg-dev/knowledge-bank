---
type: "source"
tags: ["AI-Agent/coding", "AI-Agent/multi-agent", "AI-Agent/context-engineering"]
summary: "Datawhale 王大鹏实战复盘 DeepSeek Super-agent 原型（dsh-superagent-prototype）在飞书群与 GitHub 答疑协作中的落地实践，深度解构讨论串工单化、两级准入、双层会话订阅直通与状态外置四大机制。"
sources: ["raw/articles/终于！我们把DeepSeek超级Agent用明白了.md"]
updated: "2026-12-17"
---

# 终于！我们把DeepSeek超级Agent用明白了

- **作者**：王大鹏（Datawhale）
- **发布时间**：2026-12-05
- **原文链接**：https://mp.weixin.qq.com/s/3TE710i9gZbsHpIz6psASQ
- **唯一上游物理文献**：`raw/articles/终于！我们把DeepSeek超级Agent用明白了.md`

---

## 核心要点

1. **核心痛点与问题定界**：单任务执行上限取决于模型能力，多任务并发上限取决于人的注意力跟进。传统 Agent 绑定单次 Session，人最多同时跟进 3~5 个活跃会话；在长跨度业务（如报错修复、监控告警、多业务流转）中，协作断点频繁发生。Super-agent 的目标是由系统底层自动调度多个会话并同步上下文，实现“答案上限靠模型，工作上限靠系统接管跟进”。
2. **原型落地配置与飞书不 @ 实践**：基于 [[entities/实体_DeepSeek_Harness|DeepSeek Harness]] 的公开原型 `dsh-superagent-prototype`，在飞书群与 GitHub 知识库（《第一性原理学习系统》）实现四步闭环部署：
   - 渠道打通：飞书开启“接收群聊所有消息”，`lark-cli` 锁定为 `strict-mode bot`；配置专用 GitHub 账号与仓库（作为任务共享基准工作区，派单时使用 `git worktree` 快速切独立目录）；
   - 启动实例与装入技能：知识库入库，教学规范写入 `SKILL.md`（按需动态读取）；
   - 设定自然语言主动规则与白名单：实测第一幕日常寒暄保持静默；第二幕明确提问在无人 @ 时主动立项并在 65 秒内查阅课件引用作答；第三幕一刻钟后真人跟帖直接唤醒原工单续讲，零新增评估记录。
3. **四大核心系统工程机制**：
   - **机制 1：碎片消息收敛为独立工单（`Source → Trigger → Thread → Eval → Ticket → Channel`）**：读写严格分离；按源头平台固有标识划分讨论串（Thread），严禁靠语义向量猜测强行合并；同一讨论串单并发评估；工单创建后自动订阅源讨论串，后续动态直通工单。
   - **机制 2：两级准入过滤与不可变授权（Gate + Assessment）**：
     - 第一道 `Gate`（代码准入）：仅核验发送者身份、群接收范围与是否点名等元数据，不读消息文本，低成本拦截噪音并防提示词注入；
     - 第二道 `Assessment`（模型语义研判）：候选卡片快筛排除无关闲聊，其余必须同时核验“行动诉求已明确、目标状态已确立、不涉及未决设计取舍”三项独立事实；立项后绑定不可变授权记录（`Mandate`），锁定执行边界与策略版本。
   - **机制 3：全局路由与隔离执行的双层会话（Router + Worker）**：
     - 全局唯一常驻 `Router`：专司评估、分派、跨任务全局记忆与百词精炼回复，下发说明 $\le 30$ 词，高并发时自动合并批处理（1条/分升至40条/分时，单次模型耗时仅从2.5s增至3.9s，分摊耗时由6.4s降至1.6s）；
     - 按工单隔离的 `Worker`：在独立的 `git worktree` 目录中利用全套工具执行，中间过程不对外回群；所有 Worker 初始同构，由工单授权与命中规则决定行为差异；
     - 订阅直通（Fast Path）：后续消息绕过 Router 直达 Worker，省去 30% 路由判断并节省 37% 读缓存 Token；超出范围时触发越界交回（Handback）。
   - **机制 4：状态外置持久化与分级完结边界**：
     - 进度与待办先在数据库事务内落盘，后异步驱动会话或发信，计算资源随毁随建，防重启丢单与重复发信；
     - 分级完结规则：答疑类工单交付即完成，代码类工单须等 PR 合入或关闭方才结案；完结后讨论串转入休眠（dormant），真人跟帖可无缝重新唤醒派工。
4. **定量消融实验证据**：
   - 相比于“单会话 + `Subagent` 工具 + 提示词”方案（经常因模型自作主张不委派而导致任务完成时间 p95 高达 29.5 分钟），系统级双层拆分将 p50 与 p95 稳定在 12.4 与 15.7 分钟；
   - 订阅直通机制关闭后，路由层读取缓存 Token 从 2,323 万暴增至 3,177 万（增加约 37%）。
5. **企业生产级两项扩展**：外部读写入口（Source/Channel）插件化替换适配自建 IM 与内部代码平台；单实例内按群水平切分 Router，隔离不同群组上下文，以单套实例运维成本保障安全域边界。

---

## 关键流程图示

### 1. 消息收敛与订阅直通链路
![读入口采集事件存为触发事件并归入讨论串，经评估创建工单并订阅讨论串，后续跟帖直通工单](https://mmbiz.qpic.cn/mmbiz_png/zW6S9vt0cSibnGgKicBSajibVPyKRwCicoCgKe5alzib2kombwEQNlmusFgXuPQJlkkJNqQr9xEYlyuPbibOk69icIzWwA9tvWMvDvYDIhtz4xRiccw/640?wx_fmt=png&from=appmsg#imgIndex=2)
*图注：六步闭环（Source → Trigger → Thread → Eval → Ticket → Channel）确保碎片化群消息收敛为具备独立生命周期的受控工单。*

### 2. 两级准入过滤架构（Gate + Assessment）
![两级准入过滤架构](https://mmbiz.qpic.cn/sz_mmbiz_png/zW6S9vt0cSibEARpUHlNtE9wIJl4PNVcCBVEB0QztSmNnfPMqkIELtLIIt6uicCw8tkhLzUhDqG2OXqHALabMHncnCz2dU85lEkS8eDlQoyss/640?wx_fmt=png&from=appmsg#imgIndex=3)
*图注：先经确定性代码准入（Gate）分流，再经模型语义研判（卡片快筛 + 三项事实逐一核验），兼顾算力低开销与防提示词注入安全。*

---

## 关联概念与实体

- 概念：[[concepts/概念_Super_Agent_超级智能体|概念_Super_Agent_超级智能体]]
- 概念：[[concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering_宿主编排工程]]
- 实体：[[entities/实体_DeepSeek_Harness|实体_DeepSeek_Harness]]

---

> 📎 **物理文献**：[[raw/articles/终于！我们把DeepSeek超级Agent用明白了.md]]
