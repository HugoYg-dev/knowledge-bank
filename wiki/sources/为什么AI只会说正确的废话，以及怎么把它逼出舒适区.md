---
type: "source"
tags: ["AI-Agent/context-engineering", "AI-Agent/memory"]
summary: "鸭哥（grapeot）通过控制变量对比实验指出：当模型智能跨过门槛后，AI 输出平庸“共识（consensus）”还是深刻洞察取决于个人认知上下文密度；提出“大量积累 → 三层稳定性提炼（Observer/Reflector/Axiom）→ 渐进式按需加载 → 闭环反馈”的 Context Infrastructure 系统。"
sources: ["raw/articles/为什么AI只会说正确的废话，以及怎么把它逼出舒适区.md"]
updated: "2026-12-03"
---

# 为什么AI只会说正确的废话，以及怎么把它逼出舒适区

## 来源信息
- **标题**：为什么AI只会说正确的废话，以及怎么把它逼出舒适区
- **作者**：[[entities/实体_鸭哥|鸭哥（grapeot）]]
- **发布时间**：2026-03-16
- **原文链接**：[yage.ai](https://yage.ai/context-infrastructure.html)
- **开源参考实现**：[grapeot/context-infrastructure](https://github.com/grapeot/context-infrastructure)

---

## 核心要点

1. **控制变量实验：Context 密度决定“Checklist vs Insight”**：
   - 作者与朋友使用同档次模型（Claude Opus 4.6 vs GPT-5.4）、同一调研 skill、同一搜索工具（[[entities/实体_Tavily|Tavily]]）、同一 agentic 后端（OpenCode）及相同 prompt 对 Harness Engineering 做深度调研。
   - 未接入个人判断框架的 Agent 输出了安全平庸的行动清单（checklist）；接入作者一年积累认知体系的 Agent 则跨来源提炼出有立场的洞察（“完美主义是吞吐量的敌人”与“纠错比等待便宜”）。

2. **LLM 的 Consensus 天花板与“Wide Research”误区**：
   - Next-token prediction 天然倾向最高概率词（多数人认同的共识），RLHF 安全对齐进一步惩罚强烈立场、鼓励平衡全面，双重机制使 LLM 默认输出回归均值。
   - 市面上的 Deep Research 本质多是高频搜索与多文档综合（Wide Research），解决的是**信息不对称**而非**认知不对称**，无法突破平均水平。

3. **AI 瓶颈已从 CPU Bound 转向 Memory Bound**：
   - 模型智能随每次迭代不断变便宜且人人都可用（贬值维度），而个人认知上下文只属于自己且不随模型升级贬值（累积维度）。
   - 要突破 consensus prior，单靠几句话的 system prompt 压不过去，必须用高密度的个人认知 [[concepts/概念_上下文工程|上下文]] 覆盖训练先验。

4. **Context Infrastructure 四步闭环（稳定度筛选与三层蒸馏）**：
   - **大量积累**：采集录音转写、会议记录、微信对话导出、与 AI 的每次对话与纠正等客观行为数据作为本地上下文底座，由 AI 旁观跨项目交叉引用。
   - **分层提炼（核心标准：稳定性）**：受 OpenClaw 启发分为三层——**L1 Observer**（每日扫描文件变动记流水账）、**L2 Reflector**（每周合并重复、清理过期、识别跨项目模式）、**L3 Axiom**（从跨场景跨时间稳定模式中蒸馏决策原则，作者一年积累 44 条 axiom）。与 Mem0 停留在“事实层”不同，该系统蒸馏到“判断原则层”。
   - **按需加载（[[concepts/概念_渐进式披露|渐进式披露]]）**：类比 CPU 内存层级，L1 cache 为 `AGENTS.md`，L2 为 [[concepts/概念_Agent_Skills元工具架构|skill]] 库索引，L3 为具体 skill 文件，按任务类型动态加载对应 axiom 子集。
   - **闭环循环**：产出的每日简报（《鸭哥 AI 手记》）与领域调研报告在消费 context 的同时，又将新观察写回 observation 库持续更新认知框架。

---

## 关联概念与实体

- **关联概念**：[[concepts/概念_上下文工程|上下文工程]]、[[concepts/概念_渐进式披露|渐进式披露]]、[[concepts/概念_Agent_Skills元工具架构|Agent Skills 元工具架构]]
- **关联实体**：[[entities/实体_鸭哥|鸭哥]]、[[entities/实体_Tavily|Tavily]]

---

> 📎 **物理文献**：[[raw/articles/为什么AI只会说正确的废话，以及怎么把它逼出舒适区.md]]
