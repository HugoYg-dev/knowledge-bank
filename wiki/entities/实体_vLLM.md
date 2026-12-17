---
type: entity
tags:
- Infra/serving
- LLM/inference
summary: vLLM 是开源 LLM 推理框架，支持 KV Cache、连续批处理（Continuous Batching）、PagedAttention 等核心优化，是当前主流高吞吐低延时推理引擎。
sources:
- wiki/sources/LLM后训练技术全景解读.md
- wiki/sources/MiniMax_vs_Kimi_注意力路线之争.md
- wiki/sources/R1复现认知与误区.md
- wiki/sources/Tongyi DeepResearch的技术报告探秘.md
- wiki/sources/入局AI_Infra系统设计与挑战.md
- wiki/sources/推测解码Speculative_Decoding综述.md
- wiki/sources/淘宝直播数字人_TTS语音合成技术.md
- wiki/sources/2026-08-05_How-to-serve-5-models-on-one-GPU_19fd38.md
- wiki/sources/2026-08-07_8-LLM-precision-formats_19fddf.md
- wiki/sources/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md
- wiki/sources/KV_Cache_Engineering_for_LLM_Serving.md
- wiki/sources/大模型推理引擎 vLLM 是什么？.md
- wiki/sources/非算法工程师也能看懂_推理框架的来龙去脉.md
- "wiki/sources/2026-08-13_Continuous-batching-in-LLMs_19ffcb7da4673b07.md"
- "wiki/sources/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md"
- "wiki/sources/2026-08-31_Researchers-built-a-new-AI-inference-engine_1a0580f9aa7f67f1.md"
- "wiki/sources/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md"
- "wiki/sources/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md"
- "wiki/sources/腾讯15年资深后台工程师_转战大模型推理的抉择.md"
- "wiki/sources/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md"
- "wiki/sources/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md"
- "wiki/sources/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md"
updated: '2026-12-17'
---

# 实体：vLLM

## 简介

vLLM 是一个开源 LLM 推理框架（UC Berkeley），以高吞吐量和低延时为目标。在全文中被多次提及作为 KV Cache、PagedAttention 和连续批处理的代表实现。

## 在本文语境中的角色

- 几乎所有 LLM 推理框架都支持 KV Cache，vLLM 为典型代表
- vLLM 的 Continuous Batching 实现连续批处理
- [原文陈述] 在 2026-08-05 的多模型服务来源中，vLLM 被作为独立服务进程的代表；该文指出其 `--gpu-memory-utilization` 默认值为 0.9，多进程共用单卡时需要外部协调显存与调度。
- [原文陈述] 2026-08-07 的精度格式来源将 vLLM 列为 4-bit 格式在本地/推理生态中常见的使用场景之一。
- [原文陈述] 在 2026-09-03 的注意力机制解析来源中，vLLM 的 **PagedAttention** 机制被详细分析：其借鉴操作系统虚拟内存分页机制，通过 Block Table 将每个请求的逻辑 KV 块映射到离散物理块，彻底消除了传统预分配连续显存导致的 60%–80% 显存碎片浪费，将显存浪费降至 4% 以下。
- [原文陈述] 在 2026-09-07 的 KV Cache 工程化来源中，vLLM 被作为工业级显存优化的核心参考实现：
  1. **FP8 KV 缓存与局部层保护**：原生支持 `--kv-cache-dtype fp8`，并支持通过 `--kv-cache-dtype-skip-layers sliding_window` 保留对精度敏感的滑动窗口局部层不降级；
  2. **自动前缀缓存（APC）**：基于 Token 块哈希链跨并发请求复用 System Prompt 与 Tool Schema 块；
  3. **CPU 内存卸载（Offloading）**：通过 `--kv-offloading-size 16 --kv-offloading-backend native` 支持将冷会话的 KV 块换出至 Host RAM，释放 GPU 显存。
- [原文陈述] 在 2026-11-10 的推理引擎科普精读来源中，vLLM 的端到端运行流程与系统级调优机制被完整梳理：
  1. **三层协作架构**：最外层 API Server 兼容 OpenAI 格式并处理 Token 切分；核心层 Engine Core 集中掌管请求调度、显存池、块表寻址、前缀匹配与抢占逻辑；底层 GPU Worker 绑定单卡并执行注意力计算；
  2. **端到端请求流转四部曲**：用户请求接入并匹配前缀缓存 -> 编入当前连续批处理计算步 -> 依据块表读取离散 KV 逐 token 计算推进 -> 生成完成（EOS）立即退出批次并退还显存块；
  3. **分块预填充（Chunked Prefill）**：将超长 Prompt 切分为固定 token 分块并在多轮迭代中穿插其他请求的解码，避免 Prefill 阶段长时间霸占 GPU 造成输出停顿，在吞吐优先场景下支持将单轮预算调至 8192 以上；
  4. **指标驱动的针对性调优**：以 API 暴露的 KV Cache 使用率接近 1.0、请求持续排队、抢占次数（Preemption）上升为容量告警信号，结合调优 `--gpu-memory-utilization`、`--max-model-len`、`--kv-cache-dtype fp8` 及前置静态系统提示词等策略解除瓶颈；
  5. **生产服务运维与参数范式**：单卡放得下高并发场景支持 `--data-parallel-size` 多副本横向扩展；对外服务严格要求绑定 `--api-key`；启动显存不足时依据报错末尾预估值显式压减 `--max-model-len`；提供 CUDA Graphs 录图与 `--enforce-eager` 显存速度权衡，老旧卡自动回退 `float16`，并废弃历史 `--swap-space`。
- [原文陈述] 在 2026-10-21 的推理框架演进来源中，vLLM 被作为学术向工业基建转化的行业基础设施：
  1. 2023 年 6 月由 UC Berkeley Sky Computing Lab 首次公开提出 PagedAttention，2025 年 5 月正式成为 PyTorch 基金会托管项目，GitHub 星标约 9.4 万；
  2. 架构上推出硬件插件机制，芯片厂商可在主项目外独立维护后端（如华为昇腾 vllm-ascend、昆仑芯 vLLM-Kunlun、沐曦等），成为国产芯片异构部署的关键适配基座；
  3. 建立“发布即部署”的模型厂商协同机制（如 DeepSeek V3.2-Exp、阿里 Qwen3-Next 均在发布当日或次日即由社区提供原生支持）。
- [原文陈述] 在 2026-12-05 的低比特浮点量化来源中，vLLM v0.32.0 展现了完善的 FP8 与 FP4 服务化支持：
  1. **在线 FP8 粒度方案**：支持 `fp8_per_tensor`（张量级）、`fp8_per_channel`（输出通道级，动态 Per-token 激活）与 `fp8_per_block`（128×128 权重块 + 1×128 激活块）；
  2. **微块 FP4 与模型格式**：支持在线 `--quantization mxfp4`（权重 E2M1 + 每 1×32 E8M0 Scale）、`--quantization mxfp8`（W8A8 需 SM100+）以及离线 ModelOpt 检查点 `modelopt_fp4`（原生 FP4 或 Marlin W4A16 回退）；
  3. **后端算子统一解耦**：通过 `--linear-backend` 显式指定线性层 Kernel（`cutlass`、`flashinfer_cutlass`、`flashinfer_trtllm`、`marlin`），取代旧版环境变量。
- [原文陈述] 在 2026-12-07 的受限解码来源中，vLLM 被作为工业级推理服务中原生支持受限解码（Constrained Decoding / Guided Decoding）的标准实现，支持传入 Schema 与形式文法，利用后端语法编译器（如 XGrammar）在 Logits 采样阶段进行动态掩码过滤（Token Masking），保证高并发服务中的 100% 结构化输出合规。
- [原文陈述] 在 2026-12-10 的端到端请求流转解析来源中，vLLM 内部执行流被完整细化：
  1. **三层组件与 IPC**：API Server（格式化 Chat Template、分词、ZeroMQ 消息队列通信、SSE 流式回传）、Engine Core（Token Budget 与 KV 调度）、GPU Worker（常驻权重前向计算）；
  2. **分块预填充与动态混部**：超长 Prompt 拆为 Chunked Prefill 分块，跨步与解码中的请求共享同一个 GPU 批次，消除长文本对流式输出的阻塞；
  3. **显存抢占与 V1 自愈恢复**：高并发显存紧张时主动触发 Preemption 暂停请求退回队列并释放其显存块，V1 架构中通过重算保存的 Token 快速重建 KV Cache；
  4. **指标驱动优化**：通过 `/metrics` 将首字时延（TTFT，包含队列等待与 Prefill）与流式间隔（ITL / TPOT，受批次混部与抢占影响）严格解耦度量。

## 关联

- [[入局AI_Infra系统设计与挑战]]（来源）
- [[wiki/sources/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md]]（来源）
- [[sources/KV_Cache_Engineering_for_LLM_Serving]]（来源）
- [[wiki/sources/大模型推理引擎 vLLM 是什么？.md]]（来源）
- [[wiki/sources/非算法工程师也能看懂_推理框架的来龙去脉.md]]（来源）
- [[wiki/sources/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md]]（来源）
- [[wiki/sources/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md]]（来源）
- [[wiki/sources/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md]]（来源）
- [[concepts/概念_PagedAttention_分页注意力]]
- [[concepts/概念_PD_预填充解码分离]]
- [[概念_KV_Cache_键值缓存]]
- [[概念_连续批处理]]
- [[concepts/概念_FlashAttention_快速注意力]]
- [[concepts/概念_量化|概念_量化]]
- [[concepts/概念_结构化输出|概念_结构化输出]]


