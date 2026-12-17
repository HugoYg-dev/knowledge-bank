---
type: "source"
tags: ["LLM/arch", "LLM/inference", "Infra/serving"]
summary: "Daily Dose of DS 详细拆解大模型命名字段的各层含义：模型家族/版本/总参数、MoE 激活参数（如 Qwen3.8-2.4T-A95B）、Unsloth Dynamic 量化（UD）、k-quants 分块比例与 GGUF 打包格式。"
sources: ["raw/articles/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md"]
updated: "2026-12-17"
---

# 2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb

- **作者**：Daily Dose of DS（Avi Chawla）
- **发布时间**：2026-12-01
- **原文链接**：https://www.dailydoseofds.com/llmops-crash-course-part-1/
- **唯一上游物理文献**：`raw/articles/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md`

---

## 核心要点

1. **大模型命名字段解构**：
   - 以 `Qwen3.8-27B-UD-Q4_K_M.gguf` 为例，文件名清晰切分为模型元数据、权重编码与文件格式三部分；
   - `Qwen3.8-27B`：Qwen 为模型家族，3.8 为架构版本，27B 为约 270 亿可学习参数量；文件物理大小取决于参数总量与每个参数的存储位宽；
   - `Qwen3-4B-Instruct-2507`：后置四位数字 2507 代表 2025 年 7 月版本发行标记；`Instruct` 标明经对齐指令微调（区别于 `Base` 基座）。
2. **MoE 参数命名规则（总参数 vs 激活参数）**：
   - 如 `Qwen3.8-2.4T-A95B`，包含两个参数量：总参数量为 2.4 万亿（2.4T，决定显存静态存储与权重读取规模估算），单 token 实际激活参数量为 950 亿（A95B，决定每 token 的计算开销）；
   - 在每个专家层中，门控路由从 512 个专家小网络中挑选 10 个专家，外加 1 个对所有 token 均生效的共享专家。
3. **Unsloth Dynamic（UD）动态敏感度量化**：
   - 不同权重层对四舍五入舍入误差的容忍度差异显著，重要层若强行截断会导致预测翻转；
   - [[entities/实体_Unsloth|Unsloth]] 提出 `UD`（Unsloth Dynamic）方案：对误差容忍度高的权重分配更少 bit，对敏感关键权重保留更高精度。
4. **k-quants 命名与文件体积构成**：
   - `Q4_K_M`：`Q4` 代表 4-bit 量化基线（27B 权重理论 4-bit 需约 13.5 GB）；
   - `K`（llama.cpp k-quants）：引入小块（block）分块存储，每个块分配独立的 Scale，Scale 自身占用额外元数据存储空间；
   - 后缀 `S`（Small，15.4 GB）vs `M`（Medium，16.6 GB）：Medium 额外消耗 1.2 GB 用于对敏感权重给予更高位宽保护。
5. **GGUF 格式与显存预算规划**：
   - `.gguf` 格式将模型权重与运行时元数据（含分词器 Tokenizer 信息）打包封装，供 llama.cpp 等引擎直接加载（甚至支持 16-bit 格式）；
   - 24 GB 显存预算下，加载 16.6 GB 权重后剩余约 7 GB，其实际可用并发深度取决于 KV Cache 占用（长上下文下注意力层缓存随历史线性增长）与计算工作区。

---

## 关键架构与格式图示

### 1. 模型文件名拆解结构
![文件名拆解示意图](https://substackcdn.com/image/fetch/$s_!QDxn!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe524de5c-d5e7-48ed-a426-f25050f44fc1_1500x760.png)
*图注：模型文件命名依次承载了模型架构与家族、后训练指令微调、动态量化精度分配（UD/k-quants）以及打包格式（GGUF）。*

### 2. MoE 总参数与激活参数
![MoE 激活参数示意图](https://substackcdn.com/image/fetch/$s_!FXUQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe8cde9ae-337e-4d83-9472-3495ad8c418a_1500x760.png)
*图注：2.4T 为总参数量，A95B 为每 token 实际参与计算的激活参数量（10/512 路由专家 + 1 共享专家）。*

---

## 关联概念与实体

- 概念：[[concepts/概念_量化|概念_量化]]
- 概念：[[concepts/概念_MoE混合专家|概念_MoE混合专家]]
- 实体：[[entities/实体_Unsloth|实体_Unsloth]]
- 实体：[[entities/实体_通义千问|实体_通义千问]]

---

> 📎 **物理文献**：[[raw/articles/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md]]
