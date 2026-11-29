---
type: "source"
tags: ["LLM/arch", "LLM/inference"]
summary: "对比自回归（Autoregressive）LLM 与扩散（Diffusion）LLM 的生成机制：拆解因果注意力逐 Token 串行解码与 KV Cache 复用，剖析掩码扩散（Masked Diffusion）基于双向注意力的并行多位置去噪、置信度采样、Block Diffusion 分块缓存机制及步数与延迟的工程权衡"
sources: ["raw/articles/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md"]
updated: "2026-11-29"
---

# 来源摘要：Autoregressive LLMs vs. diffusion LLMs, clearly explained

## 来源信息
- **标题**：Autoregressive LLMs vs. diffusion LLMs, clearly explained
- **作者**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **发布时间**：2026-11-17（邮件主题：*The next AI inference architecture, clearly explained (4x faster than GPUs)*）
- **原文链接**：[Diffusion Models Series Part 1](https://www.dailydoseofds.com/diffusion-models-part-1/) / [Part 2](https://www.dailydoseofds.com/diffusion-models-part-2/)
- **内容层级**：`email_fallback`
- **物理文献**：`raw/articles/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md`

---

## 核心要点

1. **生成范式的核心差异与共享底座**：
   - 生成 500 个 tokens 并不总是需要 500 个顺序解码步骤（Sequential decoding steps）。
   - **自回归模型（Autoregressive LLMs）** 每次仅扩展一个 token；而 **掩码扩散模型（Masked diffusion models）** 能够同时预测多个位置，并通过重复迭代该过程完成完整响应。
   - **架构共性与分歧**：两者均可采用 [[concepts/概念_Transformer架构|Transformer]] 核心组件（如 Embeddings、Attention 与 Feed-Forward 前馈层），但其核心差异体现在 **注意力模式（Attention patterns）** 与 **训练目标（Training objectives）** 上。

2. **自回归大语言模型（Autoregressive LLMs）机制**：
   - **逐 Token 串行生成**：在标准自回归解码（[[concepts/概念_LLM推理两阶段|Decode 阶段]]）中，每次前向传播（Forward pass）为下一个 token 生成概率分布；被选中的 token 追加至末尾后，生成过程基于变长的序列继续向后推进。
   - **因果注意力与 KV 缓存复用**：**因果注意力（Causal attention）** 阻止任何位置访问未来位置，因此当新 token 到来时，早期历史 token 的表征保持不变，从而允许将其 Key 和 Value 存入 [[concepts/概念_KV_Cache_键值缓存|KV Cache]] 进行缓存与复用。
   - **步数约束与加速补偿**：生成 500 个 token 的响应通常需要 500 次顺序生成步骤，尽管可以通过 [[concepts/概念_推测解码|推测解码（Speculative decoding）]] 等技术减少昂贵的大模型前向传播次数。

3. **扩散大语言模型（Diffusion LLMs）与掩码去噪机制**：
   - **初始化与双向去噪**：在掩码扩散（Masked diffusion）方案中，生成始于与 Prompt 并置的掩码输出位置（Masked output positions）。单次去噪前向传播（Denoising pass）利用 **双向注意力上下文（Bidirectional context）** 同时为多个位置预测候选 token。
   - **基于置信度的渐进填充（Confidence-based Sampling）**：通过置信度采样保留高置信度的预测结果，其余不确定位置继续保持掩码状态留待后续步骤处理。模型渐进式填充序列，并不一定需要先生成完整草稿再反复重写每一个 token。
   - **分块生成与步数预算**：部分实现采用逐块生成（Block by block）而非一次性处理整个响应。由于每步可最终敲定（Finalize）多个 token，总步数可少于输出 token 总数；**步数预算（Step budget）** 直接影响生成速度与输出质量。

![自回归 LLM 每次前向传播仅发射一个 token，而扩散 LLM 同时预测多个掩码 token 并保留置信度最高的结果](https://embed.filekitcdn.com/e/k7YHPN24SoxyM8nGKZnDxa/aGyaNQ9QxN2jTpwFEp76hc/email)

4. **扩散 LLM 的三大工程权衡与适用场景**：
   - **双向注意力对 KV Cache 复用的挑战**：双向注意力使传统的自回归 [[concepts/概念_KV_Cache_键值缓存|KV Cache]] 复用变得困难——即便某个已确定 token 自身保持固定，当其周围位置在后续去噪步中发生更新时，该 token 的内部表征也会随之改变。因此缓存机制高度依赖具体架构与解码策略，例如 **块扩散（Block diffusion）** 可支持在已完成的块（Completed blocks）之间进行 KV 缓存复用。
   - **更少步数不等于更低延迟**：解码步数减少并不自动保证更低的端到端延迟。因为每一个去噪步可能需要同时处理大量位置，总计算量（Total computation）与底层工程实现共同决定了实际延迟表现。
   - **双向条件控制优势**：双向条件注意力（Bidirectional conditioning）天然适合文本或代码中的中间填空与补全（Filling gaps in text or code）。

---

## 关键引文

> "Generating 500 tokens doesn't always require 500 sequential decoding steps. Autoregressive models extend a response one token at a time. Masked diffusion models can predict multiple positions together, then repeat that process to complete the response."

> "Bidirectional attention makes standard autoregressive KV reuse harder. A token's representation can change when surrounding positions are updated, even if that token itself stays fixed. Caching therefore depends on the architecture and decoding strategy. Block diffusion, for example, can support KV caching across completed blocks."

> "Fewer steps also don't guarantee lower latency. Each step may process many positions, so total computation and implementation matter."

---

## 关联实体与概念
- [[concepts/概念_扩散模型|概念_扩散模型]]（离散掩码扩散语言模型 dLLMs 的双向去噪、置信度采样与工程权衡）
- [[concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]（自回归逐 token 解码步数限制 vs 扩散多位置并行生成）
- [[concepts/概念_KV_Cache_键值缓存|概念_KV_Cache_键值缓存]]（因果注意力表征不变性 vs 双向注意力表征联动更新与 Block Diffusion 块级缓存）
- [[concepts/概念_推测解码|概念_推测解码]]（减少自回归昂贵大模型前向传播次数的无损加速手段）
- [[concepts/概念_Transformer架构|概念_Transformer架构]]（自回归与扩散 LLM 共享的底层组件与注意力模式差异）

> 📎 **物理文献**：[[raw/articles/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md]]
