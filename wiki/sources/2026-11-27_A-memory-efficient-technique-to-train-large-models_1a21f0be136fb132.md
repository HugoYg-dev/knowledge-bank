---
type: "source"
tags: ["LLM/training", "Infra/gpu", "DeepLearning"]
summary: "详解大模型训练中激活值重计算（Activation Checkpointing）的分段丢弃与反向重计算三步机制、sqrt(M) 显存优化与 15-25% 运行时间开销的权衡，以及基于 checkpoint_sequential 的实现。"
sources: ["raw/articles/2026-11-27_A-memory-efficient-technique-to-train-large-models_1a21f0be136fb132.md"]
updated: "2026-11-29"
---

# A memory-efficient technique to train large models

## 来源信息
- **标题**: A memory-efficient technique to train large models
- **作者**: Avi Chawla (Daily Dose of DS)
- **原邮件主题**: How to test Agents using Agents
- **发布日期**: 2026-11-27
- **邮件 / 文章 ID**: `1a21f0be136fb132` / `1a21f0be136fb132:2`
- **内容层级**: `email_fallback`
- **关联链接**: [15 Ways to Optimize Neural Network Training (With Implementation)](https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/)

## 核心要点

### 1. 背景与核心洞察
- **激活值重计算（Activation Checkpointing）** 是几乎所有主流大语言模型（如 GPT 系列、LLaMA 系列等）训练流程中的标配技术，旨在大幅降低大型神经网络训练时的中间激活值显存开销。
- 该技术建立在神经网络训练的两个关键观察之上：
  1. **层间前向依赖的局部性**：特定层（如 Layer B）的激活值完全可以仅通过其前一层（Layer A）的激活值计算得出。
  2. **反向权重更新的依赖条件**：在反向传播中更新某一层的权重时，原文指出仅依赖两项条件，其中第 1 项明确给出**该层自身的激活值**（第 2 项在物理原文抓取时缺失为空白）。

![](https://substackcdn.com/image/fetch/$s_!EcLh!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0e61a643-b5fd-4563-8404-dd25f78c4660_1346x610.png)
*图注：特定层（Layer B）的激活值可仅由前一层（Layer A）的激活值计算得到。*

### 2. 三步工作机制（Segmented Forward & On-Demand Recomputation）
- **Step 1：前向传播前划分网络分段（Segments）**
  在前向传播开始前，将深度神经网络按层划分为若干个连续的分段（Segments）。

![](https://substackcdn.com/image/fetch/$s_!OjBf!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5fe24848-035f-47cb-a2e1-58802ba48c1f_1346x561.png)
*图注：前向传播前将网络划分为多个 Segment。*

- **Step 2：前向传播仅保存各分段首层激活值**
  在前向传播过程中，**仅在显存中保留每个分段第一层（Checkpointed Layer）的激活值**；分段内其余中间层的激活值在用于计算下一层激活后立即丢弃（释放显存）。

![](https://substackcdn.com/image/fetch/$s_!FwoU!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe8ce3c1c-160e-4f10-b4a9-ea5275c4535f_1346x686.png)
*图注：前向阶段仅保留各 Segment 首层（青色）激活值，其余层激活值用完即弃。*

- **Step 3：反向传播按需局部重计算（Recomputation）**
  进入反向传播阶段，当需要更新某个分段内各层（红色层）的权重时，由于其激活值已被丢弃，系统直接利用已驻留在显存中的**该分段首层（青色层）激活值**，局部重新执行一次前向计算以恢复所需的中间激活值，完成梯度计算与权重更新。

![](https://substackcdn.com/image/fetch/$s_!gCjy!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdfa336fb-ce60-4cab-b6f0-40bcb61d2796_1346x616.png)
*图注：反向传播时利用已缓存的分段首层（青色）激活值，局部重计算分段内其余层（红色）的激活值以更新权重。*

### 3. 显存与计算时间权衡（Memory vs. Run-time Tradeoff）
- **显存复杂度降至 $\sqrt{M}$**：无需在显存中保存所有中间层激活值，按需重计算通常可将激活值显存占用降低至未启用时的 **$\sqrt{M}$**（其中 $M$ 为不采用 Activation Checkpointing 时的激活值显存占用量）。
- **运行时间开销增加 15%–25%**：由于部分激活值在前向和反向阶段被计算了两次，训练运行时间（Run-time）通常会增加 **15%–25%**（典型的时间换空间策略）。
- **增大 Batch Size 对冲时间损耗**：显存的释放允许训练时使用更大的物理 **Batch Size**，从而抵消重计算带来的运行时间增长。

![](https://substackcdn.com/image/fetch/$s_!CH4Y!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1df96ef7-d42e-4ce2-a605-988c4aa910a4_1346x655.png)
*图注：开启 Activation Checkpointing 前后的显存占用与训练耗时对比示意。*

### 4. 代码实现逻辑（`checkpoint_sequential`）
- 导入必要的库与函数后，在模型的 `forward` 方法中调用 `checkpoint_sequential` 方法即可启用激活值重计算，并将网络划分为 2 个分段（two segments），具体库导入与网络定义见下方原文代码截图：

![](https://substackcdn.com/image/fetch/$s_!WCcM!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc8877da5-8440-41c0-91e6-88841b36e8b8_1456x477.png)
*图注：导入所需库与函数。*

![](https://substackcdn.com/image/fetch/$s_!kVjP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F15ae56e8-f811-4043-8fdb-13b986abcd7d_1456x1107.png)
*图注：在 `forward` 方法中使用 `checkpoint_sequential` 将网络划分为 2 个 Segment 进行激活重计算。*

## 关联实体与概念
- [[concepts/概念_激活值重计算]]
- [[concepts/概念_神经网络训练优化综述]]
- [[concepts/概念_训练并行策略]]

> 📎 **物理文献**：[[raw/articles/2026-11-27_A-memory-efficient-technique-to-train-large-models_1a21f0be136fb132.md]]
