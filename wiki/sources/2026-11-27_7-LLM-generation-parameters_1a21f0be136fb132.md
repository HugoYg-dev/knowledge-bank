---
type: "source"
tags: ["LLM/inference", "LLM/arch", "DeepLearning"]
summary: "深入解析 LLM 生成参数中的温度（Temperature）机制：对比传统分类确定性 argmax 与 LLM 词表概率随机采样，阐明 Temperature 缩放 Softmax Logits 对概率分布形态（尖锐近似 max vs 平坦近似均匀分布）及生成确定性/随机性的控制规律。"
sources: ["raw/articles/2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md"]
updated: "2026-12-02"
---

# What is Temperature in LLMs?（原邮件：7 LLM generation parameters）

## 来源信息
- **官网实际标题**: What is Temperature in LLMs?
- **原邮件分段标题**: 7 LLM generation parameters（早期抓取因正文内链命中官网 Temperature 专文，与 `06-14` 完整 7 参数版互补保留）
- **作者**: Avi Chawla (Daily Dose of DS)
- **原邮件主题**: How to test Agents using Agents
- **发布日期**: 2026-11-27
- **邮件 / 文章 ID**: `1a21f0be136fb132` / `1a21f0be136fb132:3`
- **内容层级**: `web_canonical`
- **官网链接**: [https://www.dailydoseofds.com/p/what-is-temperature-in-llms/](https://www.dailydoseofds.com/p/what-is-temperature-in-llms/)

## 核心要点

### 1. 现象对比：低温确定性 vs 极高温胡言乱语
- **低温（Low Temperature）**：模型对同一 Prompt 连续多次生成几乎完全一致（Identical）的确定性响应。
- **极高温（Extremely High Temperature）**：模型输出严重退化，产生语法破碎、逻辑混乱的胡言乱语（Gibberish），在实际工程中几乎没有实用价值。

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f4bda7594-c672-4066-81ec-e90a90c1cc97_1888x1156-3.png)
*图注：低 Temperature 下 LLM 对多次相同请求返回一致的可预测输出。*

### 2. 传统分类模型与 LLM 输出采样的本质差异
- **传统分类模型（Deterministic Classification）**：输出层对所有类别的 Logits 计算 Softmax 概率后，直接选取概率最高（Highest Softmax Score）的类别作为最终预测（即 $\arg\max$），因此输入固定时输出完全确定。
- **大语言模型（Stochastic Token Sampling）**：输出层维度覆盖整个词表（Entire Vocabulary）。LLM 并非机械选取最高概率 Token，而是**基于 Softmax 概率分布进行随机采样（Sampling）**。
  - **数值示例**：即便候选词中 `Token 1` 的 Softmax 采样概率高达 `0.86`（占据绝对优势），由于采用概率随机采样机制，下一步仍有可能抽中概率较低的其他 Token。

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2fb8a85e64-921c-4861-9c76-037318f12839_3180x1272-1.png)
*图注：LLM 从整个词表的 Softmax 概率分布中进行采样（即使 Token 1 概率达 0.86 也不保证 100% 被选中）。*

### 3. Temperature 对 Softmax 函数的数学修正与分布重塑
- **带温度系数的 Softmax 公式**：Temperature（记为 $T$）在指数归一化前对原始 Logits $z_i$ 进行缩放调整（对应原文图中的温度缩放 Softmax 公式）：
  $$P(x_i) = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}$$

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2fe97a4d18-56ea-430e-a2a4-a584ab7d7900_2640x619-png-1.jpg)
*图注：在 Softmax 公式中引入 Temperature 缩放因子。*

- **低温机制（Low Temperature → 逼近 Hard-Max / 贪婪解码）**：
  - 当 $T$ 较小时，Logits 之间的差距被指数级放大，输出的概率分布极其尖锐，形态更接近 `max`（独热最大值）而非平滑的 `soft-max`。
  - 采样过程几乎必然选中原本概率最高的 Token，使生成行为表现为**贪婪（Greedy）且（几乎）确定性（Deterministic）**。

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f54e30662-3e50-43ef-8197-09cadbd29ee3_2036x1072-1.png)
*图注：低温下概率分布高度集中于头部 Token，趋近于 max 函数。*

- **高温机制（High Temperature → 逼近均匀分布 Uniform Distribution）**：
  - 当 $T$ 较大时，Logits 差异被抹平，词表上的概率分布趋于**均匀分布（Uniform Distribution）**。
  - 采样过程可能抽中词表中的任意冷门 Token，使生成过程高度随机（Heavily Stochastic），虽然能增加多样性与创意，但过高会导致语义崩塌。

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f175ce847-c7f0-4fdb-baf7-560894b5bd49_2036x1072-1.png)
*图注：高温下概率分布被拉平，逼近均匀分布。*

### 4. 工程细节：`temperature = 0` 下的非确定性来源与最佳实践
- **`temperature = 0` 并非绝对确定性**：在工程实践中，即便设置 `temperature = 0`，模型有时仍可能对相同输入产生不同输出。这是因为底层系统仍存在其他随机性来源，例如**多线程代码中的竞态条件（Race conditions in multithreaded code）**。
- **调优最佳实践**：
  1. 需要可预测、稳定一致的响应时，设置较低的 Temperature。
  2. 需要更具随机性和创造性的生成任务时，适当调高 Temperature。
  3. 避免使用极高的 Temperature，因为概率趋近均匀分布后会直接导致无意义的乱码输出。

*(注：本篇邮件标题虽沿用了《7 LLM generation parameters》合集名称，但其 `web_canonical` 正文聚焦于其中最核心的 `Temperature` 参数底层数学机制；关于完整 7 大生成参数（Max tokens、Temperature、Top-k、Top-p、Frequency Penalty、Presence Penalty、Stop Sequences）的全景拆解可参见姊妹篇 [[wiki/sources/2026-06-14_7-LLM-generation-parameters_19ec7f.md]])*

## 关联实体与概念
- [[concepts/概念_LLM文本生成解码策略]]

> 📎 **物理文献**：[[raw/articles/2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md]]
