---
type: "source"
tags: ["LLM/inference", "Infra/serving"]
summary: "Daily Dose of DS 完整追踪一个请求在 vLLM 内部的流转全景：API Server 前置分词与 ZeroMQ 通信、Engine Core 调度与分块预填充（Chunked Prefill）、GPU 连续批处理自回归解码、抢占自愈与 /metrics 首字及流式时延解耦度量。"
sources: ["raw/articles/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md"]
updated: "2026-12-17"
---

# 2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9

- **作者**：Daily Dose of DS（Avi Chawla）
- **发布时间**：2026-12-10
- **原文链接**：https://www.dailydoseofds.com/llmops-crash-course-part-1/
- **唯一上游物理文献**：`raw/articles/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md`

---

## 核心要点

1. **三层组件解耦与请求流转**：
   - **API Server**：格式化对话（Chat Template 角色组装）、将文本转换为 Token ID、通过 ZeroMQ 与 Engine 内部通信，并在生成完毕后通过反分词器（Detokenizer）借助 SSE（Server-Sent Events）向客户端流式推送；
   - **Engine Core（调度器 Scheduler）**：集中控制显存 KV Cache 块分配、批次 Token Budget 配额限制，根据调度策略将就绪请求送入当前推理步；
   - **GPU Worker**：常驻模型权重，单步并行运行批次内的 Prefill 与连续自回归 Decode。
2. **分块预填充（Chunked Prefill）动态混部**：
   - 调度器设定单步处理的 Token Budget 上限；
   - 超长 Prompt 不必单次霸占 GPU，可切分成较小 Chunk 跨多个 GPU step 推进，并与正在解码（Decode）的其他请求混合在同一个批次内并发计算，消除长提示词阻塞解码流的问题。
3. **两阶段计算与连续批处理（Continuous Batching）**：
   - **Prefill 阶段**：处理完整 Prompt，计算并填充初始 KV Cache，采样产出第一个输出 Token；
   - **Decode 阶段**：自回归逐步推进，单步仅输入上一步生成的单 Token，复用既有 KV Cache，直至遇到 EOS 结束符或达长度上限退出；
   - 批次在每个 Step 之间动态更新，完成请求即刻退出并释放显存块，新就绪请求立即补位加入后续批次。
4. **显存水线压力与抢占恢复（Preemption）**：
   - 当并发请求增多导致物理 KV Cache 显存不足时，调度器会**暂停（Preempt）**部分请求并将其退回等待队列，同时释放其持有的显存块给其余请求完成；
   - 在 vLLM V1 架构中，被抢占的请求稍后重新获得调度时，可通过重算已保存的 Token 快速重建 KV Cache，客户端表现为流式输出短暂暂停而非报错中断。
5. **服务性能度量与瓶颈解耦（/metrics）**：
   - 必须将**首字时延（TTFT）**（受排队等待时间与 Prompt Prefill 算力影响）与**流式输出间隔（ITL / TPOT）**（受 GPU Step 耗时、Prompt 混部大小及抢占抖动影响）严格分开度量；
   - 暴露的原生指标包括：队列等待时间（Queue Time）、Prompt 处理耗时、排队请求数及输出延迟。

---

## 关键架构与流转图示

### 1. vLLM 端到端请求流转全景
![vLLM 端到端架构](https://substackcdn.com/image/fetch/$s_!y1GD!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F97853a52-2f9b-4820-a94f-47a0945b4d14_948x947.webp)
*图注：API Server 负责前后处理与 ZeroMQ 通信，Engine Core 集中排队与 KV 分配，GPU Worker 执行模型前向。*

### 2. Chunked Prefill 与连续批处理混部
![Chunked Prefill 混部示意图](https://substackcdn.com/image/fetch/$s_!cz6a!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F325d602c-1ca9-4c52-bce1-e218c8939db3_2752x1536.jpeg)
*图注：Prompt 分块与 Decode 请求共享单步批次，平衡整体吞吐量与单请求流式延迟。*

---

## 关联概念与实体

- 概念：[[concepts/概念_连续批处理|概念_连续批处理]]
- 概念：[[concepts/概念_PagedAttention_分页注意力|概念_PagedAttention_分页注意力]]
- 实体：[[entities/实体_vLLM|实体_vLLM]]

---

> 📎 **物理文献**：[[raw/articles/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md]]
