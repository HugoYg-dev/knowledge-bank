---
type: "source"
tags:
  - "Infra/serving"
  - "LLM/inference"
summary: "Daily Dose of DS 深入解析大模型推理中的 KV Cache 感知负载均衡（KV Cache-Aware Load Balancing）：揭示单纯按请求数分发的传统负载均衡为何错失前缀缓存复用，详解块级上下文哈希链匹配、热点副本排队拥塞与 Prefill 节省的代价评分模型（如 NVIDIA Dynamo），以及 SGLang v0.4 近似缓存视图将命中率从 20% 提至 75%、吞吐量提升 1.9 倍的基准实证。"
sources:
  - "raw/articles/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md"
updated: "2026-11-29"
---

# KV cache-aware load balancing, clearly explained

## 来源信息
- **标题**：KV cache-aware load balancing, clearly explained
- **来源**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **原邮件主题**：KV Cache-Aware Load Balancing（文章序号 `1a21037236520600:2`）
- **发布日期**：2026-11-25
- **内容层级**：`email_fallback`
- **关联课程链接**：[LLMOps Crash Course](https://www.dailydoseofds.com/llmops-crash-course-part-1/)

---

## 核心要点

### 1. 为什么“最空闲的副本”未必是最快的推理节点
在传统 Web 服务中，负载均衡器通常将新请求发往当前并发请求数最少（Least Busy）的副本（Replica）。但在大语言模型推理中，这一策略往往失效：
- **核心矛盾**：另一个略忙的副本显存中可能已经持有该请求绝大部分 Prompt 的 **[[concepts/概念_KV_Cache_键值缓存|KV Cache]]**，可直接跳过重复计算；而最空闲的副本由于没有任何缓存积累，必须从头对整个 Prompt 执行完整的 **[[concepts/概念_LLM推理两阶段|Prefill（预填充）]]** 计算。
- **Agent 场景的高重复特征**：智能体在多轮循环中会反复发送完全相同的系统指令（System Instructions）、工具定义（Tool Definitions）以及历史对话前缀。前缀缓存（Prefix Caching）允许后续请求直接复用相同前缀已计算出的 Attention Keys 与 Values，但**前提是处理该请求的 Worker 节点本地显存中确实驻留着这份缓存状态**。
- **实例对比**：假设 `Replica A` 已缓存了共享前缀的 3 个块（Blocks），而 `Replica B` 没有任何缓存。当一个携带“该 3 个旧块 + 1 个新块”的请求到达时，`Replica A` 只需复用前 3 块并计算最后 1 个新块；而发往 `Replica B` 则必须重新计算全部 4 个块。

![](https://substackcdn.com/image/fetch/$s_!JbKl!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe247c425-3c21-4436-9f35-250ce2f02d61_2528x1696.jpeg)
> 图 1：传统负载均衡器仅统计请求数，忽略了副本间 KV Cache 命中率的巨大差异

![](https://substackcdn.com/image/fetch/$s_!OjIe!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F849c3792-357c-4ecc-b3a2-a868a2597fbd_2528x1696.jpeg)
> 图 2：Replica A 复用已缓存的 3 个前缀块仅需计算 1 个新块，而 Replica B 需全量计算 4 个块

---

### 2. KV 感知路由器（KV-Aware Router）的双维协同机制
一个 KV Cache 感知的路由器在选择目标副本时，必须同时权衡**可复用的缓存状态（Cached State）**与**节点当前负载（Existing Workload）**：
- **双维估算**：路由器实时估算每个 Worker 能够复用多少比例的 Prompt，以及该 Worker 队列中已积压了多少计算任务。
- **事件驱动的缓存索引同步**：在基于事件（Event-based）的架构设计中，各个 Worker 节点会在发生缓存块新增（Cache Additions）或显存驱逐（Evictions）时主动向路由器上报事件，使路由器维护的全局缓存索引视图保持最新。

![](https://substackcdn.com/image/fetch/$s_!etgt!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fed19898b-7bbf-45c9-a056-fff84cc45f62_2528x1696.jpeg)
> 图 3：事件驱动架构下 Worker 向 KV-Aware Router 实时上报缓存新增与驱逐状态

---

### 3. 块级链式哈希（Block Hashes）与提示词布局纪律
路由器通过**块哈希（Block Hashes）**快速识别匹配的前缀块（与 [[concepts/概念_PagedAttention_分页注意力|PagedAttention]] 块级管理一脉相承）：
- **前缀上下文依赖性**：由于自回归因果注意力中每个块内的 KV 状态严格依赖于它前面的所有 Token，块哈希必须将**前置上下文（Preceding Context）**一并纳入哈希计算（即构成父子哈希链）。
- **链式失效机理**：
  - 若请求序列以块 `A -> B -> C` 开头，当末尾追加新块 `D`（即 `A -> B -> C -> D`）时，前三个块的哈希完全一致，缓存可直接复用；
  - 但如果将开头的 `A` 修改为 `X`（变成 `X -> B -> C`），即便块 `B` 和块 `C` 的文本字面内容丝毫未变，由于其前置上下文已改变，它们的块哈希与 KV 状态也会彻底失配（Break the match），导致全部无法复用。
- **Prompt 布局工程启示**：在设计 Prompt 结构时，**必须将稳定的系统指令与工具定义放置在最前端，而将动态变化的请求内容置于末尾**，并在模型与缓存配置兼容的前提下最大化跨请求前缀复用率。

![](https://substackcdn.com/image/fetch/$s_!IUkK!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F000a5848-74b2-47c4-97b9-84e2233c4d70_2528x1696.jpeg)
> 图 4：块哈希包含前置上下文依赖——修改首块 A 为 X 会导致后续内容相同的 B、C 块缓存全部失效

---

### 4. 热点前缀拥塞与路由代价评分模型（Cost Model）
单纯遵循“谁缓存命中最多就发给谁”的贪心策略，会导致严重的**工作节点过载（Worker Overload）**：
- **热点前缀聚集效应**：一个高频出现的热门共享前缀会将大量并发请求吸引到同一个副本上；当该副本排队过长时，**在队列中苦等的时间反而会超过在另一台空闲副本上从头计算完整 Prompt 的时间**。
- **Prefill 节省与排队等待的量化权衡**：路由器必须对“节省的 Prefill 计算量”与“额外引入的排队延迟”进行综合打分对比。文中给出了一个直观的代价评分示例（总代价越低越优先）：

| 候选副本 | 剩余需 Prefill 的块数 (Prefill Cost) | 节点当前负载代价 (Load Cost) | 综合路由评分 (Total Score) | 路由决策结果 |
| :--- | :---: | :---: | :---: | :--- |
| **Replica 1** | 1 块（已缓存 3 块前缀） | 6 | **$1 + 6 = 7$** | **胜出（最优选择）**：尽管已有负载高于 Replica 2，但缓存复用省下的 Prefill 开销足以弥补负载差距 |
| **Replica 2** | 4 块（无缓存，需全量重算） | 4 | $4 + 4 = 8$ | 落选：虽然节点更空闲，但全量重算 4 块的总代价更高 |
| **Replica 3** | 1 块（同样缓存了 3 块前缀） | 14 | $1 + 14 = 15$ | 落选：虽然命中缓存，但节点已严重拥塞（Load Cost=14），强行路由会引发排队恶化 |

- **工业界落地代表**：上述评分并非直接对应毫秒数，而是说明决策逻辑；生产级路由器均配有专属代价模型与权重（例如 [[entities/实体_NVIDIA|NVIDIA]] **Dynamo** 架构文档便详细定义了如何将可复用缓存状态与预测工作负载结合建模）。

![](https://substackcdn.com/image/fetch/$s_!TasP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F671821a4-6e95-4614-a78e-cfeb44dbd3f2_2528x1696.jpeg)
> 图 5：热门前缀将大量请求吸引至同一副本，导致排队等待时间超过全量重算开销

![](https://substackcdn.com/image/fetch/$s_!jR5d!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd4fe20b8-8fab-4753-aa61-b263773f473d_2528x1696.jpeg)
> 图 6：Replica 1（得分 7）、Replica 2（得分 8）与 Replica 3（得分 15）的缓存加负载综合评分决策对比

---

### 5. 缓存视图维护与 SGLang v0.4 基准实证
在两次路由决策之间，底层 Worker 会不断驱逐旧块以释放显存、发生重启或接收新请求，因此路由器的缓存视图需要持续维护：
- **近似视图 vs 严格同步**：不同框架采取了不同取舍。[[entities/实体_SGLang|SGLang]] **v0.4** 最初的路由器设计选择了在路由侧维护**近似缓存视图（Approximate Cache View）**，而无需各个 Worker 节点与路由器进行重度的强状态同步。
- **SGLang 共享前缀基准测试收益**：
  - **缓存命中率（Cache Hits）**：从 **20% 跃升至 75%**；
  - **系统总吞吐量（Throughput）**：从 **82,665 tokens/s 提升至 158,596 tokens/s**，提升约 **1.9 倍（~1.9x）**。
- **适用边界与压测准则**：
  1. **流量分布依赖**：SGLang 该项基准测试的负载包含均衡分组的长共享前缀（Balanced groups of long shared prefixes）。如果线上真实流量大多是彼此毫无关联的独立短 Prompt，可复用的计算量极小，则不应假设能获得同等幅度的加速。
  2. **生产评估核心指标**：在部署压测对比不同路由策略时，必须在相同流量与硬件下，同时测量**首字延迟（TTFT，尤其需关注长尾慢请求 P95/P99）**、**总吞吐量（Throughput）**以及**避免的 Prefill 计算量**——如果缓存命中率提高了，但请求在队列中等待的时间反而变长，则并非真正的系统优化。
  3. **路由与跨节点 KV 传输的边界**：KV 感知路由本身**只负责分发请求，不会在节点间搬运已缓存的张量**；如果部署架构需要在不同 Worker 之间物理迁移 KV 状态（如 PD 分离或分布式缓存池 [[concepts/概念_LMCache_解耦式KV缓存|LMCache]]），必须额外部署独立的 KV 传输机制。

![](https://substackcdn.com/image/fetch/$s_!UkEQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbfec99fa-4f56-4250-b440-e4c315ef1273_2528x1696.jpeg)
> 图 7：SGLang v0.4 近似缓存感知路由在长共享前缀基准下将命中率从 20% 提升至 75%，吞吐量提升 1.9 倍（82,665 → 158,596 tok/s）

---

## 关联概念与实体

- **关联概念**：
  - [[concepts/概念_KV_Cache_键值缓存|概念_KV_Cache_键值缓存]]
  - [[concepts/概念_PagedAttention_分页注意力|概念_PagedAttention_分页注意力]]
  - [[concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]
  - [[concepts/概念_LMCache_解耦式KV缓存|概念_LMCache_解耦式KV缓存]]
  - [[concepts/概念_上下文工程|概念_上下文工程]]
- **关联实体**：
  - [[entities/实体_SGLang|实体_SGLang]]
  - [[entities/实体_NVIDIA|实体_NVIDIA]]
  - [[entities/实体_vLLM|实体_vLLM]]

> 📎 **物理文献**：[[raw/articles/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md]]
