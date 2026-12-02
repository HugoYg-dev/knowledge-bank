---
type: "source"
tags:
  - "AI-Agent/coding"
  - "AI-Agent/context-engineering"
  - "AI-Agent/multi-agent"
  - "AI-Agent/tool-calling"
summary: "Daily Dose of DS 深度解析智能体循环工程（Loop Engineering）：从底层通用 while 工具调用循环出发，系统拆解工程重心向 Prompt/Context/Harness/Loop 四层外扩的演进，详细剖析终局自评偏误与四重硬制动器、Context Rot 与 Doom Loop 螺旋、循环内工具设计三原则（少而精/写幂等/自诊断报错）及 Maker-Checker 评估分离架构。"
sources:
  - "raw/articles/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md"
updated: "2026-12-02"
---

# Loop engineering, clearly explained! (Source 摘要)

## 来源信息
- **标题**：Loop engineering, clearly explained!
- **来源**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **发布日期**：2026-06-24（2026-11-19 邮件曾误以《The four types of agent loops》标题重推同源正文，已合并归档至本页）
- **内容层级**：`web_canonical`
- **原文链接**：[https://www.dailydoseofds.com/p/loop-engineering-clearly-explained/](https://www.dailydoseofds.com/p/loop-engineering-clearly-explained/)
- **原始文章**：`raw/articles/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md`

---

## 核心要点

### 1. 智能体的极简底层循环与工程重心外移
无论底层采用 LangGraph、[[entities/实体_OpenAI|OpenAI]] Agents SDK 还是 [[entities/实体_Claude_Code|Claude Code]]，所有智能体在框架之下运行的都是同一套极简 `while` 循环：

```python
while True:
    response = model(context)
    if response.has_tool_calls():
        context += run_tools(response.tool_calls)
    else:
        break
```

- **执行流**：将上下文发送给模型 $\to$ 模型返回工具调用（Tool Calls） $\to$ 执行工具并将结果追加至上下文 $\to$ 再次发回模型，直到模型不再请求任何工具时退出循环。
- **核心洞察**：基础大模型（Model）与这套 `while` 语句本身已趋于同质化与商品化（Commodity），没人会在 `while` 循环语句本身上建立竞争壁垒；真正的工程壁垒已经外移至**包裹循环的四层控制架构**——决定循环何时停止、上下文中保留什么、模型能触达哪些工具，以及如何校验工作结果。

![](https://substackcdn.com/image/fetch/$s_!IXQ_!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe73db735-ddb7-4ca2-a88c-8594ca858a52_1341x644.jpeg)
> 图 1：智能体底层通用的模型-工具调用循环结构与外围工程关注点

### 2. 由内而外的四层工程包裹体系
现代 AI 系统的工程重心从模型内部向外扩展为层层包裹的四层同心结构：
1. **提示词工程（Prompt Engineering）**：单次发送给模型的指令词句。
2. **[[concepts/概念_上下文工程|上下文工程（Context Engineering）]]**：模型在单个 Turn 中能看到的全部信息集合（不仅包含指令，还涵盖历史消息、工具返回与检索结果）。
3. **[[concepts/概念_Harness_Engineering_宿主编排工程|宿主编排工程（Harness Engineering）]]**：环绕模型运行的外围系统代码，负责执行工具、追踪状态（State）以及从错误中恢复。
4. **[[concepts/概念_Loop_Engineering循环工程|循环工程（Loop Engineering）]]**：最外层的控制循环，决定智能体当前处理什么任务，以及何时才算真正完成（Done）。

![](https://substackcdn.com/image/fetch/$s_!__Zs!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F86e114e0-5516-4951-b39f-c6c6131ab27b_2752x1536.jpeg)
> 图 2：Prompt、Context、Harness 与 Loop Engineering 由内而外的四层嵌套架构

---

### 3. 循环失效模式一：结束单轮对话不等于完成任务（Ending a Turn $\neq$ Finishing the Job）
- **自评退出的缺陷**：基础循环仅在“模型回复不含 Tool Call”时停止，这意味着**模型在自己评判自己是否完成了工作**。在编码场景中，Agent 常常在修改代码后直接输出一段自信的总结并不再调用工具，导致循环提前退出——尽管它根本没跑测试，或者测试实际上已经失败。
- **四重外部硬制动器（External Brakes）**：由于不能信任模型自身的停止信号，必须在循环外施加不受模型控制的硬性停止条件：
  1. **最大迭代次数上限（Max Iterations）**：设置硬性轮次封顶，防止卡死的 Agent 无限运行。
  2. **预算与时间上限（Budget & Time Limits）**：对 Token 消耗量、资金花费以及墙钟时间（Wall-clock seconds）设置天花板。
  3. **无进展检测（No-progress Detection）**：识别并拦截智能体使用相同参数反复调用同一工具的原地打转行为。
  4. **客观完成度校验（Real Completion Check）**：用自动化客观条件取代模型自评（例如“测试套件通过”才是 Done，而非模型声称 Done）。[[entities/实体_Claude_Code|Claude Code]] 的 `/goal` 命令即采用该机制：持续运行循环直至可验证条件成立，并调用另一个独立模型加以确认。

![](https://substackcdn.com/image/fetch/$s_!aAgw!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5dfbc748-ab50-4347-a37b-6397e810f731_1376x768.jpeg)
> 图 3：在基础循环外施加最大迭代上限、预算限制、无进展检测与客观完成校验四重制动器

![](https://substackcdn.com/image/fetch/$s_!SaiS!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe116ef60-a7e0-4e18-9870-33053eeb8ee7_2335x2208.png)
> 图 4：基于客观完成度校验（Completion Check）与独立验证模型替代模型自评的闭环流程

---

### 4. 循环失效模式二：上下文腐化（Context Rot）与末日死循环（Doom Loop）
- **恶性退化螺旋**：循环运行时间越长，上下文中堆积的陈旧工具输出、废弃死胡同与过时推理碎片就越多，导致模型推理质量随上下文膨胀而显著劣化，即 **[[concepts/概念_Context_Rot_上下文衰退|上下文腐化（Context Rot）]]**。在循环机制下，腐化的上下文会诱发更差的工具决策，进而产生更多噪声填回上下文，进一步加剧腐化——社区将这种越跑越蠢的恶性螺旋称为 **末日死循环（Doom Loop）**。[[entities/实体_LangChain|LangChain]] 已专门在其 Harness 中内置了检测 Doom Loop 的中间件。
- **治理策略——将上下文视为预算而非垃圾桶（Budget, Not a Bucket）**：
  1. **紧缩摘要（Compaction）**：当会话过长时对历史对话进行摘要提炼，并基于摘要继续后续迭代。
  2. **外部卸载（Offloading）**：将体积庞大的工具输出落盘写入外部文件，上下文中仅保留当前需要的切片或引用。
  3. **子智能体隔离（Sub-agents）**：将繁杂脏乱的子任务委派给独立的子智能体执行，主循环仅接收其返回的干净最终结论。

![](https://substackcdn.com/image/fetch/$s_!EraS!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F03decd6c-f31e-484d-bd90-bdedb100e8d7_1376x768.jpeg)
> 图 5：Context Rot 在多轮循环中恶化为 Doom Loop 的负反馈螺旋与三项上下文预算治理手段

---

### 5. 循环失效模式三：循环内部的工具设计三原则
在多轮循环中调用工具与单次函数调用存在本质差异，直接决定了工具层的设计准则：
1. **工具精简且无重叠（Few & Focused）**：增加工具会让选择变得更难而非更容易。向 Agent 暴露上百个职责重叠的工具会导致其迷失；[[entities/实体_Anthropic|Anthropic]] 的经验法则是**“如果人类工程师都无法确切判断该用哪个工具，Agent 也同样做不到”**。Vercel 的实证表明，削减 Agent 的可用工具数量反而显著提升了任务成功率。
2. **写操作必须具备幂等性（Idempotent Writes）**：循环在遇到步骤失败时会自动触发重试。如果重试一次 `create_customer` 就会创建第二个重复客户，将直接引发重复记录与双重扣费灾难，因此所有写操作必须支持安全重复执行。
3. **报错信息必须包含下一步行动指引（Actionable Error Messages）**：在循环中，工具报错信息会直接成为下一轮 Turn 的上下文输入。模糊的错误提示只会白白浪费一轮迭代，而精准指出“出了什么错以及接下来该调用什么修复”的诊断式报错能直接引导模型完成自愈。

![](https://substackcdn.com/image/fetch/$s_!3yn8!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4c2152e3-6ffc-4a9f-9cf6-f5ec8af0c7da_2752x1317.jpeg)
> 图 6：循环内工具设计的三大核心约束：精简聚焦、写操作幂等与可执行纠错报错

---

### 6. 循环失效模式四：在循环中置入能说“不”的独立校验器（Maker-Checker Separation）
- **生成与评判必须物理分离**：评判工作质量的主体绝不能是产出该工作的同一个模型。让生成模型给自己的输出打分，绝大多数情况下都会“自我放行”，没有外部检查的循环只是智能体在自我附和。
- **Maker 与 Checker 解耦**：一个 Agent 负责写代码（Maker），另一个完全独立的信号负责打分（Checker）——Checker 既可以是确定性的硬信号（如失败的单元测试、静态类型报错），也可以是携带不同指令运行的第二个独立模型（Critic）。唯有引入可靠的“说不者”，人类才能真正对循环放手。

![](https://substackcdn.com/image/fetch/$s_!trPx!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F800ce59d-2bf5-453a-a3f4-73c2dfc34153_1376x768.jpeg)
> 图 7：Maker-Checker 物理分离架构——引入确定性测试或独立 Critic 模型充当守门人

---

### 7. 工程师角色的范式转移与五步渐进落地路径
- **三大核心交付物**：Prompting 是手把手逐招引导智能体；而 Loop Engineering 是构建引导智能体的外围系统后退居幕后。人类工程师的核心工作浓缩为三件产物：
  1. **目标（The Goal）**：改写为智能体可对照自检的客观成功标准（Success Criterion）。
  2. **带刹车的循环（The Loop with Brakes）**：确保系统因正确的原因停机。
  3. **验证器（The Verifier）**：让“完成”是被客观证实的（Proven），而非模型口头宣称的（Claimed）。
- **Karpathy 的 AutoResearch 印证**：[[entities/实体_Andrej_Karpathy|Andrej Karpathy]] 提出“不要告诉它具体怎么做，给它成功标准然后看它自己跑（Don't tell it what to do, give it success criteria and watch it go）”。其开源的 [[entities/实体_AutoResearch|AutoResearch]] 项目正是这一理念的标杆——Agent 自主修改训练脚本、测量实验结果、保留有效改动并丢弃无效尝试，轮次之间无需人类改写代码。
- **五步渐进构建自主循环**：
  1. 从基础循环起步，立即加上最大迭代次数上限、超时限制与成本天花板；
  2. 在启动前将“Done”定义为自动化校验脚本，而非事后的主观感觉（Vibe）；
  3. 保护上下文预算：对长程运行执行紧缩（Compacting）、卸载大输出（Offloading）并用子智能体隔离子任务；
  4. 审计工具集：保持少量聚焦、确保写操作幂等可重入、改写报错信息使其具备行动指引；
  5. 在循环中置入独立 Critic，唯有彻底信任那个“能说不的组件”时才开启全无人值守运行。

![](https://substackcdn.com/image/fetch/$s_!f3sp!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F18e5ea0c-2a3b-4f0d-9705-7cf90edf3256_1200x1105.png)
> 图 8：Loop Engineering 五步演进闭环与三大核心系统产物

---

## 关键引文
- "Ending a turn is not finishing the job... Since you can’t trust the model’s own stop signal, you add conditions it doesn’t control."
- "The longer a loop runs, the more its context fills with junk... Model quality drops as that pile grows, which the field calls context rot."
- "Don’t tell it what to do, give it success criteria and watch it go." (Andrej Karpathy)

---

## 关联概念与实体

- **关联概念**：
  - [[concepts/概念_Loop_Engineering循环工程|概念_Loop_Engineering循环工程]]
  - [[concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering_宿主编排工程]]
  - [[concepts/概念_上下文工程|概念_上下文工程]]
  - [[concepts/概念_Context_Rot_上下文衰退|概念_Context_Rot_上下文衰退]]
- **关联实体**：
  - [[entities/实体_Claude_Code|实体_Claude_Code]]
  - [[entities/实体_AutoResearch|实体_AutoResearch]]
  - [[entities/实体_Andrej_Karpathy|实体_Andrej_Karpathy]]
  - [[entities/实体_Anthropic|实体_Anthropic]]
  - [[entities/实体_LangChain|实体_LangChain]]
  - [[entities/实体_OpenAI|实体_OpenAI]]

> 📎 **物理文献**：[[raw/articles/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md]]
