---
type: concept
tags:
- LLM/training
summary: Muon 是一种面向二维矩阵参数的正交化深度学习优化器，利用 Newton-Schulz 迭代正交化更新梯度矩阵，在 Kimi K2 及美团统一推荐基座 MTFM 中成功落地并显著提升训练稳定性与收敛平滑度。
aliases:
  - "Muon"
  - "Muon Optimizer"
  - "Muon优化器"
  - "概念_Muon优化器"
sources:
- wiki/sources/2025年七大顶流大模型架构.md
- wiki/sources/从DeepSeek-V3到Kimi_K2_八种现代LLM架构大比较.md
- wiki/sources/MTFM_美团统一推荐基座大模型在外卖多业务场景的落地实践.md
- wiki/sources/2026-11-02_12-optimizers-for-training-neural-networks_1a19e2c67284daff.md
- "wiki/sources/近6年的大模型架构，我挨个试了个遍.md"
updated: '2026-11-04'
---


# 概念_Muon优化器

Muon 是一种主要面向二维矩阵参数的高性能深度学习优化器，通过将传统的动量更新与矩阵正交化方法相结合，有效替代了传统业界标杆 AdamW。其最早在万亿参数级模型 Kimi K2 的生产训练中引发业界关注，随后在美团推荐基座大模型 MTFM 的工业级深层残差网络中成功落地。

## 背景与数学原理

- **AdamW 的局限**：AdamW 长期是大模型训练的标准优化器，结合权重衰减修正 Adam 的 L2 正则化行为，但对高维深层矩阵参数的梯度尺度各向异性敏感。
- **Newton-Schulz 迭代正交化**：Muon 使用 Newton-Schulz（NS）多项式迭代算法，在线对 2D 权重矩阵的动量梯度进行谱范数归一化与正交化逼近，使参数更新方向更加均衡稳定。
- **稳定性工程调优**：在工业前沿实践（如月之暗面与美团）中，通常在标准 Muon 基础上额外注入 **Weight Decay** 与 **Update RMS Scale**，防止更新步长过大导致的数值发散。

### 参数覆盖选择（Parameter Selection）与混合配置

Muon 优化器在模型参数上的应用具有明确的选择性：
- **二维隐藏层权重矩阵**：Muon 通常专门应用于 Transformer 等深层网络的二维隐藏层（Hidden Weight Matrices）。通过 Newton-Schulz 多项式迭代正交化更新矩阵，均衡奇异值谱范数（Even out singular values），从而改变矩阵更新的几何流形，提升超大规模模型深层残差网络的训练稳定性。
- **嵌入层与输出层保持 AdamW**：对于 Embedding 词嵌入层、输出层（Output Layer / LM Head）以及向量形式的一维参数（如 LayerNorm / RMSNorm 缩放因子、Bias 等），Muon 并不适用，工程实践中必须由 AdamW（或类似标量自适应优化器）协同处理，形成两路分工的混合优化器配置。

## 工业实践与代表模型

### 1. Kimi K2（万亿参数 LLM）

- 首次在万亿参数生产级基座模型中全量采用 Muon 取代 AdamW。
- 训练损失曲线极为平滑（平滑程度显著优于 AdamW），为超大规模模型的稳定收敛奠定了基础。

### 2. 美团 MTFM（推荐基座大模型）

- **参数作用范围**：仅将 Muon 作用于骨干网络 HSTU 的 UQKV 投影与 Output Projection 核心 Dense 矩阵，在速度与精度间取得最优平衡；配合深度感知初始化，使多组随机重复实验的 Train AUC 波动从 0.4pp 缩减至 0.1pp。
- **针对小矩阵的批处理并行（Batch-Muon）**：针对推荐场景中小矩阵无法充分填满 GPU、传统逐参数串行 Newton-Schulz 严重受限于 Kernel Launch 开销的瓶颈，美团团队将同形状参数堆叠为 `(B, M, N)` 批量张量整组并行迭代，使 Kernel Launch 收敛至数十次，NS 阶段加速 241%，端到端训练吞吐提升 19%。

## 意义

Muon 在 LLM 与大规模工业推荐模型中的双重成功验证了：优化器不仅局限于坐标轴维度的学习率自适应，通过矩阵流形层面的正交化几何约束，能够大幅改善超深层网络的条件数与梯度流动性。

## 相关来源

- [[从DeepSeek-V3到Kimi_K2_八种现代LLM架构大比较]]
- [[2025年七大顶流大模型架构]]
- [[wiki/sources/MTFM_美团统一推荐基座大模型在外卖多业务场景的落地实践.md|MTFM：美团统一推荐基座大模型在外卖多业务场景的落地实践]]
- [[wiki/sources/2026-11-02_12-optimizers-for-training-neural-networks_1a19e2c67284daff.md|12 optimizers for training neural networks]]

## 关联实体

- [[实体_Kimi_K2]] — 首次采用该优化器的开源大模型
- [[entities/实体_MTFM]] — 在推荐基座深层网络中成功落地的工业模型
- [[实体_Adam优化器]] — 对比：AdamW 是此前大模型标准优化器