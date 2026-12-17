---
type: "source"
tags: ["Infra/serving", "Infra/gpu", "LLM/inference"]
summary: "深入剖析从 INT 到低比特浮点（FP8、FP4、NVFP4、MXFP4）的量化演进机制、微块缩放（Micro-block Scaling）设计以及在 vLLM 与 GPU 硬件中的落地收益与条件。"
sources: ["raw/articles/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md"]
updated: "2026-12-17"
---

# AIInfra推理优化(12)：FP8 与 NVFP4/MXFP4

- **作者**：草帽路飞（AI Infra Guide）
- **发布时间**：2026-12-05
- **原文链接**：https://mp.weixin.qq.com/s/1TIPl8mUdLd3IueOEFpzGQ
- **唯一上游物理文献**：`raw/articles/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md`

---

## 核心要点

1. **INT 与 FP 的本质差异**：两者位宽相同，但数值分布与误差特性完全不同。整数格式类似等距刻度直尺，绝对误差上界统一；低比特浮点格式（FP）类似对数刻度计算尺，靠近 0 刻度密、越往外越疏，在正规数范围内保持相对误差大致统一。
2. **FP8 格式取舍（E4M3 vs E5M2）**：
   - **E4M3**（1位符号/4位指数/3位尾数）：最大有限值 $\pm 448$，无无穷大（Inf），仅保留一个 NaN 编码。精度更高但动态范围小，工业界主流用于推理阶段的权重与激活量化（如 [[entities/实体_vLLM|vLLM]] 的 FP8 W8A8）。
   - **E5M2**（1位符号/5位指数/2位尾数）：遵循 IEEE 754 标准特殊值约定，最大有限值 $\pm 57344$，动态范围大但精度低，通常推荐用于训练时的梯度。
3. **FP8 为什么仍需 Scale**：FP8 的指数范围有限，外部 Scale 的核心作用并非提升相对精度，而是调整整体动态范围，防止张量数值落入次正规区、下溢为 0 或溢出饱和。在 [[entities/实体_vLLM|vLLM]] v0.32.0 中在线 FP8 支持三种粒度：`fp8_per_tensor`（张量级）、`fp8_per_channel`（输出通道级）与 `fp8_per_block`（二维 128×128 权重块 + 1×128 激活块）。
4. **FP4 与微块缩放（Micro-block Scaling）**：E2M1 仅有 8 个非负幅值（0, 0.5, 1, 1.5, 2, 3, 4, 6），若整层共用单 Scale 将丢失局部差异，必须引入微块缩放——将张量切为微小局部切片独立配 Scale。
5. **NVFP4 vs MXFP4 对比**：
   - **MXFP4（OCP 标准）**：每 32 个 E2M1 元素共享 1 个 8-bit 的 E8M0 Scale（仅能表示 2 的幂次，平均 4.25 bit/元素），单层 Scale，但块内最大值难以充分利用 E2M1 刻度。
   - **NVFP4（[[entities/实体_NVIDIA|NVIDIA]] Blackwell）**：每 16 个 E2M1 元素共享 1 个 8-bit 的 E4M3 Scale（带 3 位尾数，编码更精细），外加 1 个全局 FP32 张量级 Scale（平均 4.5 bit/元素），两级反量化乘法，在 DeepSeek-R1-0528 上关键评测精度下降在 1% 以内，显存降至 FP16 的 1/3.5、FP8 的 1/1.8。
6. **硬件算力转化三前提**：模型声称使用 FP8/FP4 跑得更快，必须同时满足：① Tensor Core 原生指令支持（FP8 需 Ada/Hopper/Blackwell；FP4 需 Blackwell 第五代 Tensor Core）；② 推理引擎精准选中原生计算 Kernel（非 Marlin 这类 Weight-only 回退）；③ 激活值同时被量化（W8A8/W4A4，纯权重 W8A16/W4A16 仅降低显存和内存带宽，不提升算力吞吐）。

---

## 关键架构与格式图示

### 1. INT8 与 E4M3 数值分布对比
![INT8 在 0 到 16 内等距分布，间隔处处为 0.125；E4M3 每过一个 2 的幂间隔翻倍，从 0.125 增至 1，靠近 0 更密](https://mmbiz.qpic.cn/wr5ugPSSKsk2rGMXjhZJicQMY2W7nS9NuuDJDEtOFCRe5v5Hnkwt9zxibx4ia6RRuckG34Tcee68NDEibHGLf6UHnrRTOic0mLpWG3HxW3zJITXw/640?wx_fmt=png&from=appmsg#imgIndex=0)
*图注：INT8 表现为均匀网格刻度，而 FP8（E4M3）在正规数区间内保持相对误差统一，随指数幂次递增其表示间隔逐级翻倍。*

### 2. MXFP4 与 NVFP4 微块缩放结构对比
![MXFP4 每 32 个 E2M1 元素共享一个 E8M0 Scale，平均 4.25 bit；NVFP4 每 16 个元素共享一个 E4M3 Scale，再乘一个 FP32 张量级 Scale，平均 4.5 bit](https://mmbiz.qpic.cn/mmbiz_png/wr5ugPSSKsnXp2um3EN9qV6sMJ5meibPhkFWaflKDnPUGYsTaEx4hMdG1iaWqMJziaBP49MibiaFeQXlzIo0FDgZib8LWmuSTy5VdcicHAicxYm215w/640?wx_fmt=png&from=appmsg#imgIndex=1)
*图注：MXFP4 采用 32 元素 + E8M0 单层缩放；NVFP4 采用 16 元素 + E4M3 局部 Scale + FP32 全局张量 Scale 的双层嵌套缩放架构。*

---

## 关联概念与实体

- 概念：[[concepts/概念_量化|概念_量化]]
- 实体：[[entities/实体_NVIDIA|实体_NVIDIA]]
- 实体：[[entities/实体_vLLM|实体_vLLM]]

---

> 📎 **物理文献**：[[raw/articles/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md]]
