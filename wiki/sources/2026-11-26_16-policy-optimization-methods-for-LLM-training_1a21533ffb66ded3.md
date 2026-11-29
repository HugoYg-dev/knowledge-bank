---
type: "source"
tags:
  - "LLM/training/RL"
  - "LLM/training/post-train"
summary: "Daily Dose of DS 系统拆解大语言模型（LLM）强化学习后训练中的 16 种策略优化方法（REINFORCE、PPO、RLOO、REINFORCE++、GRPO、Dr. GRPO、DAPO、GSPO、CISPO、SAPO、ReMax、OPO、GMPO、LitePPO、VAPO、VinePPO）：围绕基线对比（Baseline）、优势归一化范围（Group vs Batch）、重要性采样比率截断/门控/聚合（序列级 GSPO、权重停梯度 CISPO、平滑门控 SAPO、几何均值 GMPO）以及长推理轨迹中间步骤信用分配（Critic 增强 VAPO vs 树状续写采样 VinePPO）四大核心维度对比其机制与算力权衡。"
sources:
  - "raw/articles/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md"
updated: "2026-11-29"
---

# 16 policy optimization methods for LLM training

## 来源信息
- **标题**：16 policy optimization methods for LLM training
- **来源**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **原邮件主题**：16 Policy Optimization Methods for LLM Training（文章序号 `1a21533ffb66ded3:2`）
- **发布日期**：2026-11-26
- **内容层级**：`email_fallback`
- **关联课程链接**：[Daily Dose of DS - 13-part RL Course](https://www.dailydoseofds.com/rl-course-part-1/)

---

## 核心要点

### 1. LLM 强化学习训练底座：轨迹（Trajectory）、验证器（Verifier）与策略优化三核心问题
以训练 LLM 编写 Python 函数（[[concepts/概念_代码强化学习|代码强化学习]]）为例，模型接收问题并每次选择一个 Token 生成解答：
- **轨迹（Trajectory）**：生成的完整序列称为轨迹。对于纯文本任务，轨迹即生成的回复；对于智能体（Agent），轨迹还可包含工具调用（Tool Calls）、工具返回结果（Tool Results）以及后续动作。
- **验证器与奖励（Verifier & Reward）**：[[concepts/概念_Verifiable_Reward_可验证奖励机制|验证器（Verifier）]]评估执行结果并将其转化为奖励（[[concepts/概念_RLVR_可验证奖励强化学习|RLVR]]）——例如运行测试套件，通过测试赋 `1`，失败赋 `0`。
- **结果奖励的局限性**：通过测试仅表明生成序列达成了被检查的最终结果，**并不能证明每一个中间 Token 或推理步骤都是有用的**；此外，不完备的测试用例也可能漏检错误（易诱发 [[concepts/概念_Reward_Hacking_奖励攻陷与作弊|Reward Hacking]]）。
- **策略（Policy）与策略优化的三大分野**：模型选择各个 Token 的概率分布称为其**策略（Policy）**。强化学习利用带分数的轨迹调整模型内部权重，使关联更好结果的决策更可能出现。下文 16 种策略优化方法的核心差异集中在三个维度：
  1. **得分与什么基准进行比较**（What a score is compared against —— 基线 Baseline 构造）；
  2. **每条轨迹对训练的影响强度如何缩放与控制**（How strongly each trajectory affects training —— 归一化范围、重要性采样比率截断/门控与聚合）；
  3. **信用如何分配至单个中间决策**（How credit reaches individual decisions —— Token 级/序列级损失聚合与中间状态价值估计）。

![](https://substackcdn.com/image/fetch/$s_!ZcWj!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F07a175c5-cf3b-459e-9e2b-8294c6da3c30_2528x1226.jpeg)
> 图 1：LLM 强化学习基本闭环——策略模型逐 Token 生成轨迹，验证器（如代码测试）评估结果并输出 1/0 奖励信号

![](https://substackcdn.com/image/fetch/$s_!0mU3!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdff311b7-dbce-408f-b390-59a673419fe0_1600x1335.png)
> 图 2：LLM 训练中的 16 种策略优化方法全景对比图

---

### 2. 基础策略梯度与基线（Baseline）构造演进（REINFORCE / PPO / RLOO / ReMax / OPO）

#### ① REINFORCE
- **核心机制**：直接使用轨迹获得的奖励来缩放（Scale）该轨迹对学习更新的贡献。在“通过/失败（1/0）”示例中，成功的回答提供正向信号，鼓励其采样到的 Token 选择。
- **零奖励的物理含义**：在这一简单设置下，奖励为 `0` 仅意味着**不提供直接的奖励加权推动（No direct reward-weighted push），并不自动意味着模型受到负向惩罚（Negative penalty）**。
- **回报（Return）与噪声挑战**：当一条轨迹累积多个奖励时，其总和称为**回报（Return）**。不同采样轨迹之间的波动（Variation）会使这一学习信号充满噪声。

![](https://substackcdn.com/image/fetch/$s_!MXBx!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fae6bc958-9ad8-44b9-9048-d39e6e5f0fc7_2528x1304.jpeg)
> 图 3：REINFORCE 直接用轨迹奖励缩放梯度贡献（奖励为 0 时无直接加权推动而非自动负向惩罚）

#### ② [[concepts/概念_PPO_近端策略优化|PPO]]（Proximal Policy Optimization）
- **Critic 基线与优势（Advantage）**：PPO 训练一个**价值网络（Critic）**来预测从完整回复或部分回复（Partial response）中预期的总奖励。这一预测值为实际观测结果提供了参考点，即**基线（Baseline）**。
  - **数值示例**：若 Critic 预测期望奖励为 `0.4`，而实际结果获得奖励 `1`，则该结果比预期好 `0.6`（$1 - 0.4 = 0.6$）——这一差值即为用于指导学习的**优势（Advantage）**。
- **截断目标与工程代价**：PPO 同时使用**截断目标函数（Clipped Objective）**来抑制过大的概率突变。Critic 有助于评判中间决策，但训练独立 Critic 会显著增加显存（Memory）与算力（Compute）开销。

![](https://substackcdn.com/image/fetch/$s_!LYEP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3114d022-52f3-45bd-8389-59057feb9448_2528x1696.jpeg)
> 图 4：PPO 通过训练 Critic 预测基线（如预测 0.4、实得 1，优势为 +0.6）并配合 Clipped Objective 稳定更新

#### ③ RLOO（REINFORCE Leave-One-Out）
- **留一均值基线（无需 Critic）**：RLOO 不训练 Critic，而是针对**同一个 Prompt 生成多个回答**并分别打分，从同 Prompt 的其他回答中获取基线。
- **计算逻辑**：每个回答与**除自身之外其余所有回答的平均奖励（Average reward of the others, excluding itself）**进行比较。因此，若某个通过测试的回答其同组其余同伴全部失败，该回答得分将显著高于其基线。
- **权衡**：比较严格限定在特定 Prompt 内部。移除 Critic 节省了显存与训练资源，但为同一 Prompt 生成多条回答仍需消耗推理采样算力。

![](https://substackcdn.com/image/fetch/$s_!D_HI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe4f2a076-98fa-4204-854f-9742c66718dc_2528x1696.jpeg)
> 图 5：RLOO 针对同一 Prompt 采样多条回答，以剔除自身后的其余回答均值作为免 Critic 基线

#### ④ ReMax
- **贪婪解码基线（Greedy Decoding Baseline）**：ReMax 使用**[[concepts/概念_LLM文本生成解码策略|贪婪解码（Greedy Decoding）]]**（在每个位置选择概率最高的下一个 Token）额外生成一条回答。
- **计算逻辑**：验证器对该贪婪回答打分，并将其奖励直接作为基线（Baseline）。训练时，将随机采样回答（Sampled answer）的奖励与该贪婪回答的奖励进行比较。
- **权衡**：无需学习 Critic 即可提供对比基准；代价是需要额外执行一次生成（Extra generation）来产出贪婪回答。

![](https://substackcdn.com/image/fetch/$s_!zDHK!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F01cdb163-6607-4a23-87f4-92e8053d2f67_2528x1696.jpeg)
> 图 6：ReMax 额外生成一条贪婪解码（Greedy Decoding）回答，将其奖励作为采样回答的对比基线

#### ⑤ OPO（On-Policy Policy Optimization）
- **纯同策略采样（On-Policy Training）**：OPO 坚持使用**当前正在更新的策略实时生成的新鲜轨迹（Fresh trajectories）**，即数据完全来自模型当前的行为分布。
- **方差缩减基线與权衡**：将同策略采样与专为减小梯度估计方差而设计的奖励基线相结合，为每个观测奖励提供对比点。保持采样与更新紧密对齐减少了二者之间的分布失配（Mismatch），但同时也限制了对旧生成数据的重复利用（Data reuse）。

![](https://substackcdn.com/image/fetch/$s_!7EgI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe0850554-89ba-46e2-9281-97f282f04f00_2528x1696.jpeg)
> 图 7：OPO 使用当前策略生成的同策略新鲜轨迹配合低方差奖励基线，消除分布失配但限制了旧数据复用

---

### 3. 组相对比较、优势归一化范围与动态采样（REINFORCE++ / GRPO / Dr. GRPO / DAPO / LitePPO）

#### ⑥ REINFORCE++
- **全局批次归一化（Global Batch Normalization）**：REINFORCE++ 在**全局训练批次（Global training batch）**范围内对优势（Advantages）进行归一化，使学习信号的幅度更加一致。
- **与单组归一化的核心区别**：其缩放统计量（Scaling statistics）来自更宽广的全局 Batch，而非针对单个 Prompt 的每个小回答组分别独立缩放。
- **免 Critic 稳定化**：它同样引入了类似 PPO 的截断（PPO-style clipping）等稳定化技术而无需学习 Critic。这表明**“对比基线的选择（Comparison baseline）”与“归一化范围（Normalization scope）”是两个彼此独立的架构决策**。

![](https://substackcdn.com/image/fetch/$s_!VoiQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0a95d61f-b4d3-4a88-80d6-c90411700d01_2528x1696.jpeg)
> 图 8：REINFORCE++ 在全局训练 Batch（而非单 Prompt 小组）上归一化优势，并结合免 Critic 的 PPO 式截断

#### ⑦ [[concepts/概念_GRPO_群组相对策略优化|GRPO]]（Group Relative Policy Optimization）
- **组均值对比（无需 Critic）**：GRPO 为每个 Prompt 生成多条回答，并将其奖励与**该组（包含自身）的平均奖励**进行比较，省去了独立的 Critic 网络。
- **数值示例**：假设同组 4 条回答的奖励分别为 `1, 0, 0, 0`，则组平均值为 `0.25`。在进一步缩放前，减去组均值后，通过测试的回答获得 **`+0.75`**，而每条失败回答获得 **`-0.25`**。
- **组标准差缩放与全同退化**：原始 GRPO 公式将这些差值除以**组内标准差（Group's standard deviation，衡量奖励离散度/Reward spread）**。如果组内所有回答的奖励完全相同（如全 0 或全 1），该组便无法提供任何可供学习的相对差异。

![](https://substackcdn.com/image/fetch/$s_!ONqc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6306a59d-5860-49dc-9fba-2df3da93dff2_2528x1696.jpeg)
> 图 9：GRPO 组内相对比较——奖励 [1, 0, 0, 0] 减去均值 0.25 得 [+0.75, -0.25, -0.25, -0.25]，再除以组内标准差

#### ⑧ Dr. GRPO
- **消除标准差与长度归一化偏差**：GRPO 的缩放选择会改变不同样本对学习的影响权重——除以组内奖励标准差会导致具有不同得分分布模式的组获得不同的更新尺度。
- **两项核心修正**：
  1. **移除标准差缩放（Removes standard-deviation scaling）**；
  2. **将“除以每条回复自身的长度（Division by each response's own length）”替换为“固定归一化因子（Fixed normalization factor）”**。
- **设计意图**：消除上述计算引入的难度偏差与长度偏差（改变既有奖励影响学习更新的方式，而非引入新的验证器或奖励函数）。

![](https://substackcdn.com/image/fetch/$s_!i96A!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F37adc2e8-b52d-4b73-883e-22e2af04cc38_2528x1696.jpeg)
> 图 10：Dr. GRPO 移除组标准差缩放，并用固定归一化因子替代按单条回复自身长度求平均，消除更新尺度与长度偏见

#### ⑨ DAPO（Decoupled Clip and Dynamic sAmpling Policy Optimization）
- **动态采样过滤（Dynamic Sampling）**：DAPO 利用动态采样**过滤掉组内所有回答获得相同奖励（如全对或全错）的样本组**，仅保留存在奖励对比（Contrast）从而可供模型学习的组。
- **三大训练机制组合**：
  1. **双向非对称截断阈值（Different clipping thresholds in the two directions，即 Clip-Higher 解耦上下界）**；
  2. **Token 级损失聚合（Token-level loss aggregation，决定各个 Token 的贡献如何合并进训练损失）**；
  3. **超长回复专门处理（Handling of overlong responses）**。
- **算力成本核算**：被过滤掉的回答在生成阶段同样消耗了推理算力。凑齐一个更有效的更新 Batch 往往需要更多的采样次数，因此在算法对比中必须同时计入采样与更新两项开支。

![](https://substackcdn.com/image/fetch/$s_!AnpX!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F54164e16-7c99-4e01-9460-09968d9594fd_2528x1696.jpeg)
> 图 11：DAPO 动态过滤无对比度的全同奖励组，并结合双向异构截断阈值、Token 级损失聚合与超长回复处理

#### ⑩ LitePPO
- **组内减均值 + 全局除以 Batch 标准差**：
  - **局部对比（Local comparison）**：在每个 Prompt 的回复组内减去组平均奖励；
  - **全局缩放（Global scaling）**：使用更宽广的**全局训练 Batch 的奖励标准差**进行缩放；
  - **损失聚合**：同样在 **Token 级别（Token level）**聚合损失贡献。
- **架构启示**：“组（Group）提供对比基线，而批次（Batch）提供缩放尺度”——这清晰展示了为何两个使用完全相同原始奖励的方法，依然会对训练样本赋予截然不同的更新权重。

![](https://substackcdn.com/image/fetch/$s_!RJLa!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcec97877-91b9-44d1-b72b-4cb36d82a4c2_2528x1696.jpeg)
> 图 12：LitePPO 用组内均值提供局部比较、用全局 Batch 标准差提供统一缩放尺度，并执行 Token 级损失聚合

---

### 4. 重要性采样比率（Importance Ratios）控制：序列级截断、权重停梯度、平滑门控与几何均值（GSPO / CISPO / SAPO / GMPO）

在策略更新后，新模型会对旧轨迹中的 Token 赋予不同的概率。例如，**若某个 Token 的生成概率从 `0.1` 变为 `0.2`，其新旧概率比（Current-to-old probability ratio / Importance ratio）即为 `2`**。重要性采样比率用于衡量当前策略与采样数据策略之间的差异，以下四种方法从不同角度改进了对该比率的控制：

#### ⑪ GSPO（Group Sequence Policy Optimization）
- **序列级长度归一化比率与序列级截断**：GSPO 将整条回复内各 Token 的新旧概率比较合并为**每条回复单一的长度归一化比率（One length-normalized ratio per response）**，随后施加**序列级截断（Sequence-level clipping）**。
- **与 Token 级截断的区别**：整条回复共享同一个更新控制决策（Shared update-control decision），而非让每个 Token 各自独立截断比率。

![](https://substackcdn.com/image/fetch/$s_!o-Eo!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4196397c-8ac4-420f-b64a-f4dd66ccc650_2528x1696.jpeg)
> 图 13：GSPO 将各 Token 概率比（如 0.1→0.2 比率为 2）合并为单条回复的长度归一化比率，并执行序列级统一截断

#### ⑫ CISPO（Clipped Importance Sampling Policy Optimization）
- **截断重要性采样权重并停止梯度**：CISPO 截断的是用于缩放学习贡献的**重要性采样权重（Importance-sampling weights）**——这些权重仅作为数值因子（Numerical factors），与被训练的模型内部参数区分开。
- **保留边缘 Token 梯度信号**：在梯度计算期间，CISPO **将截断后的权重因子视为固定常数（Treats the clipped factors as fixed，即 stop-gradient）**，模型依然通过所生成 Token 选择的对数概率（Log-probabilities）进行反向传播学习。
- **核心优势**：这能够保留传统 PPO Clipped Objective 下一旦触发硬截断就会被彻底抹零抑制的学习贡献。二者的本质区别在于**“什么被截断、什么参与求导（What gets clipped and differentiated）”**，而非模型是否接收更新。

![](https://substackcdn.com/image/fetch/$s_!gFDZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fddbb0c9d-29b1-4658-b553-7b2867dfe54d_2528x1696.jpeg)
> 图 14：CISPO 仅对重要性采样权重执行截断并将其视为固定常数，允许梯度继续通过 Token 对数概率回传

#### ⑬ SAPO（Smooth / Soft-gated Policy Optimization）
- **平滑温度门控替代硬截断**：SAPO 用一个**平滑门控（Smooth gate）**取代硬截断（Hard clipping）来控制 Token 更新的影响力，并通过**温度参数（Temperature setting）**调节影响力随比率变化的陡峭程度。
- **渐进衰减离策略 Token**：对于概率偏离采样策略极远的**高度离策略（Highly off-policy）Token**，该方法会平滑、渐进地削减其贡献（Gradually reduces their contribution），从而在抑制不稳定更新的同时保留有用的学习信号。

![](https://substackcdn.com/image/fetch/$s_!l5nS!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd8b94526-6d91-4856-91fe-7fd285254d99_2528x1696.jpeg)
> 图 15：SAPO 用带温度调节的平滑门控（Smooth Gate）替代硬截断，对高度 Off-Policy 的 Token 渐进衰减权重

#### ⑭ GMPO（Geometric-Mean Policy Optimization）
- **几何均值聚合抑制极端离群比率**：少数极端的 Token 重要性比率可能会对一次参数更新施加过大的破坏性影响。GMPO 通过**几何均值聚合（Geometric-mean aggregation）**解决这一问题。
- **机制本质**：改变了跨 Token 贡献的组合方式，显著降低了对离群极端比率（Outlying ratios）的敏感度。与 GSPO 类似，它将“聚合方式（Aggregation）”作为更新设计的核心部分。

![](https://substackcdn.com/image/fetch/$s_!R8Nv!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08c5278d-9e86-4053-9301-7760faf00e4a_2528x1696.jpeg)
> 图 16：GMPO 采用几何均值（Geometric-Mean）聚合各 Token 的重要性比率，降低对少数极端离群比率的敏感度

---

### 5. 长推理链中间步骤信用分配（Credit Assignment）：Critic 增强 vs 树状续写采样（VAPO / VinePPO）

最终的结果奖励无法指明一条长推理轨迹中究竟哪些中间步骤起了正面作用。针对这一**信用分配（Credit Assignment）**难题，演化出两条截然不同的路线：

#### ⑮ VAPO（Value-Augmented / Value-calibrated Policy Optimization）
- **保留并改进 Critic 的长推理路线**：与为了省成本而砍掉 Critic 的方法不同，VAPO **保留了 Critic 并改进训练使用它的方式**，专门针对长推理（Long reasoning）优化基于 Critic 的训练。
- **三大攻克痛点**：解决长思维链中的**价值估计不准（Inaccurate value estimates）**、**不同回复长度差异（Different response lengths）**以及**经过多步之后才到达的稀疏奖励（Sparse rewards）**。

![](https://substackcdn.com/image/fetch/$s_!zyrZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F41836e84-2c36-452e-997b-16d72c38d39b_2528x1696.jpeg)
> 图 17：VAPO 保留并增强 Critic 价值网络，解决长程推理中的价值估计失准、长度不一与稀疏奖励问题

#### ⑯ VinePPO
- **蒙特卡洛树状分支续写采样（免价值网络）**：VinePPO 不依赖学习的价值网络（Learned value network），而是通过**从某个中间推理状态生成多条续写分支（Generating several continuations from an intermediate reasoning state）**来估计该中间状态的价值。
- **直接证据与采样代价**：每条续写分支都会到达一个可被验证器打分的终局结果，这些结果共同提供了关于“从该早期状态出发预期能获得多少奖励”的直接统计证据，为中间决策的信用分配提供了更坚实的依据。代价是收集这些分支证据需要**额外的采样推演开销（Additional rollout work）**。

![](https://substackcdn.com/image/fetch/$s_!CFUg!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9462c0b9-5dc2-4dd2-95c3-d1d41046488d_2528x1696.jpeg)
> 图 18：VinePPO 从中间推理节点采样多条续写分支（Continuations）并打分，用采样统计替代 Critic 实现细粒度信用分配

---

### 6. 16 种 LLM 策略优化方法结构化总表与实战诊断铁律

| 序号 | 方法名称 | 是否需 Critic | 基线（Baseline）构造方式 | 缩放 / 截断 / 聚合 / 信用分配核心机制 | 主要工程权衡（Trade-off） |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | **REINFORCE** | 否 | 无基线（直接用轨迹奖励/Return） | 奖励直接缩放轨迹梯度；0 奖励无直接加权推动而非自动负惩罚 | 实现最简，但跨轨迹采样波动导致梯度信号噪声极大 |
| 2 | **[[concepts/概念_PPO_近端策略优化\|PPO]]** | **是** | Critic 预测期望总奖励（如预测 0.4，实得 1，优势 +0.6） | 优势指导学习 + Clipped Objective 抑制过大概率突变 | Critic 可辅助评估中间决策，但带来显著显存与算力开销 |
| 3 | **RLOO** | 否 | 同 Prompt 剔除自身后的其余回答平均奖励（Leave-One-Out） | 仅在单 Prompt 内部做留一相对比较 | 省去 Critic 显存，但同 Prompt 多采样增加生成算力 |
| 4 | **REINFORCE++** | 否 | 相对基线与归一化范围解耦 | **全局训练 Batch** 归一化优势 + 免 Critic 的 PPO 式截断 | 相比单组缩放具有更一致的全局梯度幅度 |
| 5 | **[[concepts/概念_GRPO_群组相对策略优化\|GRPO]]** | 否 | 同 Prompt 组内所有回答平均奖励（如 `[1,0,0,0]` 均值为 `0.25`） | 减组均值（得 `+0.75` 与 `-0.25`）并**除以组内标准差** | 省去 Critic；但组内全同无信号，且组标准差与长度归一化引入偏差 |
| 6 | **Dr. GRPO** | 否 | 同 Prompt 组内平均奖励 | **移除组标准差缩放** + 用**固定归一化因子**替代按单条回复自身长度相除 | 消除 GRPO 因不同得分分布与回复长度引入的更新权重偏差 |
| 7 | **DAPO** | 否 | 同 Prompt 组内平均奖励（经动态过滤） | **动态采样过滤全同奖励组** + 双向异构截断阈值 + Token 级损失聚合 + 超长回复处理 | 更新批次质量高，但被过滤样本仍消耗生成算力，总采样成本上升 |
| 8 | **GSPO** | 否 | 组内相对基线 | 将单条回复内各 Token 概率比合并为**单一长度归一化序列比率** + **序列级统一截断** | 整条回复共享更新控制决策，避免逐 Token 独立截断导致的不一致 |
| 9 | **CISPO** | 否 | 组内/相对基线 | **仅截断重要性采样权重并在求导时视为固定常数（Stop-gradient）**，梯度仍经 Token log-prob 回传 | 保留传统硬截断目标下会被彻底抹零抑制的学习贡献 |
| 10 | **SAPO** | 否 | 组内/相对基线 | 用带**温度参数调节的平滑门控（Smooth Gate）**替代硬截断，渐进衰减高度 Off-Policy Token | 平滑控制不稳定更新，同时保留边缘离策略数据的有用学习信号 |
| 11 | **ReMax** | 否 | 额外生成一条**贪婪解码（Greedy Decoding）**回答的验证器得分 | 随机采样回答奖励减去贪婪回答奖励 | 无需 Critic 即可获得高质量确定性基线，代价是每次需额外生成一条贪婪回复 |
| 12 | **OPO** | 否 | 低方差奖励基线 | 严格使用当前更新策略实时生成的**同策略（On-policy）新鲜轨迹** | 消除采样与更新策略的分布失配，但限制了旧生成数据的复用率 |
| 13 | **GMPO** | 否 | 组内/相对基线 | 对跨 Token 重要性采样比率采用**几何均值聚合（Geometric-mean aggregation）** | 大幅降低单次更新对少数极端离群概率比（Outlying ratios）的敏感度 |
| 14 | **LitePPO** | 否 | **组内平均奖励**（提供局部比较） | 除以**全局训练 Batch 奖励标准差**（提供全局尺度）+ Token 级损失聚合 | 融合组内局部对比与全局 Batch 稳定缩放尺度 |
| 15 | **VAPO** | **是** | 增强型 Critic 预测中间状态未来奖励 | 保留并改进 Critic，针对长推理修复价值估计不准、长度差异与稀疏奖励 | 长思维链中间步骤信用分配更准，但保留了 Critic 的训练维护成本 |
| 16 | **VinePPO** | 否 | 从中间推理状态采样多条**续写分支（Continuations）**的平均终局得分 | 用树状分支采样统计直接估计中间状态价值，指导细粒度信用分配 | 无需训练价值网络即可获得直接的中间步骤信用证据，但需高昂的额外 Rollout 采样算力 |

#### 实战诊断与成本核算三大铁律
1. **换算法前先查轨迹与奖励分布**：在盲目切换策略优化算法前，务必先检查实际生成的轨迹与奖励。如果每个回答都失败（全 0），任何组相对方法（GRPO/RLOO）都没有奖励对比度可供学习；如果新旧概率比率变得极端，则需重点审视更新控制机制（如 GSPO/CISPO/SAPO/GMPO）。
2. **警惕奖励曲线虚高与验证器漏洞（[[concepts/概念_Reward_Hacking_奖励攻陷与作弊|Reward Hacking]]）**：上升的奖励曲线必须放到真实任务中检验。模型可能会钻不完备测试用例或弱验证器的空子，因此必须在未见过的问题（Unseen problems）上评估并人工抽检生成的真实回答。
3. **核算端到端完整训练成本**：移除 Critic 确实节省了显存与参数更新资源，但生成更多轨迹（如 RLOO/GRPO 的多采样、DAPO 的过滤重采、ReMax 的额外贪婪解码、VinePPO 的中间状态分支续写）会显著增加推理采样开销。真正有效的改进必须在计入**采样成本 + 更新成本**的完整预算下，跨多次重复实验稳定成立。

---

## 关联概念与实体

- **关联概念**：
  - [[concepts/概念_PPO_近端策略优化|概念_PPO_近端策略优化]]
  - [[concepts/概念_GRPO_群组相对策略优化|概念_GRPO_群组相对策略优化]]
  - [[concepts/概念_RLVR_可验证奖励强化学习|概念_RLVR_可验证奖励强化学习]]
  - [[concepts/概念_Verifiable_Reward_可验证奖励机制|概念_Verifiable_Reward_可验证奖励机制]]
  - [[concepts/概念_RLHF_基于人类反馈的强化学习|概念_RLHF_基于人类反馈的强化学习]]
  - [[concepts/概念_代码强化学习|概念_代码强化学习]]
  - [[concepts/概念_Reward_Hacking_奖励攻陷与作弊|概念_Reward_Hacking_奖励攻陷与作弊]]
  - [[concepts/概念_LLM文本生成解码策略|概念_LLM文本生成解码策略]]

> 📎 **物理文献**：[[raw/articles/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md]]
