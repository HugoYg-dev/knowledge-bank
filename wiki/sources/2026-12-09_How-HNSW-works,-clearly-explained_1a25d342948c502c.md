---
type: "source"
tags: ["RAG/retrieval", "RAG/embedding", "Infra/storage"]
summary: "Daily Dose of DS 详细解析 HNSW 分层图检索机制与生产工程考量：跳跃式逐层探查、超参数权衡（k/ef_search/M/ef_construction）、内存预算规划、元数据过滤策略与软删除重建运维。"
sources: ["raw/articles/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md"]
updated: "2026-12-17"
---

# 2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c

- **作者**：Daily Dose of DS（Avi Chawla）
- **发布时间**：2026-12-09
- **原文链接**：https://www.dailydoseofds.com/building-rag-systems-course-part-18-with-implementation/
- **唯一上游物理文献**：`raw/articles/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md`

---

## 核心要点

1. **分层图跳跃式检索机制**：
   - 底层 Layer 0 包含全量向量，上层各层包含逐级减半/递减的稀疏向量子集，上层长边帮助查询在全图大跨度快速移动；
   - 查询向量从最高层入口点（Entry Point）进入，计算当前节点邻居距离并向更近邻居跳转（Greedy Routing）；当邻居均无更优距离时降至下一层继续跳跃，直至降落至 Layer 0 展开多候选候选集探索。
2. **检索与建图超参数权衡**：
   - **检索期**：`k` 控制最终返回数量，`ef_search` 控制探查时的动态候选集保留列表大小；增大 `ef_search` 显著提高召回率（Recall），但会线性增加距离计算延迟；
   - **建图期**：`M` 控制单节点连接数上限（直接影响图拓扑持久化显存/内存体积），`ef_construction` 控制插入节点时寻找最近邻的广度（增加建图与插入时间，但不增加图存储结构大小）。
3. **内存预算整体规划与压缩边界**：
   - 100 万个 768 维 float32 原始向量仅原始数值就需要约 3.1 GB；此外图拓扑链接、向量 ID、元数据索引和运行时工作区均占用大量额外内存；
   - 标量/乘积量化（如 1 byte/dim 减至 1/4，1 bit/dim 理论减至 1/32）仅能压缩原始向量部分，图连接与元数据结构保持不变；且若需要两阶段高精度重排（Reranking），仍需在磁盘或内存保留全精度向量。
4. **元数据过滤策略（Filtering Strategies）**：
   - **后过滤（Post-filtering）**：图遍历结束后过滤，可能导致返回结果不足 $k$ 条；
   - **带过滤遍历（Traversal with Filter）**：若强行仅沿符合条件的节点遍历，可能因图连通性被破坏而断路；
   - **现代向量数据库解法**：Weaviate 支持穿透非白名单节点进行跳跃但仅在结果中采纳合法节点；Qdrant 在建图期为元数据字段构建专属过滤连接；在过滤子集极小时引擎自适应回退到精确暴力扫描（Exact Scan）。
5. **软删除、索引重建与分片运维**：
   - hnswlib 的 `mark_deleted` 仅将节点从搜索中屏蔽，不物理释放内存；大量累积的软删除节点会导致图遍历效率衰退，需规划离线后台重建（Rebuild，期间新旧索引需短暂停留共存）；
   - 分片（Sharding）广播查询存在木桶短板延迟，需依托分片路由（Routing）避免全分片扇出。

---

## 关键架构与检索流程图示

### 1. HNSW 分层图逐层下降检索机制
![分层图搜索](https://substackcdn.com/image/fetch/$s_!zokE!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fac726a6d-cf4a-4980-b213-8e4b116aca29_2752x1536.jpeg)
*图注：查询从顶层稀疏图切入快速缩小范围，无更近邻居时逐层下降，在底层 Layer 0 完成密集候选搜索。*

### 2. 内存预算组成剖析
![HNSW 内存预算模型](https://substackcdn.com/image/fetch/$s_!T6mw!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4deb2866-8261-466f-8e89-36926d89f501_2752x1536.jpeg)
*图注：100 万 768 维 float32 原始向量自身占 3.1 GB，总内存预算需叠加图连接（M）、ID、元数据索引和运行时空间。*

---

## 关联概念与实体

- 概念：[[concepts/概念_HNSW_分层可导航小世界图|概念_HNSW_分层可导航小世界图]]
- 概念：[[concepts/概念_向量索引方法|概念_向量索引方法]]
- 概念：[[concepts/概念_IVF_倒排索引|概念_IVF_倒排索引]]

---

> 📎 **物理文献**：[[raw/articles/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md]]
