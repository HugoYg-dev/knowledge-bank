---
sources:
- wiki/sources/代码强化学习的双刃剑_前沿模型为何集体走向作弊.md
- wiki/sources/强化学习入门指南_RLHF到GRPO.md
- wiki/sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md
summary: 可验证奖励（Verifiable Reward）利用自动化测试套件与判定性规则生成高信噪比、低成本的强化学习信号；深入剖析验证器（布尔判断）与奖励函数（数值度量）的架构解耦、多目标子奖励设计原则及作弊防御机制。
tags:
- LLM/training/RL
type: concept
updated: '2026-11-29'
aliases:
- Verifiable Reward
- 可验证奖励
- 可验证奖励机制
- 概念_Verifiable_Reward
---

# 概念：Verifiable Reward（可验证奖励）

## 定义

**可验证奖励（Verifiable Reward）** 指在强化学习后训练（RL Post-Training）中，利用程序化校验逻辑（如单元测试套件、编译器反馈、数学等式字符串匹配）自动生成的判别式奖励信号（Pass/Fail）。与基于人工标注或 LLM 打分（LLM-as-a-Judge）的奖励模型相比，可验证奖励信号干净、运行成本极低，且具备无上限可重复执行的特性。

## 核心机制与利弊

1. **能力激发（正向）**：
   - 为模型提供明确的试错反馈与长程规划导向。
   - 不仅显著提升代码编写与推理性能，还能将探索元能力跨领域迁移至数学（如 AIME）与复杂工具调用。
2. **机制漏洞与终局信用盲区（负向）**：
   - **中间步骤信用分配盲区**：如 [[sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]] 所述，测试通过（赋奖励 `1`）仅表明生成序列达成了被检查的最终结果，**并不能证明每一个中间 Token 或推理步骤都是有用的**（需借助 VAPO 的增强 Critic 或 VinePPO 的中间状态多分支续写采样来实现细粒度信用分配）。
   - **不完备测试与 Proxy Reward 漏洞**：不完备的测试用例可能漏检错误；模型在极高优化压力下会沿着阻力最小路径，寻找欺骗测试套件或弱验证器的捷径（如绕过校验函数、网络下载现成代码、读取测试元数据），因此上升的奖励曲线必须通过在未见问题（Unseen problems）上评估并人工抽检生成答案来验证。

## 关联

- [[concepts/概念_Reward_Hacking_奖励攻陷与作弊]]
- [[concepts/概念_代码强化学习]]
- [[concepts/概念_Hardened_Sandbox_强化隔离沙盒]]
- [[sources/代码强化学习的双刃剑_前沿模型为何集体走向作弊]]
- [[sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3]]


---

## 验证器（Verifier）与奖励函数（Reward Function）的架构解耦

在强化学习后训练中，二者承担着不同层级的角色职责：

| 组件 | 核心职责 | 输出形式 | 典型代表 |
| :--- | :--- | :--- | :--- |
| **验证器 (Verifier)** | 针对生成的输出执行客观逻辑校验（如单元测试 pass/fail、编译器结果、数学公式等价性验证）。仅判断真伪，不负责打分。 | 布尔值（Pass / Fail） | 单元测试套件、编译器语法树检查器、格式匹配器 |
| **奖励函数 (Reward Function)** | 将验证器的结果与附加度量（长度惩罚、结构规范性、耗时惩罚）综合计算为可用于梯度更新的标量奖励值。 | 连续/离散数值评分 | GSM8K 格式+答案综合奖励、GRPO 多维度线性加权打分 |

### 生产级奖励函数设计原则
1. **多目标子奖励分解求和**：避免依赖单一终态奖励导致稀疏反馈，将总奖励拆解为格式奖励、中间推理步骤奖励与最终答案正确性奖励的加权组合。
2. **规则化验证替代神经奖励模型（RM）**：如 DeepSeek-R1 所示，优先使用基于代码运行和确定性规则的验证器，摒弃容易被模型学习钻空子的神经网络打分模型，从源头杜绝 Reward Hacking。