---
type: "source"
tags:
  - "RAG/retrieval"
  - "AI-Agent/memory"
  - "AI-Agent/multi-agent"
  - "AI-Agent/context-engineering"
summary: "深度解析 Anthropic 在 claude-quickstarts 开源的 knowledge-wiki：通过“写时编译”替代“读时推理”，以四阶段多 Agent 工作流将文档预编译为带来源与冲突标记的 Markdown Wiki，使 Haiku 5.5 查库达到 91.9 分（逼近 Sonnet 5.5 搜原文的 92.8 分）且单次成本暴降 15 倍（约 240 问回本）。"
sources:
  - "raw/articles/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md"
updated: "2026-12-02"
---

# 传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍

## 来源信息

- **标题**：传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍
- **作者**：翻斗花园二蛋
- **发布时间**：2026-11-30 12:16
- **原文链接**：[微信公众号](https://mp.weixin.qq.com/s/ZhaF-Swg0Q8lILIUaHi8Gg)
- **开源项目**：`anthropics/claude-quickstarts` — `managed-agents/knowledge-wiki`（[[entities/实体_knowledge-wiki|knowledge-wiki]]）

## 核心要点

1. **基准实证与 15 倍成本反转**：[[entities/实体_Anthropic|Anthropic]] 开源的 [[entities/实体_knowledge-wiki|knowledge-wiki]] 在 Squarespace 私有化并购真实 SEC EDGAR 公告（8 份真实公告共 2.8 MB + 2 份刻意制造口径冲突的合成文件，21 道尽调题 × 27 轮双裁判评测）上测得：**Claude Haiku 5.5 查 Wiki 得分 91.9 ± 0.7**（单次 **$0.0056**），仅比 **Sonnet 5.5 搜原文（92.8 ± 0.5，$0.086）** 低 0.9 分，单次答题成本降至 **1/15**，且显著高于 Haiku 5.5 自行搜原文（88.9 ± 0.6，$0.0066）。按建库均值约 **$19**（Notebook 实跑一轮 **$16.02**）计算，**问满约 240 次即可回本**。

![knowledge-wiki 基准测试成本与准确率对比](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbwl5GkzdYURzIfNUqURjXXJFq2KkyjzicfwficaKxGKPuU73JazRPZb4khoJsvT4vzuIaLBS3BJDtPPp1BOzXRGZ9HB1uzsFzu68/640?from=appmsg&watermark=1#imgIndex=0)

2. **“写时编译”替代“读时推理”**：传统向量 RAG 属于“读时推理”，每次提问均需重新拼装碎片并重复进行实体对齐、版本判断与冲突排查。`knowledge-wiki` 将其前置为“写时编译”（参见 [[concepts/概念_LLM_Wiki范式|LLM Wiki 范式]] 与 [[concepts/概念_RAG与LLM_Wiki对比|RAG 与 LLM Wiki 对比]]），用多 Agent 工作流将文档编译为 **Agent Knowledge 格式**的 Markdown 图谱，依赖四大机制固定事实：按实体建页（YAML 归并别名）、双链（wikilinks）串图、`[source | as-of]` 来源与时间邮戳、以及历史封存（`valid_to` 保留旧值）与冲突明牌（`CONFLICT` 保留双方出处，不强行合并）。在实测中精准接住了收购价修订（$44.00 → $46.50）、同名不同口径判不可比（10-K 调整后 EBITDA $235.4M vs 分析师笔记 ~$252M）以及库外问题老实拒答（退市后无 2025 财年公开年报，直接回复 `Not in the wiki`），每题仅约 $0.003、仅 4 次文件读取/搜索。

![传统 RAG 读时推理与 knowledge-wiki 写时编译对比](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbzjdvDtSwjicS7rIL4g5hHBUEefj0GlwFOwqzcFEj6UbPF7ZNoiaGFHGDrga3wOjZqTiav47pQOhHeXjxCWvTYlg4sbKTLFhdhvWw/640?from=appmsg&watermark=1#imgIndex=1)

3. **Claude Managed Agents 四阶段建库流水线**：基于 Claude Managed Agents（Beta）的 Memory Store 与 Dynamic Workflows，开发者仅发送一条 `user.message`，由 Lead Agent（`wiki-builder`，Sonnet 5.5，$0.21 / 1.3%）动态编排 25 个 batch（每批 ≤12 万字符，全量约 78.9 万 tokens）执行四阶段流水线（总耗时约 17 分钟、实测总价 $16.02，产出 212 个 Markdown 文件 / 1.23 MB，共 1,096 次版本写入）：
   - **Extract**（25 并行 `wiki-extractor`，Haiku 5.5，$3.50 / 21.8%）：按 `_schema.md` 抽取实体、关系、指标与开放问题；
   - **Resolve**（1 个 `wiki-resolver`，Haiku 5.5，$0.28 / 1.7%）：消解高优先级开放问题（默认上限 10 个，无解标 `CONFIRMED UNRESOLVABLE`）；
   - **Analyze**（25 并行 `wiki-analyzer`，Haiku 5.5，**$11.50 / 71.8%**，消耗 1.33 亿输入 Token）：对照原文交叉核验、补齐双链（wikilinks）并输出红旗清单 `escalations.md`；
   - **Organize**（1 个单线程 `wiki-organizer`，Haiku 5.5，$0.54 / 3.4%）：独占写入合并重复页、规范命名并更新 `_index.md` 与 `SKILL.md`。

![四阶段 25 个 Agent 建库流水线与成本拆解](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbysayZkyZBh956MIPacFxw3B79SSnzicfqniaTT9j8FSCgPA919j0jibyKwcCgWR2hUyWfZMTSMbHiamNAYXpAk4xgO9mAea1rsGcM/640?from=appmsg&watermark=1#imgIndex=2)

4. **五道工程防呆闸机**：① **残缺语料熔断**（Extractor 重试一次仍失败则终止全流，防止残缺库静默误答）；② **纯 Prompt 乐观锁并发协议**（写后立即回读，撞车合并重试 3 轮，Analyzer 禁删改名、由单线程 Organizer 留 `MOVED TO 新文件名` 跳转收口；主动接受最忙共享页约 **5%** 并发覆写丢行率，以换取跨文档冲突发现能力）；③ **问答严格只读挂载**（`read_only` 防现场猜测污染，新发现经离线 [[concepts/概念_Dreaming_智能体离线记忆整理|Dreaming]] 流程更新）；④ **按行付费三层省 Token 排版**（`_index.md` 前 60 行放 `Where to start`、长实体页前 60 行放 `Current picture`、红旗置顶，留出测试题中 Haiku 4 次读 6.1 万 Token / $0.005 对比 Sonnet 24 次搜原文 32.9 万 Token / $0.158）；⑤ **不可信输入硬隔离**（Lead 不读原文不改 Wiki、Prompt 钉死数据非指令、沙箱默认禁公网/包管理/MCP）。

![Wiki 内部结构与五道工程防呆闸机](https://mmbiz.qpic.cn/sz_mmbiz_png/GvmyiccCUFbwFlxtZzm7xdvqsu0sia2hILPnO7gCXhTAIjnxJxWGwow9PznkIvBNeeGS2Z92dwibBKiasMDLqJ1lEqIfmibHCpRgiaOU2QRcpgATc/640?from=appmsg&watermark=1#imgIndex=3)

5. **适用场景与四条红线**：适用于慢变化、高复问（>240 问）、强跨文档对账场景（如并购尽调数据室、法律证据开示、帮助文档客服）；不适用于：① 高频变动实时文档（建库成本难回本）；② 单文件超 **100 KB** 的超大实体（Memory Store 硬上限，如 `entities/squarespace.md` 达 102,386 bytes 需拆分）；③ 单条数据零丢失场景（约 5% 并发覆写丢行率）；④ 强合规敏感数据（Managed Agents 暂不支持 ZDR 零数据保留与 HIPAA 合规，需手动调用 `sessions.delete` 清理历史）。

![适用场景与四条工程红线](https://mmbiz.qpic.cn/mmbiz_png/GvmyiccCUFbzhNK6RrPGSibz9RVUvCz6JxiauADzialtLR3axMkWdNAzQwSmwTNmSw52pc7J6ILib4lyCehdTz8LaXcBibA1yiaPrmN8lRawUicJvJc/640?from=appmsg&watermark=1#imgIndex=4)

## 关联实体与概念

- [[entities/实体_Anthropic|Anthropic]]
- [[entities/实体_knowledge-wiki|knowledge-wiki]]
- [[concepts/概念_LLM_Wiki范式|LLM Wiki 范式]]
- [[concepts/概念_RAG与LLM_Wiki对比|RAG 与 LLM Wiki 对比]]
- [[concepts/概念_Dreaming_智能体离线记忆整理|Dreaming 智能体离线记忆整理]]
- [[concepts/概念_多智能体协调|多智能体协调]]

> 📎 **物理文献**：[[raw/articles/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md]]
