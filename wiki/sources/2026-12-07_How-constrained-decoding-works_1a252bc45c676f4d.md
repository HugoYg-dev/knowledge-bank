---
type: "source"
tags: ["LLM/inference", "Infra/serving"]
summary: "Daily Dose of DS 系统解析受限解码（Constrained Decoding）底层原理：基于 Grammar State 动态更新 Token Mask、Logits 置负无穷过滤、XGrammar 编译语法缓存复用及 CPU/GPU 重叠掩码生成机制。"
sources: ["raw/articles/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md"]
updated: "2026-12-17"
---

# 2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d

- **作者**：Daily Dose of DS（Avi Chawla）
- **发布时间**：2026-12-07
- **原文链接**：https://www.dailydoseofds.com/llmops-crash-course-part-4/
- **唯一上游物理文献**：`raw/articles/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md`

---

## 核心要点

1. **受限解码（Constrained Decoding）的核心机制**：
   - 为确保 LLM 输出严格符合结构化格式（如 API 所需的 JSON Schema 或特定枚举值），约束引擎在模型采样选词阶段实施动态过滤；
   - 模型照常输出全部词表的未归一化分数（Logits），约束引擎通过 Token Mask 将非法 Token 的 Logits 置为负无穷（$-\infty$）；
   - 经 Softmax 处理后非法候选概率变为 0，仅对剩余合法 Token 重新归一化并执行概率采样（如将 `open` 与 `closed` 分别重缩放为 0.58 与 0.42，直接剔除 `maybe`）。
2. **语法状态机驱动的动态步进 Mask**：
   - 允许生成的合法 Token 随已生成前缀的位置动态变化（例如前缀为 `{"status":` 时，下一 Token 必须提供属性值；只有该值生成完毕后闭合括号 `}` 才成为合法项）；
   - 约束引擎内部将 Schema 编译为形式文法（Grammar），通过维护语法状态机（Grammar State）跟踪当前输出位置，每接受一个 Token 即推进状态转移并计算下一步专用的 Token Mask；
   - 分词器边界处理：特定词可能跨越多个 Token（如 `"closed"`），引擎必须结合模型实际分词字典（Vocabulary）动态判断合法前缀拼接。
3. **服务端实现与 XGrammar 编译复用**：
   - 约束强制应在推理服务层执行（如 [[entities/实体_vLLM|vLLM]] 原生支持 Schema/Grammar 解码选项），区别于事后验证器（Validator 仅能后验校验，无法影响已生成的 Token）；
   - **语法树编译缓存**：以 XGrammar 为代表的引擎根据分词器信息预先编译文法，并发请求若采用相同 Schema 可共享该编译表示；每个活跃请求独立维护自身的生成前缀（Prefix）、匹配器（Matcher）与即时 Mask；
   - 跨请求保持编译器存活可避免单请求重复编译准备开销。
4. **CPU 与 GPU 计算重叠流水线（Overlap）**：
   - 掩码生成耗时可与 GPU 模型前向推理并发重叠：上一 Token 被接受后，CPU 异步计算下一步 Token Mask，GPU 并行计算下一 Token 的未打分 Logits，采样前等待两者双就绪，有效隐藏掩码计算延迟；
   - 压测评估指标：重复 Schema 考量服务端编译缓存命中效率，全新 Schema 考量冷启动准备开销，端到端延迟则反映全生成链路应用约束的开销。
5. **结构合规性与事实真实性的边界**：
   - 受限解码仅能保证输出的**语法结构与类型约束**（例如工单状态字段严格为 `closed`），绝不能替代业务逻辑的真伪验证（实际工单可能仍处于 open 状态）；
   - Schema 设计应保留缺失或不确定信息的合法通道，避免证据不足时模型被强迫在有限合法候选中产生幻觉；中断于 Token 限制时需防范残缺前缀。

---

## 关键流程与机制图示

### 1. Logits 过滤与重新归一化采样
![受限解码对比](https://substackcdn.com/image/fetch/$s_!7pr7!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe969104c-4cfd-4329-a148-f4af3fbae069_2048x2048.jpeg)
*图注：常规解码依然可能选出非法词，而受限解码将非法候选 Logit 置为负无穷并重新归一化，仅在合法候选间采样。*

### 2. 编译语法共享与独立匹配器
![XGrammar 共享与独立匹配器](https://substackcdn.com/image/fetch/$s_!Udz9!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F88a29d21-5e73-4acb-9fe0-b8f033e73eb1_2048x2048.jpeg)
*图注：服务端多个请求共享同一套已编译的语法树，各请求维持独立的前缀匹配器与动态 Mask。*

### 3. CPU Mask 生成与 GPU 推理重叠流水线
![CPU/GPU 重叠执行](https://substackcdn.com/image/fetch/$s_!uZny!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fff408456-1523-415b-9c74-24acdbd6e2f2_2048x2048.jpeg)
*图注：CPU 状态机推进与 GPU Logits 计算并行交错执行，消除掩码计算串行开销。*

---

## 关联概念与实体

- 概念：[[concepts/概念_结构化输出|概念_结构化输出]]
- 实体：[[entities/实体_vLLM|实体_vLLM]]

---

> 📎 **物理文献**：[[raw/articles/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md]]
