---
type: concept
tags:
- LLM/training/RL
summary: GRPO（Group Relative Policy Optimization，组相对策略优化）是 DeepSeek 提出的强化学习算法，被混元
  TurboS 等模型用于后训练阶段。
sources:
- wiki/sources/375篇文献_推理大模型后训练技术综述.md
- wiki/sources/DeepSeek-R1工作原理.md
- wiki/sources/GPT5通用验证器与RL探索.md
- wiki/sources/LLM后训练技术全景解读.md
- wiki/sources/R1复现认知与误区.md
- wiki/sources/后训练认知_SFT_vs_RL_记忆与遗忘机制.md
- wiki/sources/强化学习入门指南_RLHF到GRPO.md
- wiki/sources/腾讯混元TurboS技术报告.md
- wiki/sources/自适应快慢思考推理模型.md
- wiki/sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md
- "wiki/sources/RSI，先会verify的模型先享受.md"
- "wiki/sources/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md"
updated: '2026-11-29'
aliases:
- GRPO
- Group Relative Policy Optimization
- 群组相对策略优化
- 概念_GRPO强化学习
- Dr. GRPO
- DAPO
- GSPO
- CISPO
- SAPO
- GMPO
- RLOO
- REINFORCE++
- ReMax
---

# 概念_GRPO_群组相对策略优化

GRPO（Group Relative Policy Optimization，组相对策略优化）是 DeepSeek 提出的强化学习算法，被混元 TurboS 等模型用于后训练阶段。

## 核心思想

- 对同一提示采样一组响应（group），计算组内相对优势（advantage）：例如同组 4 条回答奖励为 `1, 0, 0, 0`，组平均值为 `0.25`，减去组均值后通过测试的回答得 `+0.75`、失败回答各得 `-0.25`，原始公式再除以**组内标准差（Reward spread）**进行缩放。
- 避免 PPO 需要独立 Critic 网络的开销，直接用组内奖励差值估计优势；但若组内所有回答奖励完全相同（全 0 或全 1），该组便无法提供任何相对差异供模型学习。

## 混元 TurboS 的两阶段 GRPO

### 阶段一：推理 GRPO
- 目标领域：逻辑、代码、数学、科学
- 数据配比：代码:数学:逻辑&科学 = 2:2:1，共 30 万训练样本
- 较小 KL 散度约束，鼓励更广泛探索

### 阶段二：通用 GRPO
- 扩展到通用任务，保留 10% 阶段一推理数据
- 增大 KL 散度惩罚系数，缓解灾难性遗忘

## 实现细节

- **Token 级 GRPO 损失**：在 Token 级别重新制定，提高 KL 稳定性
- **提示过滤**：过滤掉模型总是成功或总是失败的极端案例，保留"不稳定"的提示作为对抗样本
- **采样温度**：设为 1.0（较低温度导致熵快速衰减，阻碍探索）
- **组奖励调整**：对每个提示的响应组内重新缩放奖励，确保不良响应获得负优势、良好响应获得正优势

## DeepSeek-R1 中的 GRPO

- DeepSeek 使用 GRPO 训练 DeepSeek-R1-Zero，从基础模型直接 RL，无 SFT
- 奖励来源：基于规则（准确性奖励 + 格式奖励），不用神经网络奖励模型
- 优势：相比 PPO 省去 Critic 模型，降低维护成本；长 CoT 场景下尤为关键

## 免 Critic 策略优化与 GRPO 演进家族对比

围绕免 Critic 基线构造、优势归一化范围以及重要性采样比率（Importance Ratios，如 Token 概率从 `0.1` 变为 `0.2` 时比率为 `2`）的截断/门控/聚合方式，GRPO 衍生出丰富的策略优化谱系（详见 [[2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]]）：

| 方法 | 核心机制与相对 GRPO 的演进 | 解决的痛点与权衡 |
| :--- | :--- | :--- |
| **RLOO** | 留一均值基线：每条回答与同 Prompt **剔除自身后的其余回答均值**比较 | 免 Critic 提供无偏局部基线，但需多采样算力 |
| **ReMax** | 额外生成一条**贪婪解码（Greedy Decoding）**回答，将其奖励作为基线 | 免 Critic 的确定性基线，代价是额外一次贪婪生成 |
| **REINFORCE++** | 在**全局训练 Batch**（而非单 Prompt 小组）上归一化优势，结合免 Critic 的 PPO 式截断 | 解耦基线对比与归一化范围，跨批次梯度幅度更一致 |
| **Dr. GRPO** | **移除组内标准差缩放**，并用**固定归一化因子**替代“除以每条回复自身长度” | 消除 GRPO 因组得分分布差异与回复长度不同引入的更新偏差 |
| **DAPO** | **动态采样过滤全同奖励组** + 双向非对称截断阈值 + Token 级损失聚合 + 超长回复处理 | 确保更新 Batch 均具学习对比度，但被过滤样本仍消耗采样算力 |
| **LitePPO** | 组内减去平均奖励（局部比较）+ 除以**全局 Batch 标准差**（全局尺度）+ Token 级损失聚合 | 兼具组内局部相对对比与全局一致缩放尺度 |
| **GSPO** | 将单条回复内各 Token 概率比合并为**单一长度归一化序列比率**，并施加**序列级截断** | 整条回复共享更新控制决策，避免逐 Token 独立截断的不一致 |
| **CISPO** | **仅截断重要性采样权重并在求导时视为固定常数（Stop-gradient）**，梯度仍经 Token log-prob 回传 | 保留传统硬截断目标下会被抹零抑制的边缘 Token 学习贡献 |
| **SAPO** | 用带**温度参数调节的平滑门控（Smooth Gate）**替代硬截断，渐进衰减高度 Off-Policy Token | 平滑抑制不稳定更新，同时保留离策略数据的有用学习信号 |
| **GMPO** | 对跨 Token 重要性采样比率采用**几何均值聚合（Geometric-mean aggregation）** | 显著降低更新对少数极端离群概率比（Outlying ratios）的敏感度 |

## GRPO vs PPO 对比

| 维度 | PPO | GRPO |
|------|-----|------|
| 价值模型 | 需要（与 actor 同规模）| 无，用组内采样统计替代 |
| 奖励模型 | 需要神经网络奖励模型 | 自定义规则函数即可 |
| 显存开销 | 高 | 低 |
| 适用场景 | 通用 RLHF | 推理模型、RLVR |

## 相关来源

- [[腾讯混元TurboS技术报告]]
- [[DeepSeek-R1工作原理]]
- [[强化学习入门指南_RLHF到GRPO]]
- [[2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]]

## 关联概念

- [[概念_自适应快慢思考]] — GRPO 的应用之一
- [[概念_RLVR_可验证奖励强化学习]] — 可自动验证奖励的 RL
- [[概念_PPO_近端策略优化]] — GRPO 的前身
- [[实体_腾讯混元TurboS]] — 应用模型
- [[实体_DeepSeek-R1]] — GRPO 的代表性应用