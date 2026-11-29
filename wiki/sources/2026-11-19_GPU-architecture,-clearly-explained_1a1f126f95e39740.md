---
type: "source"
tags: ["Infra/gpu", "Infra/serving", "LLM/inference"]
summary: "从算术廉价而搬运昂贵的底层硬件不对称性出发，系统解析 GPU 的 SIMT/Warp 零成本延迟掩盖、四级存储阶梯与 SM 物理布局、算力强度与 Roofline 平衡阈值（H100 295 vs H200 206 ops/byte），量化推导 70B 模型 Decode 阶段 1 op/byte（~24 tok/s）的带宽瓶颈，并将批处理、算子融合、FlashAttention、量化与合并访存统一归纳为算存比优化法则"
sources: ["raw/articles/2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md"]
updated: "2026-11-29"
---

# 来源摘要：GPU architecture, clearly explained

## 来源信息
- **标题**：GPU architecture, clearly explained
- **作者**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **发布时间**：2026-11-19（邮件主题：*GPU architecture, clearly explained*）
- **原文链接**：https://www.dailydoseofds.com/p/how-a-gpu-actually-works/
- **内容层级**：`web_canonical`
- **物理文献**：`raw/articles/2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md`

---

## 核心要点

1. **核心硬件不对称性与持续扩大的算存鸿沟（One Asymmetry Explains Almost Everything）**：
   - **算术廉价，搬运昂贵**：现代硬件最核心的物理事实是“执行算术运算很便宜，而获取参与运算的数据很昂贵”。若将算术单元比作车间里成千上万张工作台（Workbenches），数据存放在仓库（Warehouse），连接两者的唯一走廊就是 **内存带宽（Memory bandwidth）**。工作台消耗物料的速度远快于走廊运送速度，单纯增加工作台毫无意义。
   - **代际失衡加剧**：在近几代硬件加速器中，算术吞吐能力的增长速度比内存带宽快数倍。算存失衡随硬件迭代愈发严重，减少数据搬运的技术价值随时间递增，而规格表上的峰值算力（Peak TFLOPS）越来越无法预测真实性能。

![车间工作台（算术单元）与走廊（内存带宽）的不对称性示意](https://pbs.twimg.com/media/HPm3xM9bMAAi8a7?format=jpg&name=small)

2. **SIMT 架构、Warp 锁步执行与分支发散（Thousands of Simple Units & Warp Divergence）**：
   - **CPU vs GPU 的硅片面积押注**：CPU 围绕“让单条指令序列尽快完成”构建，将绝大部分芯片面积花在大缓存、分支预测与乱序执行逻辑上，高端服务器 CPU 同时推进数百个线程；GPU 则针对图形像素与神经网络张量“数百万数据元素执行完全相同短程序”的特性，砍掉绝大多数控制逻辑，将省下的面积全部换成算术单元，在相近功耗预算下每个时钟周期可推进数万个线程（[[concepts/概念_AI硬件加速芯片架构|AI 硬件加速芯片架构]]）。
   - **Warp（线程束）调度原子**：硬件并非逐个调度线程，而是以 **32 个线程** 组成的固定组（称为 **Warp**）为单位锁步移动（Move in lockstep）并共享单条指令。
   - **分支发散（Warp Divergence）代价**：同一 Warp 内的 32 个线程不能对执行路径产生分歧。若代码根据数据发生条件分支（if/else），导致同一 Warp 内部分线程走路径 A、另一部分走路径 B，硬件必须**串行依次执行两条路径**，并在执行当前路径时关闭非当前路径上的线程使其空转，总耗时等于两条分支耗时之和（注：不同 Warp 走不同分支则完全免费）。

![CPU 复杂控制核心与 GPU 共享控制器驱动成千上万简单算术单元的结构对比](https://pbs.twimg.com/media/HPm4CaGaoAA59W-?format=jpg&name=small)

3. **零成本切换与延迟掩盖：让等待隐形（Making Waiting Invisible）**：
   - **延迟掩盖机制**：CPU 试图通过缓存和预测让等待不发生；GPU 则接受访存等待，但通过在芯片上加载远超单周期执行能力的工作来掩盖等待。单个计算单元（SM）可能常驻 **64 个 Warps**，而每个时钟周期（Tick）仅执行其中 1 个。当运行中的 Warp 请求主存数据发生停顿（Stall）时，调度器立即切换至另一个就绪 Warp。
   - **单周期零成本上下文切换**：CPU 切换线程需保存和恢复状态，耗时数百个时钟周期；GPU 上每个常驻 Warp 的状态都已停放在片上专属寄存器存储中，切换仅需更改指针指向，仅耗时 **1 个时钟周期（1 Tick）**。
   - **监控利用率陷阱**：监控面板中的“GPU 利用率 100%”通常只反映芯片上是否有工作被调度，而非算术单元是否在做有效计算；一个因饥饿等待数据而停顿的 GPU 在监控上与满吞吐运行的 GPU 看起来完全一样。因此 GPU 必须依靠大批量的独立并发工作（Large batch）才能真正跑满。

![Warp 调度器在访存停顿时单周期零成本切换就绪 Warp 以掩盖延迟](https://pbs.twimg.com/media/HPm4f6lbUAAvyqU?format=jpg&name=small)

4. **四级存储阶梯与 SM 物理拓扑布局（The Memory Ladder & SM Layout）**：
   - **两类访存代价**：第一类是等待延迟（Latency），硬件可通过多 Warp 并发掩盖；第二类是通道宽度即带宽（Bandwidth，每秒可移动的字节上限），没有任何机制可以掩盖，是决定性能的硬天花板。
   - **四级存储阶梯与 SM 归属**：GPU 被划分为约上百个独立的自包含机器——**流式多处理器（Streaming Multiprocessor, SM）**。工作以 **线程块（Thread Block）** 为单位分配给单个 SM 并驻留至完成（例如启动 256 线程的 Block 会被底层自动拆分为 8 个各含 32 线程的 Warp；若请求 250 线程仍分配 8 个 Warp，最后一个 Warp 有 6 条通道空转；单个 Thread Block 最大允许 **1024 个线程 = 32 个 Warps**）。四级存储由近及远如下：
     1. **寄存器文件（Register File，线程级私有存储）**：最快、访问近乎瞬时，每个 SM 私有。**反直觉特征**：全芯片所有寄存器文件加起来的总容量与 L2 缓存大致相当（区别于 CPU 的平滑金字塔），以便为成千上万个半完成状态的线程停放上下文。
     2. **共享内存与 L1 缓存（Shared Memory / L1 Cache，片上暂存器）**：附着在每个 SM 内部，容量数百 KB，同一 Thread Block 内的所有线程均可低成本共享协作，开发者在编写底层代码时可显式控制其驻留内容与生命周期。
     3. **L2 缓存（Shared Cache）**：位于所有 SM 下方，全芯片共享，容量数十 MB，由硬件自动管理。
     4. **高带宽主存（HBM / Global Memory / VRAM）**：位于计算裸片（Die）物理外部，跨内存总线连接，容量数十 GB，存放模型权重、[[concepts/概念_KV_Cache_键值缓存|KV Cache]] 与激活值，访问耗时比寄存器高数百倍。

![GPU 四级存储阶梯（距离与容量变化）](https://pbs.twimg.com/media/HPm40SnaMAE7sq8?format=jpg&name=small)

![SM 内部私有存储（寄存器、Shared Memory/L1）与全芯片共享 L2、片外 HBM 的物理拓扑](https://pbs.twimg.com/media/HPm5KRkbUAAGiOG?format=jpg&name=small)

5. **算力强度与 Roofline 模型平衡阈值（Arithmetic Intensity & The Break-Even Ratio）**：
   - **算力强度（Arithmetic Intensity / Work per Byte）**：定义为算子执行的算术运算次数除以从主存（HBM）拉取的字节数（$\text{Operations} / \text{Byte}$）。例如逐元素数组乘 2 对每个读取值仅使用 1 次（1 op/value）；而 $1024 \times 1024$ 矩阵乘法中，从第一个矩阵读取的每个值会与第二个矩阵的 1024 个值相乘，单次读取撬动上千次运算，数据复用率相差千倍。
   - **硬件收支平衡比（Break-even Ratio）**：将芯片峰值算力除以峰值显存带宽（[[concepts/概念_Roofline模型与算力强度|Roofline 模型]]）：
     - **[[entities/实体_NVIDIA|NVIDIA]] H100 SXM5**：Dense BF16 峰值算力 **989 TFLOPS**，显存带宽 **3.35 TB/s**，平衡阈值为 $989 / 3.35 \approx \mathbf{295\text{ ops/byte}}$（16-bit 精度下现代数据中心 GPU 约在 **300 ops/byte** 左右）。
     - **[[entities/实体_NVIDIA|NVIDIA]] H200**：采用与 H100 相同的计算裸片（算力仍为 **989 TFLOPS**），但显存带宽提升至 **4.8 TB/s**，平衡阈值降至 $989 / 4.8 \approx \mathbf{206\text{ ops/byte}}$。更低的阈值意味着更多工作负载能越过门槛转为计算受限（Compute-bound），解释了为何仅升级带宽就能直接加速推理。

![Roofline 模型：内存带宽受限斜坡与算力峰值天花板及平衡拐点](https://pbs.twimg.com/media/HPm8KJraEAA9qhB?format=jpg&name=small)

6. **LLM 推理两阶段的极端反差与 24 Tokens/s 理论硬下限推导**：
   - **自回归 Decode 阶段的 1 op/byte 困境**：在 [[concepts/概念_LLM推理两阶段|自回归解码（Decode）]] 中，每生成 1 个 token 需执行一次完整前向传播并读取全部模型权重一次。单个权重的作用是将 1 个输入值相乘并累加到运行总和中（1 次乘法 + 1 次加法 = **2 次运算**）。对于 **70B（700 亿）参数模型**：
     - 单 Token 算术量：$70 \times 10^9 \times 2 = \mathbf{1400\text{ 亿次运算（140 GFLOPs）}}$；
     - 单 Token 访存量（16-bit 精度，每权重 2 字节）：$70 \times 10^9 \times 2\text{ B} = \mathbf{140\text{ GB}}$；
     - **算力强度**：$140\text{ GFLOPs} / 140\text{ GB} = \mathbf{1\text{ op/byte}}$，比硬件平衡点（~300 ops/byte）**低约 300 倍**！
   - **Token 生成速率理论封顶计算**：在 Batch Size = 1 且高端 GPU 显存带宽约 **3.3 TB/s（3,300 GB/s）** 时，读取一次 140 GB 权重耗时为 $140 / 3300 \approx \mathbf{0.042\text{ s（42 ms/token）}}$，折合吞吐量上限为 $1000 / 42 \approx \mathbf{24\text{ tokens/s}}$。任何软件技巧都无法突破这一由“每 token 必读字节数 / 带宽速率”决定的物理地板。
   - **Prefill 阶段的反转**：预填充（Prefill）一次性并行处理 Prompt 中的所有 token，每次读取的权重在所有输入 token 上复用，算力强度瞬间跃升至平衡线右侧，通常属于 **计算受限（Compute-bound）**。

![单权重乘加计算（2 ops）与 70B 模型 16-bit 权重读取（140 GB）推导 1 op/byte](https://pbs.twimg.com/media/HPnAoHBaYAAArix?format=jpg&name=small)

![70B 模型在 3.3 TB/s 带宽下的 42ms/token（~24 tokens/s）生成速率上限推导](https://pbs.twimg.com/media/HPm8UXSbUAAtqe0?format=jpg&name=small)

7. **所有主流性能优化技术的统一算存比法则与三态诊断**：
   - **路径一：增加单次读取完成的计算量（Increase Work Done per Fetch）**：
     - **批处理（[[concepts/概念_连续批处理|Batching]]）**：同时处理 10 个并发请求即可将单次读取权重的算力强度提升 10 倍而无额外权重访存开销；在 16-bit 精度下，需约 **300 个并发序列** 才能将自回归生成推入 Compute-bound 区。
   - **路径二：减少需要从主存拉取的字节数（Decrease Bytes Fetched）**：
     - **算子融合（Operator Fusion）**：将 3 个连续逐元素（Elementwise）操作单独运行需 3 读 3 写共 **6 次** 主存往返；融合为单算子后中间值不出芯片，仅需 **1 读 1 写**，主存流量直接削减 **2/3（66.7%）**。
     - **片上缓存驻留与分块（Keeping Data Close / Tiling）**：[[concepts/概念_FlashAttention_快速注意力|FlashAttention]] 将注意力按分块（Tiles）加载至片上 Shared Memory 计算，避免将庞大的中间注意力矩阵写回和重读 HBM。
     - **低精度量化（[[concepts/概念_量化|Quantization]]）**：将权重从 16-bit 降至 8-bit 使每个权重体积减半（70B 模型从 140 GB 降至 **70 GB**），算力强度翻倍，单流理论生成上限从 **~24 tokens/s 翻倍至 ~48 tokens/s**（代价是潜在的精度折损）。
     - **顺序与合并访存（Memory Coalescing）**：硬件按固定大小的数据块（Fixed-size blocks）提取内存。当同一 Warp 内的线程读取相邻地址时，请求落在同几个块内，带宽被 100% 有效利用；若读取散乱地址（如沿错误轴读取矩阵），每个线程为使用几个字节而拉取整块数据，会导致实际抓取数据量膨胀至所需数据的 **8 倍**。
   - **第三类瓶颈（Overhead-bound，小作业调度开销受限）与三态定位**：CPU 准备并向 GPU 派发作业（Dispatch）存在固定耗时。若模型运行大量微小算子，派发耗时将超过计算本身，表现为 **GPU 空闲而 CPU 满载**（修复手段为合并大算子或捕获整个操作序列一次性重放，如 CUDA Graph）。通过测量实际主存带宽速率与实际浮点运算速率并与硬件峰值对比，可精确落位 **Memory-bound**（带宽近顶、算力极低）、**Compute-bound**（算力近顶、带宽未满）与 **Overhead-bound**（两者均远低于上限）。

![批处理通过跨并发请求共享权重读取将算力强度成倍推高](https://pbs.twimg.com/media/HPm9J_aaEAA7xQ2?format=jpg&name=small)

![合并访存（相邻地址落入同一内存块）与散乱访存（引发高达 8 倍冗余带宽浪费）对比](https://pbs.twimg.com/media/HPnBO5AaQAEtllW?format=jpg&name=small)

---

## 关键引文

> "Doing arithmetic is cheap. Fetching the numbers to do arithmetic on is expensive."

> "A GPU does not make waiting shorter. It makes waiting invisible... On a GPU, every resident warp's state is already parked on the chip in dedicated storage. Switching means pointing at a different set of storage. It takes one tick."

> "Put the two together. 140 billion operations funded by 140 GB of traffic, which is 1 operation per byte. The break-even threshold was around 300. Serving a single request puts you roughly three hundred times below it."

> "140 gigabytes of weights, and 3,300 gigabytes arriving every second, which works out to 0.042 seconds to read the weights once. Call it 42 milliseconds... So roughly 24 tokens per second, and no amount of software cleverness moves that floor."

---

## 关联实体与概念
- [[concepts/概念_AI硬件加速芯片架构|概念_AI硬件加速芯片架构]]（SIMT 架构、32 线程 Warp 锁步执行、分支发散与四级存储阶梯）
- [[concepts/概念_Roofline模型与算力强度|概念_Roofline模型与算力强度]]（算力强度 FLOPs/Byte、H100 295 vs H200 206 ops/byte 平衡阈值与三态瓶颈诊断）
- [[concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]（Decode 阶段 1 op/byte 带宽瓶颈与 24 tok/s 理论下限 vs Prefill 计算受限）
- [[concepts/概念_连续批处理|概念_连续批处理]]（并发序列分摊权重读取、~300 并发达到 16-bit 计算收支平衡）
- [[concepts/概念_FlashAttention_快速注意力|概念_FlashAttention_快速注意力]]（利用片上 Shared Memory 分块计算消除注意力中间矩阵 HBM 往返）
- [[concepts/概念_量化|概念_量化]]（16-bit 转 8-bit 权重使 70B 显存减半至 70GB、生成理论上限从 24 翻倍至 48 tok/s）
- [[concepts/概念_KV_Cache_键值缓存|概念_KV_Cache_键值缓存]]（驻留 HBM 的核心动态显存对象，影响长上下文访存流量）
- [[entities/实体_NVIDIA|实体_NVIDIA]]（H100 SXM5 与 H200 算力及带宽规格对比）

> 📎 **物理文献**：[[raw/articles/2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md]]
