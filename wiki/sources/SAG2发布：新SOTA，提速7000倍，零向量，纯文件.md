---
type: "source"
tags: ["RAG/retrieval", "RAG/query"]
summary: "智跃 Zleap 发布无 LLM 建库、零向量索引的纯文件多跳检索框架 SAG2 及桌面应用 SAG Wiki：以 BM25 + 关键词—段落动态超边 + JEV 查询时判断实现建库提速约 7000 倍，并在 MuSiQue 等多跳数据集与 51 万企业文档上刷新 SOTA。"
sources: ["raw/articles/SAG2发布：新SOTA，提速7000倍，零向量，纯文件.md"]
updated: "2026-12-03"
---

# SAG2发布：新SOTA，提速7000倍，零向量，纯文件

## 来源信息
- **标题**：SAG2发布：新SOTA，提速7000倍，零向量，纯文件
- **作者**：Jomy（智跃 Zleap）
- **发布时间**：2026-10-19
- **原文链接**：[微信公众号](https://mp.weixin.qq.com/s/AZ54uMsAUXRxvgqw_RvI9Q)
- **论文链接**：[arXiv:2610.22588](https://arxiv.org/abs/2610.22588)
- **开源代码**：[Zleap-AI/SAG-Benchmark](https://github.com/Zleap-AI/SAG-Benchmark) / [Zleap-AI/SAG-Wiki](https://github.com/Zleap-AI/SAG-Wiki)

---

## 核心要点

1. **零向量、免 LLM 建库与 7,000 倍索引提速**：
   - 一代 [[concepts/概念_SAG_动态超边结构化检索增强生成|SAG]] 虽通过“事项—实体”超边省去了三元组逐条抽取，但入库仍需逐段调用 LLM 提取事项与实体并生成向量。
   - **SAG2** 彻底取消入库阶段的 LLM 调用与 Embedding 向量化，直接对原文建立基于 [[concepts/概念_BM25_最佳匹配25算法|BM25]] 的关键词倒排索引并存入 SQLite 单文件。
   - 在 MuSiQue（11,656 个段落）上，原 SAG 论文建库耗时 4.57 小时（消耗 2,826 万 tokens），而 SAG2 在 M4 Pro（64 GB 内存）Mac 上连续重建三次中位耗时仅 **2.36 秒**（提速约 7,000 倍）；在 511,962 个文档（约 24.65 亿字符）上完成清点、建库与完整性检查共耗时 8 分 32 秒（约每百万字符 200 毫秒）。

2. **“关键词—段落”动态超边 + JEV 查询时语义判断**：
   - 基于“智能守恒”思路，SAG2 将语义判断从入库阶段后推至提问阶段：入库仅保留原文段落与关键词关联，构成 **“段落 → 关键词 → 另一个段落”** 的动态超边结构。
   - 检索时先由 BM25 召回候选段落，再由专用判断模型 [[entities/实体_Jev|JEV]] 结合问题与已收集证据直接输出相关性判断分数（无需生成长文本分析），随后从命中段落提取关键词继续多跳扩展检索。
   - 若需本地部署，亦可用 Rerank 模型替代 JEV，但当前开源替代模型在速度与效果上仍不及 JEV。

   ![SAG2 多跳检索流程与动态超边机制](https://mmecoa.qpic.cn/mmecoa_png/sUpr8DywxSwZ5O6xOr7xTMkTp7aXP7OYVn4FxPG9fvmNPjJ5KIDqnLs3ibuicDbDicKOtID13BvbvhJEIEwDXrzwPFaOBpHcXVhm5CyKkiaAsag/640?wx_fmt=png&from=appmsg#imgIndex=2)
   *图：SAG2 基于 BM25、关键词—段落动态超边与 JEV 证据评分的多跳检索流程*

3. **三大公开多跳数据集刷新 SOTA**：
   - 在 MuSiQue、2WikiMultiHopQA 与 HotpotQA 各 1,000 道问题上的评测显示，SAG2 在 Recall@5 与 Recall@10 两项指标上全面刷新 SOTA：
     - **MuSiQue**：Recall@5 达 **80.68%**（比 HippoRAG 2 高 15.55 个百分点），Recall@10 达 **86.62%**（高 12.86 个百分点）；
     - **2WikiMultiHopQA**：Recall@5 从 SAG 的 93.34% 提升至 **97.35%**，Recall@10 提升 3.86 个百分点；
     - **HotpotQA**：Recall@5 从 SAG 的 96.50% 提升至 **98.45%**，Recall@10 提升 1.30 个百分点。

   ![SAG2 在三个公开多跳数据集上的 Recall@5 与 Recall@10 对比](https://mmecoa.qpic.cn/sz_mmecoa_png/sUpr8DywxSxl9m2HUdBiaiaS8rRDfOG0XQbBr4gnzdEx5RlGBKgHgd6rdznxIAylTOBXic4N4G5LmuhcqeOJtlc6xySKUs5MceicdyUf9pnxwUI/640?wx_fmt=png&from=appmsg#imgIndex=0)
   *图：SAG2 在 MuSiQue、2WikiMultiHopQA 与 HotpotQA 上的 SOTA 召回表现*

4. **51 万企业文档大规模评测（EnterpriseRAG-Bench）**：
   - 在模拟邮件、消息、工单与会议记录的 EnterpriseRAG-Bench（511,962 份文档、约 24.65 亿字符）上，既往规模研究中多种 [[concepts/概念_Graph_RAG_知识图谱增强检索|GraphRAG]] 类方案均未跑完全量（LightRAG 止于 2,254 篇，MS-GraphRAG 8,750 篇，HippoRAG 2 与 LinearRAG 止于 131,876 篇）。
   - SAG2 约 1 个多小时完成全量 511,962 篇文档检索评测，在 470 道含参考文档的问题上取得 **81.10%** 的文档 Recall@10，显著高于基准论文的 BM25（68.4%）、Bash Agent（55.8%）和向量检索（46.0%）。

5. **桌面应用 SAG Wiki 与 Agent Harness / 记忆集成**：
   - 基于 SAG2 开源桌面应用 **SAG Wiki**（Windows 版约 9.5 MB，macOS 版约 12.5 MB），直接指向本地文件夹即可索引与问答，单次检索通常 1–3 秒。
   - **Agent 协同增效**：让 Bash Agent 通过命令行调用 SAG2 补充检索，在 MuSiQue（1,000 题）上可将 Recall@10 从 86.62% 进一步提升至 **95.39%**；在用 SAG2 替代 `grep` 作为 Agent 工具的实验中，Token 消耗减少约三分之二。
   - 由于索引与原文全部保存在单文件 SQLite 中、无需独立数据库服务，SAG2 同样适用于 Agent 记忆（在 LOCOMO 与 LongMemEval 记忆数据集上未做专门适配即取得 SOTA）。

---

## 关联概念与实体

- **关联概念**：[[concepts/概念_SAG_动态超边结构化检索增强生成|SAG]]、[[concepts/概念_BM25_最佳匹配25算法|BM25]]、[[concepts/概念_Graph_RAG_知识图谱增强检索|GraphRAG]]
- **关联实体**：[[entities/实体_Jev|Jev]]

---

> 📎 **物理文献**：[[raw/articles/SAG2发布：新SOTA，提速7000倍，零向量，纯文件.md]]
