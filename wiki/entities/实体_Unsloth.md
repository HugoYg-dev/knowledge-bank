---
type: entity
tags:
- LLM/training/RL
- Skill/python
- LLM/inference
summary: Unsloth 是 Daniel Han 和 Michael Han 兄弟团队开发的开源高效微调与量化框架，专注于低显存强化学习（GRPO）与 Unsloth Dynamic（UD）动态敏感度模型量化导出。
sources:
- wiki/sources/强化学习入门指南_RLHF到GRPO.md
- "wiki/sources/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md"
- "wiki/sources/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md"
updated: '2026-12-17'
---

# 实体：Unsloth

Unsloth 是 Daniel Han 和 Michael Han 兄弟团队开发的开源 LLM 高效微调与量化框架，专注于高效微调、强化学习训练以及极致压缩的动态量化导出，GitHub 星数超过 4 万。

## 核心特性

- **高效微调与强化学习**：
  - 支持 GRPO 训练推理模型；
  - 15GB 显存支持最多 17B 参数模型训练（Llama 3.1/Phi-4/Mistral/Qwen2.5），最低 5GB 显存可训练 1.5B 以下模型；
  - 内置 GRPO 训练损失跟踪，无需 wandb 外部工具。
- **Unsloth Dynamic（UD）动态敏感度量化**：
  - 针对大模型权重对舍入误差容忍度不一的特性，推出 `UD`（Unsloth Dynamic）量化方案；
  - 对容忍度高的权重分配更低比特，对敏感核心层分配更高比特，结合 llama.cpp k-quants 导出 `.gguf` 格式，提供如 `UD-Q4_K_S`（Small 版）与 `UD-Q4_K_M`（Medium 版，额外以 ~1.2GB 体积保护敏感权重）等规格，在同等显存下显著减少模型精度损失。

## GRPO 训练工作流

1. 对每问答对生成多种候选答案（默认 8 种变体）
2. 奖励函数评估每个答案
3. 逐步更新权重

## 相关资源

- 官方文档：https://docs.unsloth.ai/basics/reinforcement-learning-guide
- GitHub：https://github.com/unslothai/unsloth

## 关联

- [[概念_GRPO_群组相对策略优化]] — 框架支持的核心算法
- [[强化学习入门指南_RLHF到GRPO]] — 出品的入门教程
- [[wiki/sources/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md]] — 来源（解构 UD 动态敏感度量化）
- [[concepts/概念_量化|概念_量化]]