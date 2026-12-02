---
type: "source"
tags: ["Infra/gpu", "Infra/serving", "LLM/inference"]
summary: "从算术廉价而搬运昂贵的底层硬件不对称性出发，系统解析 GPU 的 SIMT/Warp 零成本延迟掩盖、四级存储阶梯与 SM 物理拓扑、算力强度与 Roofline 平衡阈值（H100 295 vs H200 206 ops/byte），量化推导 70B 模型 Decode 阶段 1 op/byte（~24 tok/s）的带宽瓶颈，并将批处理、算子融合、FlashAttention、量化与合并访存统一归纳为算存比优化法则"
sources: ["raw/articles/How a GPU Actually Works.md"]
updated: "2026-12-02"
---

# 来源摘要：How a GPU Actually Works

## 来源元信息
- **标题**：How a GPU Actually Works
- **作者**：Avi Chawla (Daily Dose of Data Science)
- **发布日期**：2026-08-18（2026-11-19 邮件重推标题：*GPU architecture, clearly explained*）
- **原文链接**：https://www.dailydoseofds.com/p/how-a-gpu-actually-works/
- **上游物理归档**：`raw/articles/How a GPU Actually Works.md`

---

## 核心要点提炼

1. **核心不对称性与算力-带宽鸿沟（The Fundamental Asymmetry）**：
   - 现代硬件体系中，“执行算术运算极其廉价，而搬运参与运算的数据极其昂贵”。若将算术单元比作车间里成千上万张工作台（Workbenches），数据存放在仓库（Warehouse），连接两者的唯一走廊就是 **内存带宽（Memory bandwidth）**；工作台消耗物料的速度远快于走廊运送速度，单纯增加工作台毫无意义。
   - 过去几代硬件加速器中，浮点算力峰值的增长速度数倍于内存带宽增长。每一代新芯片都能执行多得多的计算，但获取数据的通道拓宽十分有限，导致算存失衡随硬件演进持续加剧，规格表上的峰值算力（Peak TFLOPS）越来越无法预测真实性能。
   - 任何系统级优化技术的本质，都是为了在每次遍历内存总线时榨取更多的有效计算。

![车间工作台（算术单元）与走廊（内存带宽）的不对称性示意](https://pbs.twimg.com/media/HPm3xM9bMAAi8a7?format=jpg&name=small)

2. **SIMT 架构、Warp 锁步执行与零成本延迟掩盖（Latency Hiding）**：
   - 与 CPU 耗费大量晶体管用于单线程乱序执行、复杂分支预测及深层缓存不同（高端服务器 CPU 同时推进数百个线程），GPU 针对“数百万数据元素执行相同指令”的图形与张量特征，大幅削减控制逻辑，将芯片面积全力投入算术逻辑单元（ALU），在相近功耗预算下每个时钟周期可推进数万个线程，构成 [[concepts/概念_AI硬件加速芯片架构|SIMT（单指令多线程）架构]]。
   - 硬件以 **32 个线程**组成的 **Warp** 为不可分割的调度原子，锁步移动并共享单一指令发射器。若 Warp 内部存在数据驱动的分支分歧（Warp Divergence），不同路径必须串行依次执行并关闭非活动线程使其空转，总耗时等于两条分支耗时之和（不同 Warp 走不同分支则完全免费）。
   - **GPU 并不缩短访存等待，而是通过调度使等待隐形**：单个 SM 可常驻多达 **64 个 Warps**（每周期仅执行其中 1 个）。当当前执行的 Warp 发起访存请求进入等待（Stall）时，硬件调度器无需像 CPU 那样耗费数百周期保存/恢复状态，而仅需更改指针指向片上专属寄存器中已就绪的另一个 Warp，切换仅耗时 **1 个时钟周期（1 Tick）**。
   - **监控利用率陷阱**：面板上的“GPU 利用率 100%”往往只反映芯片上有工作被调度，而非算术单元是否在做有效计算；因等待数据而饥饿停顿的 GPU 在监控上与满吞吐运行的 GPU 看起来完全一样。

![CPU 复杂控制核心与 GPU 共享控制器驱动成千上万简单算术单元的结构对比](https://pbs.twimg.com/media/HPm4CaGaoAA59W-?format=jpg&name=small)

![Warp 调度器在访存停顿时单周期零成本切换就绪 Warp 以掩盖延迟](https://pbs.twimg.com/media/HPm4f6lbUAAvyqU?format=jpg&name=small)

3. **四级存储阶梯与 SM 物理拓扑布局（The Memory Ladder & SM Layout）**：
   - 两类访存代价中，**延迟（Latency）** 可靠多 Warp 并发掩盖，而 **带宽（Bandwidth）** 没有任何机制可掩盖，是性能硬天花板。
   - GPU 划分为约上百个独立的 **流式多处理器（SM）**，工作以 **线程块（Thread Block，最大允许 1024 线程 = 32 Warps）** 分配给单个 SM 驻留至完成（例如 250 线程仍分配 8 个 Warp，末尾 Warp 6 条通道空转）。四级存储由近及远如下：
     1. **线程级私有寄存器（Register File）**：每个 SM 私有、近乎瞬时访问。反直觉特征是全芯片寄存器总容量接近 L2 Cache，专门用于停放数万个半完成线程的状态以实现单周期切换；
     2. **片上暂存/共享内存（Shared Memory / L1 Cache）**：位于每个 SM 内部，容量数百 KB，同一 Thread Block 内低成本共享并由开发者显式控制生命周期；
     3. **全芯片共享 L2 缓存**：位于所有 SM 下方，容量数十 MB，由硬件自动管理；
     4. **全局主存（HBM / VRAM）**：位于芯片物理封装外部，容量数十至上百 GB，存放模型权重、[[concepts/概念_KV_Cache_键值缓存|KV Cache]] 与激活值，延迟比寄存器高数百倍且带宽成为全局硬上限。

![GPU 四级存储阶梯（距离与容量变化）](https://pbs.twimg.com/media/HPm40SnaMAE7sq8?format=jpg&name=small)

![SM 内部私有存储（寄存器、Shared Memory/L1）与全芯片共享 L2、片外 HBM 的物理拓扑](https://pbs.twimg.com/media/HPm5KRkbUAAGiOG?format=jpg&name=small)

4. **算力强度与 Roofline 性能模型平衡点（Arithmetic Intensity & Roofline Model）**：
   - 算力强度（Arithmetic Intensity / Work per Byte）定义为每从主存读取 1 字节所执行的浮点运算次数（FLOPs / Byte）。例如逐元素数组乘 2 对每个读取值仅使用 1 次，而 $1024 \times 1024$ 矩阵乘法单次读取可撬动上千次运算。
   - 硬件平衡分界点由 $\text{Peak FLOPS} / \text{Memory Bandwidth}$ 决定。以 [[entities/实体_NVIDIA|NVIDIA]] H100 SXM5（密集 BF16 **989 TFLOPS**，**3.35 TB/s** 显存带宽）为例，平衡阈值约为 **295 ops/byte**（16-bit 现代数据中心 GPU 约 ~300 ops/byte）；**H200** 保持相同计算裸片（989 TFLOPS）并将显存带宽提升至 **4.8 TB/s**，平衡阈值降至 **206 ops/byte**。
   - 在 [[concepts/概念_Roofline模型与算力强度|Roofline 模型]] 中，低于平衡点即为**内存带宽受限（Memory-bound）**，增加算力无济于事；高于平衡点才为**计算受限（Compute-bound）**。

![Roofline 模型：内存带宽受限斜坡与算力峰值天花板及平衡拐点](https://pbs.twimg.com/media/HPm8KJraEAA9qhB?format=jpg&name=small)

5. **大模型自回归生成的极端访存瓶颈（The 1 Op/Byte Dilemma）**：
   - 在 [[concepts/概念_LLM推理两阶段|自回归解码（Decode）]] 阶段，每生成 1 个 token 必须对全模型权重进行一次完整的前向加载。
   - 以 **70B 参数模型**在 16-bit（BF16）精度为例：模型权重占用 **140 GB**；产生 1 个 token 时每个参数执行 1 次乘法与 1 次加法（共 2 次运算），总计算量约为 **1400 亿次浮点运算（140 GFLOPs）**。
   - 运算量与访存量之比为 $140\text{ GFLOPs} / 140\text{ GB} = \mathbf{1\text{ op/byte}}$，比硬件平衡线（~300 ops/byte）**低整整 300 倍**。
   - Batch Size = 1 且显存带宽 **3.3 TB/s（3,300 GB/s）** 时，理论生成延迟下限仅取决于权重加载时间：$140\text{ GB} / 3300\text{ GB/s} \approx \mathbf{42\text{ ms/token}}$（即吞吐硬上限约 **24 tokens/s**）。相反，Prefill 阶段一次性并行计算 Prompt 所有 tokens，权重在序列长度上完全复用，天然落在计算受限区。

![单权重乘加计算（2 ops）与 70B 模型 16-bit 权重读取（140 GB）推导 1 op/byte](https://pbs.twimg.com/media/HPnAoHBaYAAArix?format=jpg&name=small)

![70B 模型在 3.3 TB/s 带宽下的 42ms/token（~24 tokens/s）生成速率上限推导](https://pbs.twimg.com/media/HPm8UXSbUAAtqe0?format=jpg&name=small)

6. **优化技术的统一归类（算存比移动的两大途径）**：
   - **提升每次读取的计算收益（Increase Work per Fetch）**：
     - **批处理（[[concepts/概念_连续批处理|Batching / Continuous Batching]]）**：并发处理多个请求共享单次权重加载（如 10 并发将算力强度提升 10 倍），16-bit 精度下需约 **300 个并发序列**才能将自回归解码推入计算受限区；
     - **分块计算（Tiling）**：将数据切块加载至片上 Shared Memory 进行高阶复用。
   - **直接减少访存搬运字节（Decrease Bytes Fetched）**：
     - **算子融合（Operator Fusion）**：将 3 个连续 Element-wise 操作单独运行需 3 读 3 写共 **6 次**主存往返；融合为单算子后中间值留在片上寄存器，仅需 **1 读 1 写**，主存流量直接削减 **2/3（66.7%）**；
     - **[[concepts/概念_FlashAttention_快速注意力|FlashAttention]]**：利用 SRAM Tiling 和在线 Softmax，避免将 $N \times N$ 注意力矩阵写入和重读 HBM；
     - **低精度量化（[[concepts/概念_量化|Quantization]]）**：将权重从 16-bit 降至 8-bit 或 4-bit，直接将每次生成需搬运的显存字节削减 50%–75%（如 70B 权重从 140 GB 降至 **70 GB**），使单序列生成理论上限从 **~24 tok/s 翻倍至 ~48 tok/s**；
     - **连续合并访存（Memory Coalescing）**：硬件按固定大小数据块提取内存，保证 Warp 内 32 个线程访问连续地址以充分利用带宽；非对齐或跨步访问会导致实际抓取数据量膨胀至所需数据的 **8 倍**。

![批处理通过跨并发请求共享权重读取将算力强度成倍推高](https://pbs.twimg.com/media/HPm9J_aaEAA7xQ2?format=jpg&name=small)

![合并访存（相邻地址落入同一内存块）与散乱访存（引发高达 8 倍冗余带宽浪费）对比](https://pbs.twimg.com/media/HPnBO5AaQAEtllW?format=jpg&name=small)

7. **三态性能诊断法则（Diagnostic Triad）与调度开销**：
   - **Memory-bound**：显存带宽接近峰值，计算单元空闲。优化手段为增大 Batch Size、量化、算子融合与紧凑数据排布；
   - **Compute-bound**：计算单元接近峰值，带宽充足。优化方向为更低精度算术单元（如 FP8 Tensor Core）、优化算法或升级硬件；
   - **Overhead-bound**：算力与带宽利用率均远低于上限，表现为 **GPU 空闲而 CPU 满载**。通常由于 CPU 发射大量小算子（Kernel Launch / Dispatch）的开销超过了 GPU 执行时间，需通过合并大算子或捕获序列一次性重放（如 CUDA Graph）解决。

---

## 关键引文

> "Doing arithmetic is cheap. Fetching the numbers to do arithmetic on is expensive."

> "A GPU does not make waiting shorter. It makes waiting invisible... On a GPU, every resident warp's state is already parked on the chip in dedicated storage. Switching means pointing at a different set of storage. It takes one tick."

> "Put the two together. 140 billion operations funded by 140 GB of traffic, which is 1 operation per byte. The break-even threshold was around 300. Serving a single request puts you roughly three hundred times below it."

> "140 gigabytes of weights, and 3,300 gigabytes arriving every second, which works out to 0.042 seconds to read the weights once. Call it 42 milliseconds... So roughly 24 tokens per second, and no amount of software cleverness moves that floor."

---

## 关联页面与实体图谱

- **核心概念**：
  - [[concepts/概念_AI硬件加速芯片架构|概念_AI硬件加速芯片架构]]（GPU SIMT 结构、32 线程 Warp 锁步执行、分支发散与四级存储阶梯）
  - [[concepts/概念_Roofline模型与算力强度|概念_Roofline模型与算力强度]]（算力强度定义、H100 295 vs H200 206 ops/byte 平衡阈值与三态瓶颈诊断）
  - [[concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]（Prefill 计算受限 vs Decode 1 op/byte 带宽受限与 24 tok/s 下限）
  - [[concepts/概念_连续批处理|概念_连续批处理]]（通过高并发请求重叠提升 Work per Byte，~300 并发达到 16-bit 平衡点）
  - [[concepts/概念_FlashAttention_快速注意力|概念_FlashAttention]]（片上 SRAM Tiling 避免中间注意力矩阵回写 HBM）
  - [[concepts/概念_量化|概念_量化]]（16-bit 转 8-bit 使 70B 权重减半至 70GB、理论上限从 24 翻倍至 48 tok/s）
  - [[concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]（推理阶段驻留 HBM 的核心动态显存对象）
- **核心实体**：
  - [[entities/实体_NVIDIA|实体_NVIDIA]]（H100 SXM5 与 H200 硬件性能规格与算存平衡点演进）

---

> 📎 **物理文献**：[[raw/articles/How a GPU Actually Works.md]]
