---
title: " 16 policy optimization methods for LLM training "
source_key: "dailydoseofds"
email_subject: "16 Policy Optimization Methods for LLM Training"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Thu, 26 Nov 2026 00:14:18 +0000"
email_id: "1a21533ffb66ded3"
article_id: "1a21533ffb66ded3:2"
published: "2026-11-26"
content_tier: "email_fallback"
tags: []
---

#  16 policy optimization methods for LLM training 

- **邮件来源**: dailydoseofds
- **原邮件主题**: 16 Policy Optimization Methods for LLM Training
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Thu, 26 Nov 2026 00:14:18 +0000
- **邮件 ID**: 1a21533ffb66ded3
- **文章 ID**: 1a21533ffb66ded3:2
- **内容层级**: email_fallback

---

## [**16 policy optimization methods for LLM training**](<https://www.dailydoseofds.com/rl-course-part-1/>)

Suppose we’re training an LLM to write Python functions. We give it a problem and let it generate an answer, one token choice at a time.

The resulting sequence is a trajectory. For a text-only task, that can be the generated response. For an agent, a trajectory can also include tool calls, tool results, and subsequent actions.

A verifier evaluates the outcome and turns it into a reward. For code, that might mean running tests and assigning 1 for a passing answer and 0 for a failing one.

![](https://substackcdn.com/image/fetch/$s_!ZcWj!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F07a175c5-cf3b-459e-9e2b-8294c6da3c30_2528x1226.jpeg)   
---  
  
Passing the tests tells us that the generated sequence achieved the checked outcome. It doesn’t establish that every intermediate token or reasoning step was useful, and incomplete tests can miss errors.

RL uses these scored trajectories to adjust the model’s internal weights. The aim is to make choices associated with better outcomes more likely. The model’s probabilities for choosing tokens are called its policy.

Policy optimization determines how this adjustment happens. The methods below differ in what a score is compared against, how strongly each trajectory affects training, and how credit reaches individual decisions.

![](https://substackcdn.com/image/fetch/$s_!0mU3!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdff311b7-dbce-408f-b390-59a673419fe0_1600x1335.png)   
---  
  
To dive deeper, we’ve covered reinforcement learning from scratch in our 13-part course, building from rewards and value functions to PPO, RLHF, and GRPO.



It explains how these methods work and how they connect to training LLMs and agents.



[**Start the RL course here →**](<https://www.dailydoseofds.com/rl-course-part-1/>)

* * *

#### **REINFORCE**

REINFORCE uses a trajectory’s reward to scale its contribution to learning. In our pass-or-fail example, a successful answer supplies a positive signal encouraging its sampled token choices.

![](https://substackcdn.com/image/fetch/$s_!MXBx!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fae6bc958-9ad8-44b9-9048-d39e6e5f0fc7_2528x1304.jpeg)   
---  
  
A reward of zero supplies no direct reward-weighted push in this simple setup. It does not automatically mean the model receives a negative penalty.

When a trajectory accumulates several rewards, their combined total is called its return. Variation between sampled trajectories can make this learning signal noisy.

* * *

#### **PPO**

PPO trains a critic to predict the reward total expected from a response or partial response. This prediction gives the observed result a reference point, called a baseline.

If the critic predicts 0.4 and the result receives 1, the outcome was 0.6 better than expected. That difference is the advantage used to guide learning.

![](https://substackcdn.com/image/fetch/$s_!LYEP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3114d022-52f3-45bd-8389-59057feb9448_2528x1696.jpeg)   
---  
  
PPO also uses a clipped objective to discourage some large probability changes. The critic can help judge intermediate decisions, but training it adds memory and compute costs.

#### **RLOO**

RLOO obtains a baseline from other answers to the same prompt, instead of training a critic. It generates several answers and scores each one.

Each answer is compared with the average reward of the others, excluding itself. A passing answer whose peers all fail therefore scores above its baseline.

![](https://substackcdn.com/image/fetch/$s_!D_HI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe4f2a076-98fa-4204-854f-9742c66718dc_2528x1696.jpeg)   
---  
  
The comparison is specific to that prompt. Removing the critic saves resources, but generating several answers still costs compute.

#### **REINFORCE++**

REINFORCE++ normalizes advantages across the global training batch. Normalization rescales the learning signals so their magnitudes are more consistent.

![](https://substackcdn.com/image/fetch/$s_!VoiQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0a95d61f-b4d3-4a88-80d6-c90411700d01_2528x1696.jpeg)   
---  
  
The distinction is where those scaling statistics come from. It uses the wider batch rather than separately scaling every small group of answers to one prompt.

It also uses stabilization techniques such as PPO-style clipping without a learned critic. The comparison baseline and the normalization scope remain separate choices.

#### **GRPO**

GRPO generates several answers per prompt and compares their rewards with the group’s average. It avoids training a separate critic.

For rewards of 1, 0, 0, 0, the average is 0.25. Subtracting it gives +0.75 for the passing answer and -0.25 for each failure, before further scaling.

![](https://substackcdn.com/image/fetch/$s_!ONqc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6306a59d-5860-49dc-9fba-2df3da93dff2_2528x1696.jpeg)   
---  
  
The original formulation divides these differences by the group’s standard deviation, which measures reward spread. If every reward is identical, the group provides no relative difference to learn from.

#### **Dr. GRPO**

GRPO’s scaling choices can change which examples influence learning most. Dividing by reward spread can give different update scales to groups with different score patterns.

![](https://substackcdn.com/image/fetch/$s_!i96A!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F37adc2e8-b52d-4b73-883e-22e2af04cc38_2528x1696.jpeg)   
---  
  
Dr. GRPO removes this standard-deviation scaling. It also replaces division by each response’s own length with a fixed normalization factor.

The purpose is to address biases introduced by those calculations. It changes how existing rewards affect learning, rather than introducing a new verifier or reward function.

#### **DAPO**

DAPO uses dynamic sampling to filter groups whose answers all receive the same reward. It retains groups containing a contrast the model can learn from.

![](https://substackcdn.com/image/fetch/$s_!AnpX!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F54164e16-7c99-4e01-9460-09968d9594fd_2528x1696.jpeg)   
---  
  
It also combines different clipping thresholds in the two directions, token-level loss aggregation, and handling of overlong responses. Loss aggregation determines how token contributions are combined for training.

The filtered answers still cost compute to generate. A more useful update batch can require more sampling, so both expenses belong in the comparison.

#### **GSPO**

After an update, the model may assign different probabilities to tokens in an older trajectory. If a token’s probability changes from 0.1 to 0.2, its current-to-old probability ratio is 2.

![](https://substackcdn.com/image/fetch/$s_!o-Eo!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4196397c-8ac4-420f-b64a-f4dd66ccc650_2528x1696.jpeg)   
---  
  
These importance ratios help account for the difference between the current policy and the policy that generated the data. GSPO combines the comparisons into one length-normalized ratio per response.

It then applies sequence-level clipping. The response shares an update-control decision, rather than each token having an independently clipped ratio.

#### **CISPO**

CISPO clips the importance-sampling weights used to scale learning contributions. These weights are numerical factors, distinct from the internal model parameters being trained.

![](https://substackcdn.com/image/fetch/$s_!gFDZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fddbb0c9d-29b1-4658-b553-7b2867dfe54d_2528x1696.jpeg)   
---  
  
During gradient calculation, it treats the clipped factors as fixed. The model still learns through the log-probabilities of its generated token choices.

This can preserve learning contributions that a conventional clipped objective would suppress. The distinction is what gets clipped and differentiated, rather than whether the model receives an update.

#### **SAPO**

SAPO replaces hard clipping with a smooth gate that controls the influence of token updates. Its temperature setting adjusts how that influence changes.

For highly off-policy tokens, whose probabilities differ substantially from those under the sampling policy, the method gradually reduces their contribution.

![](https://substackcdn.com/image/fetch/$s_!l5nS!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd8b94526-6d91-4856-91fe-7fd285254d99_2528x1696.jpeg)   
---  
  
The aim is to control unstable updates while retaining useful learning signals. It changes how generated data influences training rather than changing how trajectories receive rewards.

#### **ReMax**

ReMax generates an additional answer using greedy decoding. At each position, this chooses the highest-probability next token.

A verifier scores that answer, and its reward becomes the baseline. Training compares a sampled answer’s reward against the greedy answer’s reward.

![](https://substackcdn.com/image/fetch/$s_!zDHK!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F01cdb163-6607-4a23-87f4-92e8053d2f67_2528x1696.jpeg)   
---  
  
This supplies a comparison without a learned critic. The tradeoff is the extra generation needed to produce the greedy answer.

#### **OPO**

OPO uses fresh trajectories generated by the policy being updated. This is on-policy training, meaning the data comes from the model’s current behavior.

It combines this sampling approach with a reward baseline designed to reduce variation in the gradient estimate. That baseline gives each observed reward a comparison point.

![](https://substackcdn.com/image/fetch/$s_!7EgI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe0850554-89ba-46e2-9281-97f282f04f00_2528x1696.jpeg)   
---  
  
Keeping sampling and updating closely aligned reduces mismatch between them. It also limits how much older generated data can be reused.

#### **GMPO**

A few extreme importance ratios can exert too much influence on an update. GMPO addresses this through geometric-mean aggregation.

![](https://substackcdn.com/image/fetch/$s_!R8Nv!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08c5278d-9e86-4053-9301-7760faf00e4a_2528x1696.jpeg)   
---  
  
This changes how contributions across tokens are combined, with the aim of reducing sensitivity to outlying ratios.

Like GSPO, it makes aggregation part of the update design. A higher-scoring trajectory can still produce a different training signal depending on that design.

#### **LitePPO**

LitePPO subtracts the average reward within each prompt’s response group. This provides the local comparison between answers.

![](https://substackcdn.com/image/fetch/$s_!RJLa!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcec97877-91b9-44d1-b72b-4cb36d82a4c2_2528x1696.jpeg)   
---  
  
For scaling, it uses the standard deviation of rewards across the wider batch. It also aggregates loss contributions at the token level.

The group therefore supplies the comparison, while the batch supplies the scale. This shows why two methods using the same rewards can still weight their training examples differently.

#### **VAPO**

A final reward doesn’t identify which steps in a long trajectory helped. A critic tries to address this by predicting the future reward from intermediate states.

![](https://substackcdn.com/image/fetch/$s_!zyrZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F41836e84-2c36-452e-997b-16d72c38d39b_2528x1696.jpeg)   
---  
  
VAPO improves critic-based training for long reasoning. It addresses inaccurate value estimates, different response lengths, and sparse rewards that arrive only after many steps.

It keeps the critic and improves how training uses it. This takes a different approach from methods that remove the critic to reduce cost.

#### **VinePPO**

VinePPO estimates the value of an intermediate reasoning state by generating several continuations from it. Each continuation reaches an outcome that can be scored.

Those outcomes provide evidence about the reward expected from that earlier state. This gives training a more direct basis for assigning credit to intermediate decisions.

![](https://substackcdn.com/image/fetch/$s_!CFUg!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9462c0b9-5dc2-4dd2-95c3-d1d41046488d_2528x1696.jpeg)   
---  
  
The method obtains these estimates through sampling rather than relying on a learned value network. Collecting that evidence requires additional rollout work.

* * *

In practice, we’d inspect the trajectories and rewards before switching algorithms. If every answer fails, a group-relative method has no reward contrast. If probability ratios become extreme, the update controls need attention.

A rising reward curve also needs checking against the real task. A model may exploit incomplete tests or a weak verifier, so evaluate unseen problems and inspect the generated answers.

Finally, count the complete training cost. Removing a critic saves resources, but generating more trajectories adds expense. A useful improvement should hold across repeated runs after counting sampling and update costs.

To dive deeper, our [**13-part RL course**](<https://www.dailydoseofds.com/rl-course-part-1/>) builds the foundations behind these methods, then applies them to LLM training and agent workflows.

  * [**Part 1: Foundations of Reinforcement Learning →**](<https://www.dailydoseofds.com/rl-course-part-1/>)
  * [**Part 2: MDPs and Value Functions →**](<https://www.dailydoseofds.com/rl-course-part-2/>)
  * [**Part 3: Bellman Equations and Dynamic Programming →**](<https://www.dailydoseofds.com/rl-course-part-3/>)
  * [**Part 4: Model-Free Learning →**](<https://www.dailydoseofds.com/rl-course-part-4/>)
  * [**Part 5: Function Approximation →**](<https://www.dailydoseofds.com/rl-course-part-5/>)
  * [**Part 6: Deep RL and DQN →**](<https://www.dailydoseofds.com/rl-course-part-6/>)
  * [**Part 7: Policy Gradients and Actor-Critic →**](<https://www.dailydoseofds.com/rl-course-part-7/>)
  * [**Part 8: Proximal Policy Optimization →**](<https://www.dailydoseofds.com/rl-course-part-8/>)
  * [**Part 9: RLHF →**](<https://www.dailydoseofds.com/rl-course-part-9/>)
  * [**Part 10: Verifiable Rewards and GRPO →**](<https://www.dailydoseofds.com/rl-course-part-10/>)
  * [**Part 11: Reward Signal Problem for Agents →**](<https://www.dailydoseofds.com/rl-course-part-11>)
  * [**Part 12: Environments, Trajectories, and the Training Loop →**](<https://www.dailydoseofds.com/rl-course-part-12>)
  * [**Part 13: How AI Teams Use RL in Production →**](<https://www.dailydoseofds.com/rl-course-part-13>)

