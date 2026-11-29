---
type: concept
tags:
- LLM/training/RL
summary: PPO（Proximal Policy Optimization）是 OpenAI 提出的强化学习算法，是 RLHF 的核心实现方式，也是 GRPO
  的前身。
sources:
- wiki/sources/375篇文献_推理大模型后训练技术综述.md
- wiki/sources/LLM后训练技术全景解读.md
- wiki/sources/强化学习入门指南_RLHF到GRPO.md
- wiki/sources/自适应快慢思考推理模型.md
- wiki/sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md
updated: '2026-11-29'
aliases:
- PPO
- Proximal Policy Optimization
- 近端策略优化
- 概念_PPO近端策略优化
- VAPO
- VinePPO
- LitePPO
---

# 概念：PPO 近端策略优化

PPO（Proximal Policy Optimization）是 OpenAI 提出的强化学习算法，是 RLHF 的核心实现方式，也是 GRPO 的前身。

## 核心思想

- 通过 clip 操作（Clipped Objective）限制策略更新幅度，抑制过大的概率突变，避免训练不稳定
- 训练一个**价值网络（Critic）**预测从完整回复或部分回复（Partial response）中预期的总奖励作为参考**基线（Baseline）**：例如 Critic 预测期望奖励为 `0.4`，实际结果获得 `1`，则差值 `+0.6` 即为指导学习的**优势（Advantage）**
- 同时维护三个模型：生成策略（当前训练模型）+ 参考策略（原始模型）+ 价值模型（平均奖励估算器）
- 还需要独立的奖励模型或验证器评估当前环境奖励

## PPO 组成

| 组件 | 作用 |
|------|------|
| 生成策略（actor） | 当前被训练的 LLM |
| 参考策略（ref） | 原始模型，计算 KL 散度 |
| 价值模型（critic） | 与 actor 同规模，估算平均奖励与评判中间决策 |
| 奖励模型 / 验证器 | 评估 response 质量 |

## 局限性

- 需要维护多个与 actor 同规模的模型，训练独立 Critic 显著增加显存（Memory）和算力（Compute）开销
- 长 CoT 场景（上万 token 回复）下价值估计容易失准、奖励稀疏且稳定性挑战更大
- 额外维护 critic_model 对训练框架稳定性要求高

## 与 GRPO 的关系及 PPO 衍生变体谱系

- **与 GRPO 的关系**：[[概念_GRPO_群组相对策略优化|GRPO]] 移除价值模型和神经网络奖励模型，用同 Prompt 组内采样统计替代 Critic 基线，显著降低显存开销；算法层面 PPO/GRPO/PRIME 均可涌现长 CoT 能力。
- **PPO 核心衍生变体对比**（详见 [[2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]]）：
  - **LitePPO（组内均值对比 + 全局 Batch 标准差缩放）**：免除 Critic，在每个 Prompt 的回复组内减去组平均奖励提供局部比较，同时使用**全局训练 Batch 的奖励标准差**提供统一缩放尺度，并在 Token 级别聚合损失。
  - **VAPO（面向长推理的 Critic 增强路线）**：不移除 Critic，而是保留并改进 Critic 在长推理链中的使用方式，专门攻克长思维链中的价值估计不准、回复长度差异与多步稀疏奖励难题。
  - **VinePPO（蒙特卡洛树状续写分支采样）**：不依赖学习的价值网络（Critic），而是从中间推理状态生成多条续写分支（Continuations）并由验证器打分，用分支采样结果直接估计中间状态价值以实现细粒度信用分配（Credit Assignment），代价是额外的 Rollout 采样算力开销。

## 关联

- [[概念_GRPO_群组相对策略优化]] — GRPO 是 PPO 的改进
- [[概念_RLVR_可验证奖励强化学习]] — 可验证奖励的 RL
- [[强化学习入门指南_RLHF到GRPO]]
- [[2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]]