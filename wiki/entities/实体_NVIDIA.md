---
type: entity
tags:
- Infra/gpu
- DeepLearning
summary: 全球人工智能算力与 GPU 硬件基础架构的领导企业，构建了以 CUDA、TensorRT 和 Megatron 为核心的软硬件加速生态。
sources:
- wiki/sources/PyTorch常用代码段合集.md
- wiki/sources/入局AI_Infra系统设计与挑战.md
- wiki/sources/大模型显存计算公式与优化.md
- wiki/sources/How_a_GPU_Actually_Works.md
- wiki/sources/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md
- wiki/sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md
- "wiki/sources/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md"
updated: '2026-12-17'
---
# 实体_NVIDIA

全球领先的加速计算与 GPU 半导体企业，现代深度学习、大语言模型与人工智能软硬件基础设施的基石提供商。

## 核心贡献与技术生态
- **GPU 算力硬件平台**：推出 V100/A100/H100/H200/Blackwell 等专为深度学习矩阵计算与 AI 训练推理优化的硬件架构，提供海量算力与高带宽显存（HBM）。
  - [原文陈述] 在 2026-08-18 的 GPU 工作原理来源中，NVIDIA **H100 SXM5**（Dense BF16 989 TFLOPS，3.35 TB/s 显存带宽）被用作主流算力基准，其硬件平衡阈值约为 **295 ops/byte**；而 **H200** 在保持算力不变的前提下将显存带宽提升至 4.8 TB/s，主动将平衡阈值压降至 **206 ops/byte**，以显著缓解大模型自回归解码阶段严重的内存带宽受限（Memory-bound）瓶颈。
  - [原文陈述] 在 2026-12-05 的低比特浮点量化来源中，NVIDIA 在 Blackwell 架构上随第五代 Tensor Core 正式推出 **NVFP4** 与 MXFP4 原生矩阵计算指令。NVFP4 采用 16 个 E2M1 元素配 1 个 E4M3 块 Scale 加 1 个 FP32 张量级 Scale 的双层缩放架构，在 DeepSeek-R1-0528 上关键评测精度下降在 1% 以内，模型显存降至 FP16 的 1/3.5、FP8 的 1/1.8；其 Ada、Hopper 架构则奠定了工业界 FP8（E4M3/E5M2）计算基石。
- **CUDA 编程开发生态**：建立统治级的并行计算架构与 CUDA 库生态，使开发人员能够在 GPU 上高效执行各类深度学习与高性能计算任务。
- **分布式与加速推理**：研发 Megatron-LM 分布式大模型训练框架（支持 TP/PP/EP 等多维并行）、TensorRT 推理加速引擎、Triton 推理服务架构以及 **NVIDIA Dynamo** 分布式推理服务框架（在 2026-11-25 来源中，NVIDIA Dynamo 被引为生产级 KV Cache 感知路由器的代表，通过专属代价模型将可复用的前缀缓存状态与预测节点工作负载相结合以实现最优副本调度）。

- **企业数据本体与 Agent 工具生态**：开源 [[entities/实体_Auto_Ontology|Auto Ontology]]（Apache 2.0，2026-11），从企业元数据通过混合 SQL/规则与模型步骤自动编译本体至 Postgres + pgvector，并通过只读 MCP Server、CLI 与 REST API 暴露给 Agent，默认集成 NVIDIA NIM（`nemotron-3.5-lightning-30b-a3b`、`embed-1b`、`rerank-8b`），在 BIRD-Interact 与 BEAVER 评测中排名第一。

## 关联

- [[sources/大模型显存计算公式与优化]]（来源）
- [[sources/How_a_GPU_Actually_Works]]（来源）
- [[wiki/sources/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md]]（来源）
- [[concepts/概念_AI硬件加速芯片架构|概念_AI硬件加速芯片架构]]
- [[concepts/概念_Roofline模型与算力强度|概念_Roofline模型与算力强度]]
- [[concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]

- [[sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent]]（来源）
- [[entities/实体_Auto_Ontology|Auto Ontology]]
