---
type: concept
tags:
- AI-Agent/coding
summary: LLM-as-a-Judge 校准（Judge Calibration） 是在现代 LLM 应用与智能体评估工程中，通过引入高质量的人类监督信号与结构化反馈，对扮演“裁判”角色的大语言模型进行对齐与调优，确保
  AI 裁判的评分标准、诊断逻辑与人类领域专家的认知保持一致的技术流程。
sources:
- wiki/sources/Anthropic多智能体研究系统构建.md
- wiki/sources/Dropbox基于DSPy优化Dash Chat评估与提示词.md
- wiki/sources/GPT5通用验证器与RL探索.md
- wiki/sources/如何系统评价一个_Agent_Skill.md
- "wiki/sources/2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md"
- "wiki/sources/RSI，先会verify的模型先享受.md"
updated: '2026-07-06'
---
# 概念：LLM-as-a-Judge 校准

## 定义

**LLM-as-a-Judge 校准（Judge Calibration）** 是在现代 LLM 应用与智能体评估工程中，通过引入高质量的人类监督信号与结构化反馈，对扮演“裁判”角色的大语言模型进行对齐与调优，**确保 AI 裁判的评分标准、诊断逻辑与人类领域专家的认知保持一致**的技术流程。

## 校准的关键实践

1. **构建结构化人类黄金集（Golden Set）**：由专家对典型代表性输出或完整交互轨迹（Full Trajectory）给出 1~5 分定量评级。
2. **引入失败编码（Failure Codes）与解释理由（Reasoning Notes）**：不仅记录打分结果，更明确要求标出错误类型（如证据过时、偏离意图、无依据断言等）。
3. **提示词与评判器自动优化**：利用 [[实体_DSPy]] 等优化框架，将人类评分和归因解释作为监督训练目标（Loss/Reward），自动优化裁判模型的元提示词（Meta-prompt）和打分量表，显著降低打分漂移与位置/长度偏见。

## 来源与参考

- [[Dropbox基于DSPy优化Dash Chat评估与提示词]]
- [[概念_LLM应用评估体系]]