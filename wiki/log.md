## [2026-12-17] ingest | 邮件订阅 Batch 5（2 篇）入库并归档

- `Clippings/emails/dailydoseofds/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md` → `raw/articles/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md` → `wiki/sources/2026-12-09_How-HNSW-works,-clearly-explained_1a25d342948c502c.md`（新建 `概念_HNSW_分层可导航小世界图`，联动增量更新 `概念_向量索引方法`）
- `Clippings/emails/dailydoseofds/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md` → `raw/articles/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md` → `wiki/sources/2026-12-10_The-life-of-one-request-inside-vLLM_1a261df674a13ca9.md`（联动增量更新 `实体_vLLM`、`概念_连续批处理`）
- 执行 `mail_pipeline.py reconcile` 完成账本对账（reconciled=2, ingested=101, review=0）；同步在 `wiki/index.md` 挂载新建的 2 篇 Sources 与 1 篇 Concept。

## [2026-12-17] ingest | 邮件订阅 Batch 4（2 篇）入库并归档

- `Clippings/emails/dailydoseofds/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md` → `raw/articles/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md` → `wiki/sources/2026-12-01_How-to-actually-read-an-LLM's-name_1a23401715494bfb.md`（联动增量更新 `概念_量化`、`实体_Unsloth`）
- `Clippings/emails/dailydoseofds/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md` → `raw/articles/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md` → `wiki/sources/2026-12-07_How-constrained-decoding-works_1a252bc45c676f4d.md`（联动增量更新 `概念_结构化输出`、`实体_vLLM`）
- 执行 `mail_pipeline.py reconcile` 完成账本对账（reconciled=2, ingested=99）；同步在 `wiki/index.md` 挂载新建的 2 篇 Sources。

## [2026-12-17] ingest | Clippings 顶层 Batch 3（1 篇）入库并归档

- `Clippings/Skill 路由优化实战：基于真实业务请求的 description 自进化.md` → `raw/articles/Skill 路由优化实战：基于真实业务请求的 description 自进化.md` → `wiki/sources/Skill 路由优化实战：基于真实业务请求的 description 自进化.md`（联动增量更新 `概念_Agent_Skills元工具架构`、`实体_通义千问`）
- 同步在 `wiki/index.md` 挂载新建的 1 篇 Source。

## [2026-12-17] ingest | Clippings 顶层 Batch 2（2 篇）入库并归档

- `Clippings/百万美金“掀翻”大模型牌桌！这家AI初创让搞模型不再是大厂专利.md` → `raw/articles/百万美金“掀翻”大模型牌桌！这家AI初创让搞模型不再是大厂专利.md` → `wiki/sources/百万美金“掀翻”大模型牌桌！这家AI初创让搞模型不再是大厂专利.md`（新建 `概念_PACE_渐进式自适应认知扩展`、`实体_InfiX`，联动 `概念_MoE混合专家`）
- `Clippings/终于！我们把DeepSeek超级Agent用明白了.md` → `raw/articles/终于！我们把DeepSeek超级Agent用明白了.md` → `wiki/sources/终于！我们把DeepSeek超级Agent用明白了.md`（联动增量更新 `概念_Super_Agent_超级智能体`、`实体_DeepSeek_Harness`）
- 同步在 `wiki/index.md` 挂载新建的 2 篇 Sources、1 篇 Concept 与 1 篇 Entity。

## [2026-12-17] ingest | Clippings 顶层 Batch 1（2 篇）入库并归档

- `Clippings/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md` → `raw/articles/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md` → `wiki/sources/AIInfra推理优化(12)：FP8 与 NVFP4MXFP4.md`（联动增量更新 `概念_量化`、`实体_NVIDIA`、`实体_vLLM`）
- `Clippings/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md` → `raw/articles/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md` → `wiki/sources/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md`（新建 `概念_PTC_程序化工具调用`、`实体_MiniMax_Code`、`实体_MiniMax`，联动增量更新 `概念_Harness_Engineering_宿主编排工程`、`概念_上下文工程`）
- 同步在 `wiki/index.md` 挂载新建的 2 篇 Sources、1 篇 Concept 与 2 篇 Entities。

## [2026-12-04] ingest | raw/articles/Google悄悄大改了多智能体架构！.md -> wiki/sources/Google悄悄大改了多智能体架构！.md (+ affected pages)

- 归档 `Clippings/Google悄悄大改了多智能体架构！.md` 至 `raw/articles/Google悄悄大改了多智能体架构！.md`，生成 `wiki/sources/Google悄悄大改了多智能体架构！.md`（`tags: ["AI-Agent/multi-agent", "AI-Agent/coding", "AI-Agent/context-engineering"]`），保留 2 幅原文外链架构/基准对比图并追加文末物理链接；
- 增量更新 3 个实体页（`实体_Antigravity`、`实体_Gemini`、`实体_DeepMind`）与 2 个概念页（`概念_多智能体协调`、`概念_Harness_Engineering_宿主编排工程`），0 新建实体/概念；
- 同步挂载 `wiki/index.md` 并即用即清删除 `tmp/sanitized/` 对应临时视图。

## [2026-12-03] ingest | Clippings 顶层 Batch 2（2 篇）入库并归档

- `Clippings/为什么AI只会说正确的废话，以及怎么把它逼出舒适区.md` → `raw/articles/为什么AI只会说正确的废话，以及怎么把它逼出舒适区.md` → `wiki/sources/为什么AI只会说正确的废话，以及怎么把它逼出舒适区.md`（联动更新 `实体_鸭哥`、`概念_上下文工程`）
- `Clippings/Uber 跑出单月超 100 万次 AI 技能后，发现 Markdown 技能也会腐烂和折旧.md` → `raw/articles/Uber 跑出单月超 100 万次 AI 技能后，发现 Markdown 技能也会腐烂和折旧.md` → `wiki/sources/Uber 跑出单月超 100 万次 AI 技能后，发现 Markdown 技能也会腐烂和折旧.md`（联动更新 `实体_鸭哥`、`概念_上下文工程`、`概念_Agent_Skills元工具架构`）

## [2026-12-03] ingest | Clippings 顶层 Batch 1（2 篇）入库并归档

- `Clippings/SAG2发布：新SOTA，提速7000倍，零向量，纯文件.md` → `raw/articles/SAG2发布：新SOTA，提速7000倍，零向量，纯文件.md` → `wiki/sources/SAG2发布：新SOTA，提速7000倍，零向量，纯文件.md`（联动更新 `概念_SAG_动态超边结构化检索增强生成`、`实体_Jev`）
- `Clippings/团队中共享 AI skills 的原则与方法.md` → `raw/articles/团队中共享 AI skills 的原则与方法.md` → `wiki/sources/团队中共享 AI skills 的原则与方法.md`（联动更新 `实体_鸭哥`）

## [2026-12-02] reconcile | 完成模块 2 §3 四项跨源主张对账（上下文压缩、LLM 模型路由、扩散 LLM 延迟、单模型+Skills vs 多智能体）

- **上下文压缩与 Prefix Cache 成本**（`wiki/concepts/概念_上下文工程.md`）：补齐 `100K → 10K`（Read 0.1x vs Write 1.25x，单次 +25% 且周期性重触重置缓存）算术前提，并新增跨源权衡与时间演进小节，并列呈现质量预算（Loop Engineering）、TTL/LMCache（方舟/Daily Dose）、100 万窗口 Handoff+Fork（DeepMind）与 Codex Token Budget / Antigravity Rehydration 演进。
- **动态 LLM 模型路由 ROI**（`wiki/concepts/概念_LLM模型路由.md`）：清理第 34–63 行历史残留行号前缀，新增 Manifest（2026-07 云端请求级网关下线）与 HiRoute（2026-11 本地 Turn 内锁定 + 三问裁决，异构任务 1/12 成本）的共识、分歧与成立边界。
- **扩散 LLM 端到端延迟**（`wiki/concepts/概念_扩散模型.md`）：修订 dLLMs 章节，并列呈现 2026-07 Roofline 算力强度跃迁（A100 `1 FLOP/Byte` vs `100+ FLOPs/Byte`）与 2026-11 *“Fewer steps also don't guarantee lower latency”* 约束及 Block Diffusion 局部恢复 KV Cache 机制。
- **单模型 + Skills vs 多智能体协同边界**（`wiki/concepts/概念_多智能体协调.md`）：按方案 B 补齐 4 篇缺失 `sources:`，新增 5 源（Anthropic Commerce / 千问 `1+6+19` / Anthropic Research / DeepSeek Super-agent / 腾讯 LoopForge）横向选型对比表与核心选型准则。

## [2026-12-02] merge & reconcile | 完成 3+1 组 Daily Dose of DS 存量 Source 合并去重、6 条暂缓上游来源回填与邮件账本对账

- **组 1（GPU 架构同源合并）**：将 `2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md` 的 10 幅外链图示、Thread Block/Warp 调度、算子融合与 8-bit 量化推导无损并入 `wiki/sources/How_a_GPU_Actually_Works.md`，同步去重/迁移 8 个末端页（7 概念 + `实体_NVIDIA`）与 `wiki/index.md`，删除重复 Source 与 `raw/articles/` 副本。
- **组 2（Loop Engineering 错配正文合并 + 6 条上游回填）**：将 `2026-11-19_The-four-types-of-agent-loops_1a1f126f95e39740.md` 的 8 幅外链图示与完整架构分析无损并入 `wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md`（保留 `07-14_The-four-types-of-agent-loops_19f617.md` 不动），迁移 4 个既有末端页引用并将此前暂缓的 6 条上游来源（`实体_Andrej_Karpathy`、`实体_Anthropic`、`实体_Claude_Code`、`实体_LangChain`、`实体_OpenAI`、`概念_上下文工程`）全部回填至 `06-24` 保留页，删除错配 Source 与 `raw/articles/` 副本。
- **组 3（神经网络训练优化 15 → 16 项改版合并）**：将 `2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md` 的独有引文与 3 个概念双链无损并入 `wiki/sources/2026-03-04_16-techniques-to-optimize-neural-network-training_19cba7.md`，迁移 4 个概念页引用并删除旧版 Source 与 `raw/articles/` 副本。
- **组 4（7 参数 vs Temperature 同名异文消歧）**：两篇均保留，将 `wiki/sources/2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md` 主标题与 `wiki/index.md` 描述明确标注为《What is Temperature in LLMs?（原邮件：7 LLM generation parameters）》。
- **账本与全库复验**：更新 `manifest.json` 3 条合并记录并运行 `mail_pipeline.py reconcile`（`ingested=97, rejected=37`）；复跑 `vault_lint.py lint`、`prune-orphans`（0 孤儿）与 `audit_upstream_sources.py`（实体 0 待调整、概念 0 待调整），全部零告警通过。

## [2026-12-02] merge | Mixup 训练并入数据增强

- 将旧页的 Beta 采样、批内配对及损失加权实现迁入数据增强页的 Mixup 小节，原来源《PyTorch常用代码段合集》已收录。标签平滑概念与代码合集摘要均改为直达该节。旧页移入回收站，旧文件名登记为别名，总索引移除独立条目。

## [2026-12-02] update | OCR 数据增强页扩写为数据增强通用概念

- 将 `概念_OCR数据增强` 更名为 `概念_Data_Augmentation_数据增强`，保留旧名别名及 OCR 手写金额识别案例。目标检测、Mixup 专页与通用页建立关联。
- 通过五篇 Source 说明图像变换、标注框同步、Mixup、手写识别与文本难样本增强。更新 OCR 和 PyTorch 图像增强摘要的概念入口、总索引及周报 TODO。

## [2026-12-02] lint/update | 回填 228 条实体与概念上游来源

- 按 12 月 2 日逐条预演向 26 个实体页和 83 个概念页的 `sources` 追加 228 条记录。写后逐条核验，228 条各出现一次，审计拟剔除 0 条。剩余 6 条均指向 11 月 19 日正文错配的 Agent Loops 邮件，待确认保留稿后复核。
- 全库 Lint 通过，孤儿 Source 预演为 0 篇。阈值 1 的低频预演检出实体 0 篇、概念 1 篇。OCR 数据增强概念的唯一非索引入链来自《OCR 的有效数据增强》，已列入周报待复核项。

## [2026-12-02] update | MoE 面经按技术题解隔离

- `wiki/sources/大模型面试面经_简单透彻理解MoE.md` 增补 `面试` 标签，保留 `LLM/arch/MoE`。关联区六处双链改为纯文本，文末保留唯一物理文献链接，索引条目同步登记标签。
- 复核上游预演，混合专家、专家路由门控网络及负载均衡三个概念原拟新增的面经来源均已退出。全库 Lint 通过。

## [2026-12-02] merge & prune | 执行低频实体治理（保留 GLM系列，删除 Hugo_Yang，落地 23 边界实体：14 保留+5 补链、4 并入、5 降级清理，同步 wiki/index.md）
- **核心实体裁定执行**：
  - `实体_GLM系列`：依用户指示**保留**（不向无关文章强加泛化双链）；
  - `实体_Hugo_Yang`：依用户指示**删除**，在 `wiki/sources/Vault死链治理与单向推导架构维护复盘` 中无损降级为纯文本作者信息（同步消除文末越级 `[[raw/out-blogs/...]]` 链接隐患）；
- **23 个 `--threshold 2` 边界实体按建议落地**：
  - **4 项并入核心锚点**：
    - `实体_David_Soria_Parra` → 并入 `概念_MCP协议`（更新 `MCP五大原语与Web化`，并移除 `从第一性原理深度拆解_Claude_Agent_Skill_宝玉` 中未在原文提及的误挂载链接）；
    - `实体_Albert_Gu` + `实体_Tri_Dao` → 并入 `实体_Mamba`（保留学者履历与 `实体_FlashAttention` 硬件感知联动，替换 `一文读懂Mamba_知乎` 引用）；
    - `实体_Grammarly` → 并入 `实体_Superhuman`（合并 Grammarly 7 亿美元营收/50 万应用分发护城河与 Coda+Superhuman 收购更名主线，更新 `Bundle_Unbundle视角看AI时代机会` 引用）；
  - **5 项纯单篇工具/机构降级清理**：将 `实体_Albumentations`（`OCR的有效数据增强` / `概念_OCR数据增强`）、`实体_Cohere_Rerank`（`RAG_12痛点与解决方案` / `概念_Rerank_重排序`）、`实体_Fireworks_AI`（`RL_Infra行业全景` / `概念_RLaaS_强化学习即服务`）、`实体_Mechanize`（`RL_Infra行业全景` / `概念_复制训练`）、`实体_R-FCN`（`目标检测入门_基础网络与分类定位权衡` / `概念_位置敏感检测`）无损降级还原为普通纯文本后物理删除实体页；
  - **14 项保留并补齐 5 个锚点既有来源漏链**：保留 10 个核心技术实体（`Gemma系列`、`Qwen3`、`Qwen2.5-Coder`、`SmolLM3`、`PEFT库`、`Matplotlib`、`COCO数据集`、`Mask_R-CNN`、`MobileNet`、`FPN`）与 4 个高价值机构/产品实体（`Today`、`Jina_AI`、`Dropbox`、`优图实验室`），并为已在 `sources:` 列明但正文遗漏关联双链的 `Gemma系列` / `Qwen3` / `SmolLM3`（`从DeepSeek-V3到Kimi_K2_八种现代LLM架构大比较`、`2025年七大顶流大模型架构`）、`Matplotlib`（`一行代码让matplotlib图表变高大上`）、`PEFT库`（`LLM后训练技术全景解读`）补齐双链；
- **总索引同步**：自 `wiki/index.md` 精确移除已删/已并的 10 行实体条目，同步更新 `实体_Superhuman` 与 `实体_Mamba` 条目描述。

## [2026-12-02] merge & prune | 执行低频概念治理与 5 组同义/碎片概念合并（合并 8 篇、降级清理 6 篇、基石补链 3 篇，同步 wiki/index.md）
- **5 组同义/碎片概念合并与 1 组低频概念并入（共并入并清理 8 篇）**：
  - `概念_LLM幻觉消除技术分类` → `概念_抗幻觉方法`（无损并入 32 种消除技术树、RAG 按时机分类与解码/微调方法，同步更新 `概念_LLM外在幻觉与上下文内幻觉`、`LLM_32种消除幻觉技术综述`、`大模型幻觉陷阱_AGI之路04期` 引用并补齐 `aliases`）；
  - `概念_Agent三段式记忆演进` → `概念_AI_Agent记忆策略`（无损并入三阶段对照表与三大驱动力，替换 `概念_灾难性遗忘`、`LLM Agent记忆进化路径三阶段研究综述` 引用并补齐 `aliases`）；
  - `概念_融合知识库` + `概念_统一知识图谱` → `概念_Graph_RAG_知识图谱增强检索`（收拢枫清科技跨模态联邦逻辑视图与 N 度扩展细节，清理重复双链）；
  - `概念_Skill增量收益评估` → `概念_Agent_Skill系统化评价框架`（无损并入 `With vs Without Skill` 对照实验范式，更新 `如何系统评价一个_Agent_Skill` 引用）；
  - `概念_TTS_直播数据处理管线` + `概念_TTS_韵律情感拟人化` → `概念_TTS两阶段架构`（三合一整合淘宝直播语料漏斗与显式韵律/情感控制，替换 `淘宝直播数字人_TTS语音合成技术` 引用）；
  - `概念_人与大模型协作` → `概念_AI原生思维`（并入 Gemini/GPT-5 日常协作心智原则与 `关于Nano_Banana的一些浅思` 来源，替换原文引用）；
- **核心基石概念补链保护（3 篇）**：
  - `概念_BPE_字节对编码`：在 `概念_Token切分优化` 与 `概念_Transformer架构` 中补齐双链；
  - `概念_DeepSeek_R1_训练管道`：在 `DeepSeek-R1工作原理` 与 `R1复现认知与误区` 中补齐双链；
  - `概念_SHAP模型可解释性`：在 `2026-07-03_11-most-important-plots-in-DSML_19f29f` 与 `概念_机器学习诊断分析图表` 中补齐双链；
- **纯单篇低频概念降级清理（6 篇）**：
  - 将 `概念_DPP_Cholesky分解加速`（`DPP行列式点过程`）、`概念_GTM_倒漏斗模式` / `概念_AI市场阈值解锁` / `概念_AI初创高人效模式` / `概念_研究型创始人崛起`（`100家顶尖AI初创公司的7个真相`）、`概念_Career_Capital_职业资本`（`How to Build Wealth as a Career Person`）在对应 Source 摘要页中无损降级还原为普通纯文本，删除物理文件并同步自 `wiki/index.md` 剔除共计 14 行已并/已删条目。

## [2026-12-02] ingest | raw/articles/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md & raw/articles/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md -> wiki/sources/ (+ entities/实体_Auto_Ontology, entities/实体_knowledge-wiki, entities/实体_NVIDIA, entities/实体_Anthropic, concepts/概念_Data_Agent_数据智能体, concepts/概念_Text2SQL_自然语言转SQL, concepts/概念_AI_Ready_Data_AI就绪数据, concepts/概念_LLM_Wiki范式, concepts/概念_RAG与LLM_Wiki对比, concepts/概念_Dreaming_智能体离线记忆整理, concepts/概念_多智能体协调, wiki/index.md)
- **Batch 1 剪藏文献归档与来源摘要创建**：
  - 录入《NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent》（winkrun / AI工程化），物理归档至 `raw/articles/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md`，创建 `wiki/sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md`（`tags: ["CaseStudy/data-agent", "AI-Agent/tool-calling", "RAG/retrieval"]`）及实体页 `wiki/entities/实体_Auto_Ontology.md`，保留原文 3 幅公网外链图示；
  - 录入《传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍》（翻斗花园二蛋），物理归档至 `raw/articles/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md`，创建 `wiki/sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md`（`tags: ["RAG/retrieval", "AI-Agent/memory", "AI-Agent/multi-agent", "AI-Agent/context-engineering"]`）及实体页 `wiki/entities/实体_knowledge-wiki.md`，保留原文 5 幅公网外链图示；
  - 提炼完成后已即时物理清理 `tmp/sanitized/` 对应临时视图；
- **联动深化既有页面（9 页）与总索引挂载**：
  - 更新 `entities/实体_NVIDIA`、`entities/实体_Anthropic`、`concepts/概念_Data_Agent_数据智能体`、`concepts/概念_Text2SQL_自然语言转SQL`、`concepts/概念_AI_Ready_Data_AI就绪数据`、`concepts/概念_LLM_Wiki范式`、`concepts/概念_RAG与LLM_Wiki对比`、`concepts/概念_Dreaming_智能体离线记忆整理`、`concepts/概念_多智能体协调`；
  - `wiki/index.md` 同步挂载 2 篇新增 Source 摘要页与 2 篇新增 Entity 页。

## [2026-12-02] ingest | raw/articles/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md -> wiki/sources/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md (+ concepts/概念_LLM_Wiki范式, concepts/概念_渐进式披露, wiki/index.md)
- **Batch 2 剪藏文献归档与来源摘要创建**：
  - 录入《基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践》（乔羽、青忻、达一 / 千问AI平台），物理归档至 `raw/articles/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md`，创建 `wiki/sources/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md`（`tags: ["AI-Agent/coding", "AI-Agent/context-engineering", "RAG/retrieval"]`），拆解 LiveX Wiki 四维度技术选型、域-场景-知识三层建模、5 步渐进披露消费与回源核验协议、Git 自更新/自审查治理及两批端到端生码/路由测评结果，保留原文 3 幅核心架构与测评外链图示；
  - 提炼完成后已即时物理清理 `tmp/sanitized/` 对应临时视图；
- **联动深化既有概念（0 新建，全量复用既有页面）**：
  - `concepts/概念_LLM_Wiki范式`：补齐 `aliases`，追加来源并新增“工程化演进：企业级 Coding Agent 落地（LiveX Wiki 实践）”专节；
  - `concepts/概念_渐进式披露`：补齐 `aliases`，追加来源并补充企业级 Coding Agent 5 步渐进披露消费协议；
- **总索引挂载**：`wiki/index.md` 同步挂载新增 Source 摘要页。

## [2026-11-30] ingest | Clippings/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md -> raw/articles/ -> wiki/sources/ (+ entities/实体_Antigravity, entities/实体_Codex, concepts/概念_多智能体协调, wiki/index.md)
- **Batch 2 剪藏文献归档与来源摘要创建**：
  - 录入《反重力 /swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂》（翻斗花园二蛋），物理归档至 `raw/articles/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md`，创建 `wiki/sources/反重力 swarm 怎么用？和 Agent Team 差在哪，还能把 Codex 编成工蜂.md`（`tags: ["AI-Agent/multi-agent", "AI-Agent/coding"]`），拆解 Antigravity 四种多 Agent 模式、`/swarm` 三文件共享黑板与 0 Token 休眠机制、与 Agent Team 差异、五条工程护栏及 Codex CLI 薄壳工蜂编排，保留原文 4 幅架构对比外链图示；
  - 提炼完成后已即时物理清理 `tmp/sanitized/` 对应临时视图；
- **联动深化既有概念与实体（0 新建，全量复用既有页面）**：
  - `entities/实体_Antigravity`：追加来源与 `AI-Agent/multi-agent` 标签，新增“多智能体并发协作体系与 `/swarm` 黑板架构”专节；
  - `entities/实体_Codex`：追加来源，新增“跨工具多智能体编排：作为 Antigravity `/swarm` 外部工蜂”专节；
  - `concepts/概念_多智能体协调`：追加来源并补充“共享黑板 vs 任务单+私信信箱”协作通信底座对比；
- **总索引挂载**：`wiki/index.md` 同步挂载新增 Source 摘要页。

## [2026-11-30] ingest | Clippings/AI应用后训练纯幽默.md & Clippings/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_Fine_Tuning_模型微调, concepts/概念_上下文工程, concepts/概念_CLAUDE.md最佳实践, entities/实体_Gemini, entities/实体_DeepMind, wiki/index.md)
- **Batch 1 剪藏文献归档与来源摘要创建**：
  - 录入《AI应用后训练纯幽默》（葬AI / 小泽），物理归档至 `raw/articles/AI应用后训练纯幽默.md`，创建 `wiki/sources/AI应用后训练纯幽默.md`（`tags: ["LLM/training/post-train", "LLM/training/RL", "Infra/serving"]`），拆解创意模型与设计 Agent 后训练失败复盘、十倍推理成本陷阱及应用侧后训练成立的唯二条件；
  - 录入《Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯》（翻斗花园二蛋转述 Philipp Schmid 原文），物理归档至 `raw/articles/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md`，创建 `wiki/sources/Google DeepMind 资深工程师建议：换用 Gemini 4 Neon 后，改掉这 5 个旧习惯.md`（`tags: ["AI-Agent/context-engineering", "AI-Agent/coding", "AI-Agent/prompt-engineering"]`），梳理强推理模型下的五层上下文减法并保留原文 3 幅公网架构/流程外链图示；
  - 提炼完成后已即时物理清理 `tmp/sanitized/` 对应临时视图；
- **联动深化既有概念与实体（0 新建，全量复用既有页面）**：
  - `concepts/概念_Fine_Tuning_模型微调`：追加来源并补充 AI 应用侧盲目后训练的经济性与高阶用户稳定性陷阱；
  - `concepts/概念_上下文工程`：追加来源并新增“强推理模型时代的上下文减法原则（Gemini 4 Neon 五层实践）”专节；
  - `concepts/概念_CLAUDE.md最佳实践`：追加来源并补充强推理模型下的 `GEMINI.md` / `AGENTS.md` 规则减法演进；
  - `entities/实体_Gemini` & `entities/实体_DeepMind`：追加来源并补充 Gemini 4 Neon（1M 窗口、强推理上下文减法实践）相关进展；
- **总索引挂载**：`wiki/index.md` 同步挂载 2 篇新增 Source 摘要页。

## [2026-11-29] ingest | Clippings/emails/dailydoseofds/2026-11-27_A-memory-efficient-technique-to-train-large-models_1a21f0be136fb132.md & 2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_激活值重计算, concepts/概念_神经网络训练优化综述, concepts/概念_LLM文本生成解码策略, wiki/index.md)
- **Batch 4 邮件订阅文献归档与来源摘要创建**：
  - 录入 Daily Dose of DS《A memory-efficient technique to train large models》（`email_fallback`），物理归档至 `raw/articles/2026-11-27_A-memory-efficient-technique-to-train-large-models_1a21f0be136fb132.md`，创建 `wiki/sources/2026-11-27_A-memory-efficient-technique-to-train-large-models_1a21f0be136fb132.md`（`tags: ["LLM/training", "Infra/gpu", "DeepLearning"]`），拆解激活值重计算分段丢弃与反向重计算三步机制、$\sqrt{M}$ 显存节省与 15%–25% 运行时间开销权衡及 `checkpoint_sequential` 实现，保留原文 7 幅原理与代码外链图示；
  - 录入 Daily Dose of DS《7 LLM generation parameters》（`web_canonical`，官网 URL slug `what-is-temperature-in-llms`），物理归档至 `raw/articles/2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md`，创建 `wiki/sources/2026-11-27_7-LLM-generation-parameters_1a21f0be136fb132.md`（`tags: ["LLM/inference", "LLM/arch", "DeepLearning"]`），解析传统分类确定性 $\arg\max$ 与 LLM 全词表 Softmax 概率采样（0.86 概率示例）的本质差异、Temperature 对 Softmax 分布的重塑（低温近似 `max` vs 高温近似均匀分布）及 `temperature=0` 多线程竞态非确定性边界，保留原文 5 幅核心原理外链图示；
  - 执行 `uv run scripts/mail_pipeline.py reconcile` 完成最后 2 篇邮件文章对账回写（全量待审邮件文章 `review=0, ingested=100`），并清空 `tmp/sanitized/` 临时视图；
- **联动深化既有概念（0 新建，全量复用既有核心概念并补齐 aliases）**：
  - `concepts/概念_激活值重计算`：Frontmatter 补齐完备 `aliases`（`Activation Checkpointing`、`Gradient Checkpointing`、`梯度检查点` 等）并追加 `LLM/training` 标签与新来源，正文新增“核心工作机制与实现”章节（两大理论前提、分段保存与按需重计算三步流程、`checkpoint_sequential` 实现）及 15%–25% 运行时间开销与增大 Batch Size 对冲机制；
  - `concepts/概念_神经网络训练优化综述`：Frontmatter 补齐 `aliases` 并追加新来源，正文“激活值重计算”条目增补分段重计算机制、15%–25% 耗时增加与增大 Batch Size 对冲细节；
  - `concepts/概念_LLM文本生成解码策略`：Frontmatter `aliases` 增补 `Temperature`、`LLM Generation Parameters` 并追加新来源，正文增补传统分类确定性预测与 LLM 词表概率采样（0.86 示例）对比、低温近似 `max` 与高温近似均匀分布（极高温退化为乱码）机理、`temperature=0` 下多线程竞态条件导致的工程非确定性边界，以及七大核心生成控制参数全景汇总；
- **总索引挂载**：`wiki/index.md` 同步挂载 2 篇新增 Source 摘要页。

## [2026-11-29] ingest | Clippings/emails/dailydoseofds/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md & 2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_PPO_近端策略优化, concepts/概念_GRPO_群组相对策略优化, concepts/概念_Verifiable_Reward_可验证奖励机制, concepts/概念_Agent完整轨迹评估, concepts/概念_LLM应用评估体系, wiki/index.md)
- **Batch 3 邮件订阅文献归档与来源摘要创建**：
  - 录入 Daily Dose of DS《16 policy optimization methods for LLM training》（`email_fallback`），物理归档至 `raw/articles/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md`，创建 `wiki/sources/2026-11-26_16-policy-optimization-methods-for-LLM-training_1a21533ffb66ded3.md`（`tags: ["LLM/training/RL", "LLM/training/post-train"]`），完整结构化拆解 16 种策略优化方法（REINFORCE、PPO、RLOO、REINFORCE++、GRPO、Dr. GRPO、DAPO、GSPO、CISPO、SAPO、ReMax、OPO、GMPO、LitePPO、VAPO、VinePPO）并保留原文 18 幅原理图示；
  - 录入 Daily Dose of DS《How to test Agents using Agents》（`email_fallback`），物理归档至 `raw/articles/2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md`，创建 `wiki/sources/2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md`（`tags: ["AI-Agent/coding", "AI-Agent/multi-agent", "Skill/python"]`），梳理 CrewAI + LangWatch Scenario + PyTest 三角色仿真评估管线并保留原文 5 幅流程与代码图示；
  - 执行 `uv run scripts/mail_pipeline.py reconcile` 完成 2 篇邮件文章对账回写（状态更新为 `ingested`），并清空 `tmp/sanitized/` 临时视图；
- **联动深化既有概念（0 新建，全量复用既有核心概念并补齐 aliases）**：
  - `concepts/概念_PPO_近端策略优化`：Frontmatter `aliases` 增补 `VAPO`、`VinePPO`、`LitePPO`，正文增补 Critic 基线数值示例（预测 0.4、实得 1，优势 +0.6）以及 LitePPO（组均值对比+全局 Batch 标准差缩放）、VAPO（长推理 Critic 增强）、VinePPO（中间推理状态多分支续写采样）三大衍生变体对比；
  - `concepts/概念_GRPO_群组相对策略优化`：Frontmatter `aliases` 增补 `Dr. GRPO`、`DAPO`、`GSPO`、`CISPO`、`SAPO`、`GMPO`、`RLOO`、`REINFORCE++`、`ReMax`，正文增补组相对数值示例（`[1,0,0,0]` 减均值 `0.25` 得 `+0.75/-0.25`）及免 Critic 策略优化与重要性采样比率控制 10 大演进方法对比矩阵；
  - `concepts/概念_Verifiable_Reward_可验证奖励机制`：增补终局通过测试（奖励 1）无法证明中间步骤有效性的信用分配盲区，以及防止模型钻弱验证器/不完备测试漏洞的未见问题检验准则；
  - `concepts/概念_Agent完整轨迹评估` & `concepts/概念_LLM应用评估体系`：Frontmatter `aliases` 增补 `LangWatch Scenario` / `Agent Simulation Testing`，正文增补基于 CrewAI + LangWatch Scenario（`AgentAdapter` / `scenario.run`）+ PyTest 的三角色（被测 Agent / User Simulator Agent / Judge Agent）多轮交互仿真测试与隐式约束澄清盲区（`<4 hrs away`）发现机制；
- **总索引挂载**：`wiki/index.md` 同步挂载 2 篇新增 Source 摘要页。

## [2026-11-29] ingest | Clippings/emails/dailydoseofds/2026-11-19_The-four-types-of-agent-loops_1a1f126f95e39740.md & 2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_Loop_Engineering循环工程, concepts/概念_Harness_Engineering_宿主编排工程, concepts/概念_Context_Rot_上下文衰退, concepts/概念_KV_Cache_键值缓存, concepts/概念_PagedAttention_分页注意力, entities/实体_SGLang, entities/实体_NVIDIA, entities/实体_AutoResearch, wiki/index.md)
- **Batch 2 邮件订阅文献归档与来源摘要创建**：
  - 录入 Daily Dose of DS《The four types of agent loops》（`web_canonical`，官网对应 `loop-engineering-clearly-explained`），物理归档至 `raw/articles/2026-11-19_The-four-types-of-agent-loops_1a1f126f95e39740.md`，创建 `wiki/sources/2026-11-19_The-four-types-of-agent-loops_1a1f126f95e39740.md`（`tags: ["AI-Agent/coding", "AI-Agent/context-engineering", "AI-Agent/tool-calling"]`），保留原文 8 幅架构与闭环外链图示；
  - 录入 Daily Dose of DS《KV cache-aware load balancing, clearly explained》（`email_fallback`），物理归档至 `raw/articles/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md`，创建 `wiki/sources/2026-11-25_KV-cache-aware-load-balancing,-clearly-explained_1a21037236520600.md`（`tags: ["Infra/serving", "LLM/inference"]`），保留原文 7 幅架构与评分对比外链图示；
  - 执行 `uv run scripts/mail_pipeline.py reconcile` 完成 2 篇邮件文章对账回写（状态更新为 `ingested`），并清空 `tmp/sanitized/` 临时视图；
- **联动深化既有概念与实体（0 新建，全量复用既有页面并补齐 aliases）**：
  - `concepts/概念_Loop_Engineering循环工程`：增补 LangChain Doom Loop 检测中间件、Anthropic 工具选型确定性法则与 Vercel 精简工具提效实证、工程师三大核心交付物（Goal/Loop with Brakes/Verifier）及五步渐进落地路径；
  - `concepts/概念_Context_Rot_上下文衰退`：Frontmatter `aliases` 增补 `Doom Loop` / `末日死循环`，正文增补多轮循环中 Context Rot 诱发错误决策并产生更多噪音的 Doom Loop 负反馈螺旋；
  - `concepts/概念_KV_Cache_键值缓存`：Frontmatter `aliases` 增补 `KV Cache-Aware Load Balancing` / `KV感知负载均衡`，正文新增“多副本集群中的 KV Cache 感知负载均衡”小节，详述块级前置上下文哈希链失效机理、Prefill 节省与排队拥塞综合代价评分（Replica 1 得分 7 vs Replica 2 得分 8 vs Replica 3 得分 15）、SGLang v0.4 近似缓存视图（命中率 20%→75%，吞吐 82,665→158,596 tok/s，1.9x）及路由与张量传输边界；
  - `concepts/概念_PagedAttention_分页注意力`：增补前置上下文链式块哈希失配机理（`A->B->C` 改 `X->B->C` 导致 B/C 失配）与跨副本 KV 感知路由延伸；
  - `concepts/概念_Harness_Engineering_宿主编排工程`、`entities/实体_SGLang`、`entities/实体_NVIDIA`（增补 NVIDIA Dynamo 缓存感知路由）、`entities/实体_AutoResearch`：同步追加新来源并增补对应实证要点；
- **总索引挂载**：`wiki/index.md` 同步挂载 2 篇新增 Source 摘要页。

## [2026-11-29] ingest | Clippings/emails/dailydoseofds/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md & 2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_扩散模型, concepts/概念_AI硬件加速芯片架构, concepts/概念_Roofline模型与算力强度, concepts/概念_LLM推理两阶段, concepts/概念_KV_Cache_键值缓存, concepts/概念_连续批处理, concepts/概念_FlashAttention_快速注意力, concepts/概念_量化, concepts/概念_推测解码, concepts/概念_Transformer架构, entities/实体_NVIDIA, wiki/index.md)
- **Batch 1 邮件订阅文献归档与来源摘要创建**：
  - 录入 Daily Dose of DS《Autoregressive LLMs vs. diffusion LLMs, clearly explained》，探测官网无独立长文后保留 `email_fallback`，物理归档至 `raw/articles/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md`，创建 `wiki/sources/2026-11-17_Autoregressive-LLMs-vs.-diffusion-LLMs,-clearly-explained_1a1ebe3609f91a85.md`（`tags: ["LLM/arch", "LLM/inference"]`），保留原文核心对比示意图；
  - 录入 Daily Dose of DS《GPU architecture, clearly explained》（`web_canonical`），物理归档至 `raw/articles/2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md`，创建 `wiki/sources/2026-11-19_GPU-architecture,-clearly-explained_1a1f126f95e39740.md`（`tags: ["Infra/gpu", "Infra/serving", "LLM/inference"]`），保留原文 10 幅架构与推导外链图示；
  - 执行 `uv run scripts/mail_pipeline.py reconcile` 完成 2 篇邮件文章对账回写（状态更新为 `ingested`），并清空 `tmp/sanitized/` 临时视图；
- **联动深化既有概念与实体（0 新建，全量复用并补齐 aliases）**：
  - `concepts/概念_扩散模型`：增补 Masked Diffusion 双向注意力多位置并行去噪、置信度采样渐进填充、Block Diffusion 跨已完成块 KV 缓存复用，以及“更少步数不自动等于更低延迟”的工程权衡；
  - `concepts/概念_AI硬件加速芯片架构`：增补 GPU SM 线程块划分（256 线程=8 Warps，非 32 倍数通道空转，上限 1024 线程=32 Warps）、64 常驻 Warps 单周期（1 Tick）零成本切换、监控 100% 利用率误导性及散乱访存 8 倍带宽浪费；
  - `concepts/概念_Roofline模型与算力强度`：增补算子融合削减 2/3 主存流量（6 次往返变 1 读 1 写）、合并访存防 8 倍冗余抓取及 Memory-bound / Compute-bound / Overhead-bound 三态性能瓶颈实测定界法；
  - `concepts/概念_KV_Cache_键值缓存`：增补因果注意力早期 token 表征不变性与双向注意力（扩散 LLM）周围位置更新导致表征变化、依赖 Block Diffusion 块级缓存的机制对比；
  - `concepts/概念_LLM推理两阶段`、`concepts/概念_连续批处理`、`concepts/概念_FlashAttention_快速注意力`、`concepts/概念_量化`、`concepts/概念_推测解码`、`concepts/概念_Transformer架构`、`entities/实体_NVIDIA`：同步追加新来源并增补对应实证要点；
- **总索引挂载**：`wiki/index.md` 同步挂载 2 篇新增 Source 摘要页。

## [2026-11-24] ingest | Clippings/腾讯开源 LoopForge.md -> raw/articles/腾讯开源 LoopForge.md -> wiki/sources/腾讯开源 LoopForge.md (+ entities/实体_LoopForge, concepts/概念_RSI递归自我改进, concepts/概念_Super_Agent_超级智能体, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入腾讯技术工程《登上GitHub Trending｜腾讯开源 LoopForge》，将物理剪藏从 `Clippings/` 移动至 `raw/articles/腾讯开源 LoopForge.md` 归档；
  - 创建来源摘要 `wiki/sources/腾讯开源 LoopForge.md`（`tags: ["AI-Agent/coding", "AI-Agent/multi-agent", "RSI"]`），保留原文 5 幅核心架构与演进外链图示；
- **新建核心实体**：
  - `entities/实体_LoopForge`：新建实体页，系统梳理 LoopForge 云端 7×24 三层底座、共享会话与独立审查三挡权限、五层解耦 SOP 与三层主副驾、工程级 RSI 内外双环、定时与 Issue 全链路自动化及与 DSH Super-agent 原型对比；
- **联动深化既有概念**：
  - `concepts/概念_RSI递归自我改进`：Frontmatter `sources:` 追加新来源，正文增补腾讯 LoopForge 工程级 RSI 双环实践；
  - `concepts/概念_Super_Agent_超级智能体`：Frontmatter `sources:` 追加新来源，代表系统对比表增补 LoopForge 团队级落地实践；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[腾讯开源 LoopForge]]` 与 `[[entities/实体_LoopForge]]`。

## [2026-11-24] ingest | Clippings/How Meta Uses AI Agents to Scale ML Innovations Across Ads Ranking Models.md & Clippings/淘宝闪购本体平台：让人与 AI Agent 共用一份实时可信的业务知识.md -> raw/articles/ -> wiki/sources/ (+ entities/实体_Meta, concepts/概念_Agent系统自动优化闭环, concepts/概念_Data_Agent_数据智能体, concepts/概念_RRF_互易秩融合, concepts/概念_混合检索, wiki/index.md)
- **Batch 1 原始文献归档与来源摘要创建**：
  - 录入 Meta 工程团队《How Meta Uses AI Agents to Scale ML Innovations Across Ads Ranking Models》，归档至 `raw/articles/How Meta Uses AI Agents to Scale ML Innovations Across Ads Ranking Models.md`，创建 `wiki/sources/How Meta Uses AI Agents to Scale ML Innovations Across Ads Ranking Models.md`（`tags: ["Recommendation", "AI-Agent/multi-agent", "Infra/training"]`），保留原文 2 幅核心架构外链图示；
  - 录入阿里技术《淘宝闪购本体平台：让人与 AI Agent 共用一份实时可信的业务知识》，归档至 `raw/articles/淘宝闪购本体平台：让人与 AI Agent 共用一份实时可信的业务知识.md`，创建 `wiki/sources/淘宝闪购本体平台：让人与 AI Agent 共用一份实时可信的业务知识.md`（`tags: ["CaseStudy/data-agent", "RAG/retrieval", "Infra/storage", "AI-Agent/context-engineering"]`），保留原文 3 幅核心架构外链图示；
- **联动深化既有实体与概念**：
  - `entities/实体_Meta`：增补广告排序模型 Technique Propagation 三阶段 Agent 协同与工程成效；
  - `concepts/概念_Agent系统自动优化闭环`：增补 Meta 广告排序模型迁移闭环与分阶段评测门禁案例；
  - `concepts/概念_Data_Agent_数据智能体`：增补淘宝闪购本体平台三层元模型、单一事实源与“只提供定义不承担计算”边界实践；
  - `concepts/概念_RRF_互易秩融合` & `concepts/概念_混合检索`：增补 NeuG 单实例多模同源（BM25 + HNSW + 图遍历）与 RRF 三路融合检索的 9,511 条真实回放评测结果；
- **总索引挂载**：`wiki/index.md` 同步挂载两篇新增 Source 摘要页。

## [2026-11-23] lint/prune | 低频实体语义降级与核心基石补链 (+ wiki/entities/, wiki/concepts/, wiki/sources/, wiki/index.md)
- **低频实体降级清理**：
  - 将单篇弱关联实体 `entities/实体_Thinking_Machines_Lab.md` 降级清理，在引用页 `wiki/sources/OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重.md` 中降级还原为纯文本 `'Thinking_Machines_Lab'`；
  - 物理删除实体文件并从 `wiki/index.md` 同步剔除对应条目；
- **核心基石实体与概念补链保护**：
  - `entities/实体_LangSmith`：在 `wiki/sources/RAG基础_索引检索生成.md` 中补齐 `[[entities/实体_LangSmith]]` 双链，入度提升至 2+，稳固作为主流 Agent 观测基建地位；
  - `entities/实体_Unsloth`：在 `wiki/sources/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md` 中补齐 `[[entities/实体_Unsloth]]` 双链，入度提升至 2+，稳固作为高效微调与 GRPO 框架地位；
  - `concepts/概念_SVD_奇异值分解`：在 `wiki/concepts/概念_PCA_主成分分析.md` 中补齐 `[[concepts/概念_SVD_奇异值分解]]` 双向链接，稳固基础数学底座地位；
  - `concepts/概念_渐进式披露`：在 `wiki/sources/从第一性原理深度拆解_Claude_Agent_Skill_宝玉.md` 与 `wiki/sources/写好CLAUDE.md_HumanLayer最佳实践.md` 中补齐 `[[concepts/概念_渐进式披露]]` 双链，入度提升至 3+。

## [2026-11-20] ingest | Clippings/非算法工程师也能看懂，推理框架的来龙去脉.md -> raw/articles/ -> wiki/sources/非算法工程师也能看懂_推理框架的来龙去脉.md (+ concepts/概念_PD_预填充解码分离, concepts/概念_LLM推理两阶段, entities/实体_vLLM, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入阿里云 AgentCore 望宸《非算法工程师也能看懂，推理框架的来龙去脉》，将物理剪藏从 `Clippings/` 移动至 `raw/articles/非算法工程师也能看懂，推理框架的来龙去脉.md` 归档；
  - 创建来源摘要 `wiki/sources/非算法工程师也能看懂_推理框架的来龙去脉.md`，标签选用白名单：`tags: ["LLM/inference", "Infra/serving"]`；
  - 核心提炼：推理框架定位与“五维权衡”（快多省稳准）、Prefill 算力受限与 Decode 显存带宽受限的本质物理对立、智能体长输入短输出高重复负载对缓存命中的倒逼、端到端请求六大处理环节（入口模板、连续批处理与分块调度、算子执行、前缀缓存、PD 分离集群、结构化输出与投机解码）及开源生态发展趋势；
- **新建核心概念**：
  - `concepts/概念_PD_预填充解码分离`：新建概念页，系统阐述 Prefill-Decode Disaggregation 架构原理、传统同机混合部署冲突、两阶段物理拆分、异构算力配比（TP vs EP+DP）、KV Cache 跨机高速流转网络及工业落地项目（Mooncake、Dynamo、PAI-EAS）；
- **联动深化既有概念与实体**：
  - `entities/实体_vLLM`：Frontmatter 追加新来源，增补 2025 年 5 月入驻 PyTorch 基金会、硬件插件机制多芯片支持（昇腾、昆仑芯、沐曦）及模型厂商“发布即部署”协同演进；
  - `concepts/概念_LLM推理两阶段`：Frontmatter 追加新来源，建立与 `概念_PD_预填充解码分离` 的双向链接；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[非算法工程师也能看懂_推理框架的来龙去脉]]` 与 `[[concepts/概念_PD_预填充解码分离]]`。

## [2026-11-19] ingest | Clippings/手把手教你：相似度全是 0.9？向量没归一化的量纲灾难｜AI工程师踩坑实录&183;第10篇.md -> raw/articles/ -> wiki/sources/向量没归一化的量纲灾难_相似度全是0.9排查与修法.md (+ concepts/概念_向量相似度度量, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入大雾的小屋《AI工程师踩坑实录·第10篇》，将物理剪藏从 `Clippings/` 移动至 `raw/articles/手把手教你：相似度全是 0.9？向量没归一化的量纲灾难｜AI工程师踩坑实录&183;第10篇.md` 归档；
  - 创建来源摘要 `wiki/sources/向量没归一化的量纲灾难_相似度全是0.9排查与修法.md`，标签选用白名单：`tags: ["RAG/retrieval", "RAG/embedding"]`；
  - 核心提炼：复现 `bge-small-zh-v1.5` 原始 CLS 向量未归一化点积量纲爆炸（`11.7~36.2`）与归一化后回落（`0.232~0.734`），剖析点积 = 余弦 × 两不受控范数的劫持机制、“相似度全是 0.9”成因、入库与查询双侧归一化配合 FAISS IP 索引及文本余弦 `0.2~0.8` 分布特征；
- **联动深化既有概念**：
  - `concepts/概念_向量相似度度量`：Frontmatter 补充 `aliases` 与新来源，正文增补《未归一化点积的量纲灾难与工程避坑》专节；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[向量没归一化的量纲灾难_相似度全是0.9排查与修法]]`。

## [2026-11-17] ingest | raw/articles/RSI，先会verify的模型先享受.md -> wiki/sources/RSI，先会verify的模型先享受.md (+ concepts/概念_Self_Verification_模型自验证, concepts/概念_RSI递归自我改进, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入李rumor关于 RSI 时代模型自验证与验证闭环 RL 训练的综述分析，物理剪藏从 `Clippings/` 移动至 `raw/articles/RSI，先会verify的模型先享受.md` 归档；
  - 创建来源摘要 `wiki/sources/RSI，先会verify的模型先享受.md`，标签选用白名单：`tags: ["RSI", "LLM/training/RL"]`；
  - 核心提炼：生成能力不等于验证能力（ICML 2026 Math RL 对比实验与 1,545 题错误前缀续写实验）、验证闭环三类 RL 奖励设计（ReVeal 奖励测试与改进归因、SCoRe 两阶段自纠错 RL、RepExp 隐藏表示多样性探索），以及从单轮 LLM-as-Judge 向多轮交互 Trajectory 优化的演进趋势；
- **新建核心概念**：
  - `concepts/概念_Self_Verification_模型自验证`：新建概念页，系统阐述模型自验证与验证闭环（Verification Loop）定义、生成与验证分离规律及 ReVeal / SCoRe / RepExp 三类 RL 训练机制；
- **联动深化既有概念**：
  - `concepts/概念_RSI递归自我改进`：Frontmatter `sources:` 追加新来源，核心挑战部分增补“验证能力与生成能力解耦”要点；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[RSI，先会verify的模型先享受]]` 与 `[[concepts/概念_Self_Verification_模型自验证]]`。

## [2026-11-16] merge | 批量合并 5 组同义/重复概念页 (+ wiki/concepts/, wiki/entities/, wiki/sources/, wiki/index.md)
- **Pair 1（MLA 注意力）**：`概念_MLA_多头潜在注意力` + `概念_MLA低秩KV压缩` → `概念_MLA_多头潜在注意力`
  - 无损合并 `sources:`（追加 `KV_Cache原理图解.md`、`MiniMax_vs_Kimi_注意力路线之争.md`）、`aliases` 与三处广播优化表；全库 7 处双链替换完毕，删除被并页并剔除 `wiki/index.md` 冗余条目；
- **Pair 2（MRL 套娃表示学习）**：`概念_Matryoshka表示学习` + `概念_MRL套娃表示学习` → `概念_Matryoshka表示学习`
  - 无损合并 `sources:`（追加 `2026-09-04_5-embedding-compression-techniques_1a06e32ac6088201.md`）、嵌套损失公式 $\mathcal{L}_{MRL}$、OpenAI `text-embedding-3-large` MTEB 对比及 SQ/BQ 正交压缩组合；补齐 `aliases`，全库 5 处双链替换完毕，删除被并页并同步 `wiki/index.md`；
- **Pair 3（混合检索 / 融合检索）**：`概念_混合检索` + `概念_Fusion_Retrieval_融合检索` → `概念_混合检索`
  - 无损合并 `sources:`（追加 `RAG高级优化_检索策略Fusion_HyDE.md`）、`alpha` 加权归一化规则与 RAG-Fusion 区分，补齐 `aliases`；全库 4 处引用页双链替换/去重完毕，删除被并页并同步 `wiki/index.md`；
- **Pair 4（自适应快慢思考）**：`概念_自适应快慢思考` + `概念_CoT_自适应长短思考` → `概念_自适应快慢思考`
  - 无损合并 `sources:`（追加 `腾讯混元TurboS技术报告.md`）、混元 TurboS 两阶段自适应 SFT 与 GRPO 奖励实证（Token 降为 R1 的 52.8%）；全库 6 处双链替换/去重完毕，删除被并页并同步 `wiki/index.md`；
- **Pair 5（Delta Attention 增量注意力）**：`概念_Kimi_Delta_Attention_增量注意力` + `概念_Delta_Attention与增量矩阵缓存` → `概念_Kimi_Delta_Attention_增量注意力`
  - 无损合并 `sources:`（追加 `2026-07-24_Delta-attention-in-Kimi-K3-to-fix-growing-KV-cache_19f962.md`）及 Kimi K3 Delta Rule（先读后写、只写差值）与混合交替架构，并规范原未带路径前缀的来源引用为 `wiki/sources/...`；全库 2 处双链替换完毕，删除被并页并同步 `wiki/index.md`。

## [2026-11-16] fix | 剥离 CaseStudy/data-agent 页面的冗余 AI-Agent/tool-calling 标签并完善 tags.json 描述
- 移除 `wiki/sources/谈一谈最近对于Data Agent的学习.md` 与 `wiki/concepts/概念_Data_Agent_数据智能体.md` 中的 `AI-Agent/tool-calling` 标签，仅保留 `CaseStudy/data-agent`，保持场景案例与底层调用协议分支的正交隔离；
- 同步更新 `wiki/index.md` 对应条目的标签标注；
- 更新 `tags.json` 中 `CaseStudy` 分支的 `description`，补全 `personal-agent` 与 `data-agent` 双子域说明。

## [2026-11-16] ingest | raw/articles/智能体 Skill 调优“焚诀”——业务逻辑之外的胜负手.md -> wiki/sources/智能体 Skill 调优“焚诀”——业务逻辑之外的胜负手.md (+ concepts/概念_Agent_Skills元工具架构, concepts/概念_Skill误触发与漏触发评价, concepts/概念_Context_Rot_上下文衰退, entities/实体_通义千问, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入千问AI平台岳元关于投研智能体落地 37 个技能从“能跑”到“能用”的工程实战复盘，物理剪藏从 `Clippings/` 移动至 `raw/articles/智能体 Skill 调优“焚诀”——业务逻辑之外的胜负手.md` 归档；
  - 创建来源摘要 `wiki/sources/智能体 Skill 调优“焚诀”——业务逻辑之外的胜负手.md`，标签选用白名单：`tags: ["AI-Agent/skill"]`；
  - 核心提炼：运行时组件视角（常驻索引/按需知识/外部代码护栏）、意图层范式切分消除黑洞意图、映射配置与 Few-shot 确定性收益、三层专家套件（1+6+19）DRY 架构（节省 80% Token 并保障高 KV Cache 复用）、Description 负样本（不适用场景）路由铁律、bad case 驱动五步法与“约束代码化”、以及三层评测闭环（L0 用例过滤、Pass^k 门禁与端到端 CLI 工具）；
- **联动深化既有概念与实体**：
  - `concepts/概念_Agent_Skills元工具架构`：Frontmatter `sources:` 追加新来源，正文增补专节《生产级三层套件架构与调优范式（阿里千问实践）》；
  - `concepts/概念_Skill误触发与漏触发评价`：Frontmatter `sources:` 追加新来源，正文增补专节《负样本机制与路由调优实证（阿里千问实践）》；
  - `concepts/概念_Context_Rot_上下文衰退`：Frontmatter `sources:` 追加新来源，解决策略增补三层套件解耦削减 80% 上下文防衰退机制；
  - `entities/实体_通义千问`：Frontmatter `sources:` 追加新来源，增补专节《智能体 Skill 工程体系实践（千问AI平台）》；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[智能体 Skill 调优“焚诀”——业务逻辑之外的胜负手]]`。

## [2026-11-16] ingest | raw/articles/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md -> wiki/sources/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md (+ concepts/概念_Post_Compact_Rehydration_压缩后状态回水, entities/实体_Antigravity, concepts/概念_上下文工程, concepts/概念_Context_Rot_上下文衰退, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入面向 Antigravity CLI 的零侵入 PreInvocation Hook 方案，物理剪藏从 `Clippings/` 移动至 `raw/articles/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md` 归档；
  - 创建来源摘要 `wiki/sources/Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案.md`，标签选用白名单：`tags: ["AI-Agent/context-engineering"]`；
  - 核心提炼：原生压缩失忆根因与 Claude Code 对标（`<CONTEXT_SUMMARY>` 是有损的，但底层 transcript_full.jsonl 和源码是 100% 无损 Ground Truth）、PreInvocation 增量尾扫毫秒级短路与存量会话守卫（FRESH_CHECKPOINT_MAX_GAP=8）、跨 /fork 祖先会话链自动溯源与分叉隔离、四层无损回水结构与严格 Token 预算（85K–130K 字符，仅占 256K 窗口约 12%–15%）、以及 protojson 类型避坑与 Fail-Open 安全边界；
- **新建核心概念与实体**：
  - `concepts/概念_Post_Compact_Rehydration_压缩后状态回水`：新建概念页，系统阐述状态回水定义、Ground Truth 设计哲学、Claude Code vs Antigravity 工业方案对比、四层回水预算与工程防护纪律；
  - `entities/实体_Antigravity`：新建实体页，介绍 Google AI Coding Agent CLI 工具 agy、运行时会话组织、Hooks 扩展机制与上下文压缩机制；
- **联动深化既有概念**：
  - `concepts/概念_上下文工程`：Frontmatter `sources:` 追加新来源，正文增补专节《压缩后状态回水范式（Post-Compact Rehydration：Claude Code 与 Antigravity 实践）》；
  - `concepts/概念_Context_Rot_上下文衰退`：Frontmatter `sources:` 追加新来源，解决策略增补压缩后状态回水机制；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[Antigravity CLI 压缩后无损回水（Post-Compact Rehydration）与跨 fork 溯源方案]]`、`[[concepts/概念_Post_Compact_Rehydration_压缩后状态回水]]` 与 `[[entities/实体_Antigravity]]`。

## [2026-11-12] ingest | raw/articles/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md -> wiki/sources/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md (+ concepts/概念_Dreaming_智能体离线记忆整理, concepts/概念_Agent三层记忆体系, entities/实体_Anthropic, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入老潘（oldpan博客）对 Anthropic 研究《The components of agent memory》的深度解析，物理剪藏从 `Clippings/` 移动至 `raw/articles/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md` 归档；
  - 创建来源摘要 `wiki/sources/Claude 的记忆怎么维护：Anthropic dreaming 机制与实现.md`，标签选用白名单：`tags: ["AI-Agent/memory"]`；
  - 核心提炼：四层记忆架构（Transcripts/Memory notes/Wiki/Injected context）、后台异步 Dreaming 机制、CL-Bench 强弱模型利用率对比与过度约束副作用、官方 Managed Agents 原生 Dreams 与 Dynamic Workflow 实现路径、Stainless 4.2 亿 Token 语料 Wiki 协同与成本摊销公式、以及多 Agent 存储层乐观并发锁（`content_sha256`）与不可变版本控制；
- **新建核心概念**：
  - `concepts/概念_Dreaming_智能体离线记忆整理`：新建概念页，系统阐述智能体离线记忆维护范式、四层记忆模型、CL-Bench 与 Stainless 实验证据、两种工程落地范式与存储层乐观并发防覆盖控制；
- **联动深化既有实体与概念**：
  - `entities/实体_Anthropic`：Frontmatter `sources:` 追加新来源，技术贡献中增补四层记忆架构与 Dreaming 机制（《The components of agent memory》）；
  - `concepts/概念_Agent三层记忆体系`：Frontmatter `sources:` 追加新来源，正文增补专节《离线重构与四层记忆扩展（Anthropic Dreaming 范式）》；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[Claude 的记忆怎么维护：Anthropic dreaming 机制与实现]]` 与 `[[concepts/概念_Dreaming_智能体离线记忆整理]]`。

## [2026-11-12] ingest | raw/articles/谈一谈最近对于Data Agent的学习.md -> wiki/sources/谈一谈最近对于Data Agent的学习.md (+ concepts/概念_Data_Agent_数据智能体, concepts/概念_Text2SQL_自然语言转SQL, entities/实体_腾讯OlaChat, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入“一包惆怅的辣条”关于企业级 Data Agent 从 0 到 1 落地架构权衡的心得，物理剪藏从 `Clippings/` 移动至 `raw/articles/谈一谈最近对于Data Agent的学习.md` 归档；
  - 创建来源摘要 `wiki/sources/谈一谈最近对于Data Agent的学习.md`，标签选用白名单：`tags: ["CaseStudy/data-agent", "AI-Agent/tool-calling"]`；
  - 核心提炼：1.0 版本的定界取舍（明确不做什么，聚焦高频经营分析并复用 BI 能力）、语义层作为具备 Git 版本管理与 CI 门禁的工程资产、拒绝端到端直写 SQL 而采用业务语义中间态（IR）、工具极简与职责正交、提示词引导 vs 确定性引擎硬拦截两道防线、拒答作为合法生产终态、以及全链路分层可归因评测；
- **新建核心概念**：
  - `concepts/概念_Data_Agent_数据智能体`：新建概念页，系统阐述数据智能体架构设计六大核心原则（系统定界、语义资产化、受约束中间态翻译、工具正交性、确定性引擎硬拦截、全链路可归因评测）；
- **联动深化既有概念与实体**：
  - `concepts/概念_Text2SQL_自然语言转SQL`：Frontmatter `sources:` 追加新来源，正文增补专节《在 Data Agent 中的范式跃迁：从端到端直写到受约束业务语义中间态》；
  - `entities/实体_腾讯OlaChat`：定位补充 Data Agent 角色并双向链接至新概念；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[谈一谈最近对于Data Agent的学习]]` 与 `[[concepts/概念_Data_Agent_数据智能体]]`。

## [2026-11-10] ingest | raw/articles/大模型推理引擎 vLLM 是什么？.md -> wiki/sources/大模型推理引擎 vLLM 是什么？.md (+ concepts/概念_PagedAttention_分页注意力, entities/实体_vLLM, concepts/概念_KV_Cache_键值缓存, concepts/概念_连续批处理, wiki/index.md)
- **长图转述归档与来源摘要创建**：
  - 基于 Bilibili 科普视频精读长图（小白debug《Vibe知识大赏 | 大模型推理引擎vLLM 是什么？》），转述整理并物理归档至 `raw/articles/大模型推理引擎 vLLM 是什么？.md`，长图原图归档至 `assets/大模型推理引擎 vLLM 是什么？.png` 并贴在文末；
  - 创建来源摘要 `wiki/sources/大模型推理引擎 vLLM 是什么？.md`，标签选用合规白名单：`tags: ["Infra/serving", "LLM/inference"]`；
  - 系统提炼 vLLM 核心原理：KV Cache 显存线性膨胀与预留碎片痛点、PagedAttention 虚拟内存分页与块表寻址、前缀缓存（Prefix Caching）复用、连续批处理（Continuous Batching）与 Chunked Prefill 动态调度、FP8 权重量化与多卡并行（TP vs PP）、以及三层协作架构与生产调优指标；
- **新建核心概念**：
  - `concepts/概念_PagedAttention_分页注意力`：新建概念页，系统阐述借鉴操作系统虚拟内存页表的分页管理机制，详解逻辑块与物理块解耦映射、块表（Block Table）动态分配寻址、显存浪费率从 60%-80% 降至 <4%、前缀缓存指纹复用、统一显存池与抢占容错机制；
- **联动深化既有实体与概念**：
  - `entities/实体_vLLM`：Frontmatter `sources:` 追加新来源，`## 在本文语境中的角色` 增补专节，详细记录三层系统架构（API Server / Engine Core / GPU Worker）、端到端请求流转四部曲、Chunked Prefill 分块预填充动态调度与指标驱动的针对性调优策略；
  - `concepts/概念_KV_Cache_键值缓存`：Frontmatter `sources:` 追加新来源，关联补充 PagedAttention 与新来源；
  - `concepts/概念_连续批处理`：Frontmatter `sources:` 追加新来源，调度机理增补分块预填充（Chunked Prefill 动态调度），关联补充 PagedAttention 与新来源；
- **总索引挂载**：`wiki/index.md` 同步挂载 `[[大模型推理引擎 vLLM 是什么？]]` 来源页与 `[[concepts/概念_PagedAttention_分页注意力]]` 概念页。

## [2026-11-09] ingest | raw/articles/AI编程的加速陷阱.md -> wiki/sources/AI编程的加速陷阱.md (+ concepts/概念_AI_Native_SDLC_AI原生软件开发生命周期, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 录入腾讯技术工程公众号分享文章（作者 maple，腾讯 Agent 相关开发业务工程师），物理文件归档至 `raw/articles/AI编程的加速陷阱.md`；
  - 创建来源摘要 `wiki/sources/AI编程的加速陷阱.md`，标签选用白名单：`tags: ["AI-Agent/coding"]`；
  - 深度提炼 AI 编程落地中的五大核心洞察：提交量暴增数十倍与全链可控性滑坡、组织隐性知识真空与保守过度展开、后置审查与测试退化循环（从“判断对不对”退化为“看着像不像”）、工程减速带（Speed Bumps）被冲毁、以及治理方向从“事后 Review 更多”转向“生成前约束更多”（强负向约束与收敛能力）；
- **联动深化既有概念**：
  - `concepts/概念_AI_Native_SDLC_AI原生软件开发生命周期`：Frontmatter `sources:` 追加新来源，`aliases:` 补齐别名矩阵（AI编程加速陷阱、软件工程减速带、生成前收敛约束），正文增设落地反思专节《落地反思：AI 编程的“加速陷阱”与收敛困境》，系统补充隐性知识真空、审查退化死循环与工程减速带收敛机制；
- **总索引挂载**：`wiki/index.md` Sources 章节挂载 `[[AI编程的加速陷阱]]` 来源条目，并同步更新 `[[概念_AI_Native_SDLC_AI原生软件开发生命周期]]` 索引描述。

## [2026-11-09] ingest | raw/articles/Super-agent 设计探索：迈向更自主的 Agent 系统.md -> wiki/sources/Super-agent 设计探索：迈向更自主的 Agent 系统.md (+ concepts/概念_Super_Agent_超级智能体, concepts/概念_Harness_Engineering_宿主编排工程, concepts/概念_上下文工程, entities/实体_DeepSeek_Harness, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 抓取 DeepSeek Harness 团队（Yujia Qiao 等）官方技术长文，物理文件归档至 `raw/articles/Super-agent 设计探索：迈向更自主的 Agent 系统.md`；
  - 创建来源摘要 `wiki/sources/Super-agent 设计探索：迈向更自主的 Agent 系统.md`，标签选用白名单：`tags: ["AI-Agent/multi-agent", "AI-Agent/context-engineering", "AI-Agent/coding"]`；
  - 深度提炼 Super-agent 四大基础特征（连续、高效、主动、持久）、五大架构模块（双层架构、事件驱动、面向人的交互、存算分离与 BYOM、外部 Watchdog Control Loop）及端到端消融实验实证；
- **联动深化既有概念与实体**：
  - `concepts/概念_Super_Agent_超级智能体`：Frontmatter `sources:` 追加新来源，正文深度系统化重构，增补四大基础特征、Router 并发批处理机制（Prefill 摊薄决策耗时从 6.4s 降至 1.6s）、Thread 订阅直通（节约 37% 读缓存 Token）、Inline & Spill 与链式召回（Chain of Recall）、异步 ReAct Loop 全双工、BYOM 存算分离、外部 Watchdog 自愈以及落地原型表格；
  - `concepts/概念_Harness_Engineering_宿主编排工程`：Frontmatter `sources:` 追加新来源，正文现代演进章节增补第 9 项《Super-agent 架构：存算分离、BYOM 与外部自愈回路（DeepSeek Harness 实践）》；
  - `concepts/概念_上下文工程`：Frontmatter `sources:` 追加新来源，正文增补专节《事件驱动与长程上下文组织（Super-agent：Inline & Spill 与链式召回）》；
  - `entities/实体_DeepSeek_Harness`：Frontmatter `sources:` 追加新来源，正文核心架构章节增补第 12 项《Super-agent 架构探索与开源原型 (`dsh-superagent-prototype`)》，涵盖跨 IM 与 GitHub 连续推进、群聊主动提 PR 与外部自愈；
- **总索引挂载**：`wiki/index.md` 挂载 `[[Super-agent 设计探索：迈向更自主的 Agent 系统]]` 来源条目。

## [2026-11-09] ingest | Clippings/A software engineering interview question I like-computing the median.md & Clippings/yetone 的魔法：magpie 是怎么让 AI 自己维护项目的.md -> raw/articles/ -> wiki/sources/ (+ entities/实体_magpie, concepts/概念_Loop_Engineering循环工程, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/A software engineering interview question I like-computing the median.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/A software engineering interview question I like-computing the median.md`，标签选用白名单：`tags: ["面试", "Skill/python"]`，正文遵循面试文章图谱隔离约束（无实体/概念出链）；
  - `Clippings/yetone 的魔法：magpie 是怎么让 AI 自己维护项目的.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/yetone 的魔法：magpie 是怎么让 AI 自己维护项目的.md`，标签选用白名单：`tags: ["AI-Agent/coding"]`；
- **新建实体**：
  - `entities/实体_magpie`：由 yetone 发起的开源本地 LLM 网关，连接 Claude Code、Codex 等编程 Agent 至任意模型，以全 AI Agent 编写、审查、合并与发版闭环、路由表（AGENTS.md）+ 错题本（LESSONS.md）双核架构、Seen 3× 经验升级硬规则及确定性 PR 验收门禁为核心特征；
- **联动更新既有概念**：
  - `concepts/概念_Loop_Engineering循环工程`：Frontmatter `sources:` 追加新来源，补齐 aliases 别名矩阵，正文增补工业实践案例：magpie 的自收敛循环维护闭环（路由表 + 错题本 + Seen 3× 机制 + 回退测试/真机实测/显式 Not run 验收门禁）；
- **总索引同步挂载**：`wiki/index.md` 同步挂载新建的两个 Source 摘要页条目与新建实体 `[[entities/实体_magpie]]`。

## [2026-11-06] ingest | Clippings/Piccolo：递归自我进化的决策模型.md & Clippings/深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路.md -> raw/articles/ -> wiki/sources/ (+ entities/实体_Piccolo, concepts/概念_RSI递归自我改进, concepts/概念_Harness_Engineering_宿主编排工程, entities/实体_Jev, entities/实体_Codex, concepts/概念_上下文工程, concepts/概念_Decision_Model_专用判断模型, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/Piccolo：递归自我进化的决策模型.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/Piccolo：递归自我进化的决策模型.md`，标签选用白名单：`tags: ["RSI", "AI-Agent/tool-calling"]`；
  - `Clippings/深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/深度解析 Codex Harness 架构及其全新上下文压缩记忆体系的设计思路.md`，标签选用白名单：`tags: ["AI-Agent/coding", "AI-Agent/memory", "AI-Agent/context-engineering"]`；
- **新建实体**：
  - `entities/实体_Piccolo`：基于 RSI 研发框架的专用决策模型，规范四元组输入输出接口，覆盖 Game 连续动作决策、Harness 六类子场景与 Data 数据流全链路决策，在 JevBench Public (92.21%)、HarnessJevBench Hard (84.41%)、DataJevBench (82.60%) 等基准上全面位列第一，开源场景基准并实证了 RSI 数据闭环与 Context Evolving 输入演化搜索；
- **联动更新既有实体与概念**：
  - `concepts/概念_RSI递归自我改进`：Frontmatter `sources:` 追加新来源，正文增补 Piccolo 结合 RSI 自进化框架的落地实证（研究 Agent 调度 Agentic Data Engineering 与 DataJuicer-Sandbox 反馈 LOOP，逐题 KL 损失与 13 维语义切片诊断，多轮探索实验与模型合并）；
  - `concepts/概念_Harness_Engineering_宿主编排工程`：Frontmatter `sources:` 追加两个新来源，正文增补专用决策模型嵌入 Harness 六类子场景决策控制（工具选择、模型路由、上下文与记忆、权限与信任、完成验收、失败恢复）及量化基准 HarnessJevBench；深度增补 Codex Harness 118 个 Rust Crate 模块化解耦与“禁止往 codex-core 写代码”的强制解耦工程实践；
  - `entities/实体_Jev`：Frontmatter `sources:` 追加新来源，正文增补与自进化决策模型 Piccolo 的评测对比实证（Piccolo 在 JevBench Public 及场景基准上超越 Jev 原生接口，有效缓解多步与工作流决策瓶颈）；
  - `entities/实体_Codex`：Frontmatter `sources:` 追加新来源，深度增补 118 个 Rust Crate 模块化解耦与“Resist adding code to codex-core”法则、核心 Crate 职责矩阵、Op/Event 双向事件驱动通信、Task/Turn/Sampling 三层嵌套循环、`FuturesOrdered` 工具并发与时序回写拼装、World State 增量 Diff 补丁、SubAgent 派生与 Mailbox 异步协同，以及从 Handover Document（交接文档）压缩到全新 Token Budget 跨窗口短期记忆（Thread Hint + Notes 虚拟文件系统 + History）体系；
  - `concepts/概念_上下文工程`：Frontmatter `sources:` 追加新来源，正文增补 Codex Handover Document 交接文档提示词压缩策略与全新 Token Budget 跨窗口短期记忆机制（清爽新窗口、Thread Hint 便签、Notes 虚拟文件系统渐进式读取与 History 轨迹展开）；
  - `concepts/概念_Decision_Model_专用判断模型`：Frontmatter `sources:` 追加新来源，正文演进表格增补第五轮自进化决策模型 Piccolo（4B/9B/27B）与关联实体引用；
- **总索引同步挂载**：`wiki/index.md` 同步挂载新建的两个 Source 摘要页条目与新建实体 `[[entities/实体_Piccolo]]`。

## [2026-11-04] merge | sources/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md -> sources/KV_Cache_Engineering_for_LLM_Serving.md (+ manifest, index, concepts/概念_KV_Cache_键值缓存)
- **同源文章合并与冗余清理**：
  - 将同源重复的 `wiki/sources/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md` 完整合并至核心保留摘要页 `wiki/sources/KV_Cache_Engineering_for_LLM_Serving.md`；
  - **物理底座与账本对账**：物理清理重复的 `raw/articles/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md`，将 `manifest.json` 中 `1a16b008a2158dca:2` 的归档映射重定向至 `raw/articles/KV Cache Engineering for LLM Serving.md`，执行 `mail_pipeline.py reconcile` 同步更新 `ARCHIVE_INDEX.md`；
  - **概念层引用清理**：在 `concepts/概念_KV_Cache_键值缓存.md` 中剔除被并页 sources 与正文双链引用，保留核心规范页引用；
  - **总索引同步**：从 `wiki/index.md` 中剔除被并 Source 摘要页条目，消除图谱冗余。

## [2026-11-04] ingest | email batch: Clippings/emails/dailydoseofds/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md & Clippings/emails/dailydoseofds/2026-11-02_12-optimizers-for-training-neural-networks_1a19e2c67284daff.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_Muon优化器, concepts/概念_梯度下降优化器, concepts/概念_KV_Cache_键值缓存, wiki/index.md, mail_pipeline reconcile)
- **剪藏归档与来源摘要创建**：
  - `Clippings/emails/dailydoseofds/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/2026-10-23_6-KV-cache-quantization-approaches,-explained-visually_1a16b008a2158dca.md`，标签选用白名单：`tags: ["LLM/inference", "Infra/serving"]`；
  - `Clippings/emails/dailydoseofds/2026-11-02_12-optimizers-for-training-neural-networks_1a19e2c67284daff.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/2026-11-02_12-optimizers-for-training-neural-networks_1a19e2c67284daff.md`，标签选用白名单：`tags: ["DeepLearning", "LLM/training"]`；
- **联动更新既有概念**：
  - `concepts/概念_Muon优化器`：Frontmatter `sources:` 追加新来源，正文增补参数覆盖选择（Parameter Selection）与混合配置（二维隐藏层矩阵应用 Newton-Schulz 正交化均衡奇异值，嵌入层、输出层与向量参数保持 AdamW）；
  - `concepts/概念_梯度下降优化器`：Frontmatter `sources:` 追加新来源并规范 `aliases` 矩阵，正文增补现代深度学习 12 种主流优化器全景分类表（涵盖 SGD、AdaGrad、RMSprop、Adam、AdamW、Adafactor、Lion、AdEMAMix、Shampoo、SOAP、Muon、Sophia）与“步数减少 vs 单步耗时”工程权衡陷阱（减少 20% 步数但慢 30% 单步耗时反致总耗时增加 4%）；
  - `concepts/概念_KV_Cache_键值缓存`：Frontmatter `sources:` 追加新来源与文末关联双链；
- **邮件管线对账回写**：
  - 运行 `uv run scripts/mail_pipeline.py reconcile`，成功对账 2 篇文章，同步更新 `manifest.json` 与 `SYNC_STATUS.md` 为 `ingested` 状态；
- **总索引挂载**：`wiki/index.md` 挂载两个新建 Source 摘要页条目。

## [2026-11-04] ingest | Batch 2: Clippings/近6年的大模型架构，我挨个试了个遍.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_线性注意力与混合注意力, concepts/概念_QK_Norm_注意力查询键归一化, concepts/概念_MoE混合专家, entities/实体_DeepSeek-V3, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/近6年的大模型架构，我挨个试了个遍.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/近6年的大模型架构，我挨个试了个遍.md`，标签选用白名单：`tags: ["LLM/arch", "LLM/arch/MoE", "LLM/arch/attention"]`；
- **联动更新既有概念与实体**：
  - `concepts/概念_线性注意力与混合注意力`：Frontmatter `sources:` 追加新来源，增补 1000+ 消融实验实证（线性注意力带来 2-7 倍推理成本降低、2026 混合模型 3:1 最优比例验证及叠加 MoE/QK-norm 后的平抑效应）；
  - `concepts/概念_QK_Norm_注意力查询键归一化`：Frontmatter `sources:` 追加新来源，增补消融实证（所有归一化变体中唯一在大尺寸稳定提升 1% 的改动，本质是自适应注意力熵调节）；
  - `concepts/概念_MoE混合专家`：Frontmatter `sources:` 追加新来源，增补消融实证（细粒度 MoE 越大越强、1 激活参数等效稠密 4-5 参数、计入推理开销净收益 5.5%、路由细节不敏感）；
  - `entities/实体_DeepSeek-V3`：Frontmatter `sources:` 追加新来源，增补注记（现代开源大模型架构红利在 DeepSeek-V3 时代基本释放完毕，后续微调逼近物理边际极限）；
- **总索引挂载**：`wiki/index.md` 挂载 `[[近6年的大模型架构，我挨个试了个遍]]` 来源摘要条目。

## [2026-11-04] ingest | Batch 1: Clippings/从OpenClaw，怎么走到了Super Agent？.md & Clippings/便宜的模型越来越多，怎么判断它能不能胜任我的 Agent 工作.md -> raw/articles/ -> wiki/sources/ (+ concepts/概念_Super_Agent_超级智能体, entities/实体_HiRoute, concepts/概念_LLM模型路由, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/从OpenClaw，怎么走到了Super Agent？.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/从OpenClaw，怎么走到了Super Agent？.md`，标签选用白名单：`tags: ["AI-Agent/UI", "AI-Agent/context-engineering", "AI-Agent/multi-agent"]`；
  - `Clippings/便宜的模型越来越多，怎么判断它能不能胜任我的 Agent 工作.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/便宜的模型越来越多，怎么判断它能不能胜任我的 Agent 工作.md`，标签选用白名单：`tags: ["LLM/inference", "AI-Agent/tool-calling", "Infra/serving"]`；
- **新建概念与实体**：
  - `concepts/概念_Super_Agent_超级智能体`：遵循三分层命名规范与 aliases 别名矩阵，解构常驻 Router 协调分派与独立 Worker 执行解耦、跨入口跨工作环境、Harness 与上下文共建及 Mature Agent Coach 辅导机制；
  - `entities/实体_HiRoute`：阿里云 AgentCore 团队开源的本地 Agent 智能路由器，解构场景路由计划、轮内锁定缓存友好调度、System One 三问拆解决策与统计驱动自适应放手机制；
- **联动更新既有概念**：
  - `concepts/概念_LLM模型路由`：Frontmatter `sources:` 追加新来源，正文增补专节《前沿演进：HiRoute 每步动态评估与前缀缓存协同范式》，阐述场景粗筛与单步动态评估结合、轮内锁定 90% 前缀缓存命中、三问拆解程序化裁决及观测驱动自适应放手；
- **总索引挂载**：`wiki/index.md` 挂载两个新建 Source 条目、`概念_Super_Agent_超级智能体` 与 `实体_HiRoute`。

## [2026-11-02] merge | concepts/概念_Self_Harness_自主进化宿主系统 -> concepts/概念_RSI递归自我改进 (+ index, 全库双链替换)
- **概念合并与去重治理**：
  - 将 `concepts/概念_Self_Harness_自主进化宿主系统` 完整合并至核心保留页 `concepts/概念_RSI递归自我改进`；
  - **来源无损合并**：保留页 Frontmatter `sources:` 列表扩充迁入 3 篇独立来源（`刚刚，DeepSeek Harness震撼开源：一切皆插件.md`、`深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md`、`从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md`），去重后总计 7 篇来源无损链接；
  - **别名矩阵兼容**：吸纳 `Self-Harness`、`Self Harness`、`自主进化宿主`、`自进化工程闭环`、`概念_Self_Harness_自主进化宿主系统`、`概念_Self-Harness` 等别名至保留页 `aliases:`；
  - **正文知识整合**：在 `概念_RSI递归自我改进` 中新增《核心工程范式：Self-Harness（自主外壳进化闭环）》专章，系统整合离线三步闭环（Holdout Loop）与运行时微内核热插拔（Runtime Self-Evolution / DSH）两大工程路径；
  - **全库双链平滑替换**：对全库 15 处指向原概念页的引用统一重定向至 `[[concepts/概念_RSI递归自我改进]]`；
  - **被并页清理与总索引同步**：物理删除 `wiki/concepts/概念_Self_Harness_自主进化宿主系统.md`，并在 `wiki/index.md` 剔除该条目，更新保留概念描述。

## [2026-10-29] ingest | raw/articles/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md -> wiki/sources/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md (+ concepts/概念_RSI递归自我改进, wiki/index.md)
- **原始文献归档与来源摘要创建**：
  - 抓取公众号 AI-Frontiers 微信长文，物理文件写入 `raw/articles/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md`；
  - 创建来源摘要 `wiki/sources/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md`，标签选用白名单：`tags: ["RSI", "AI-Agent/coding", "LLM/training"]`；
  - 深度提炼 RSI 三层演进层级（Self-Refinement vs Persistent vs Recursive）、适用与避坑场景、落地五步法、五大技术路线（模型权重、脚手架、记忆技能库、代码自修改、多智能体协同）及开源选型矩阵；
- **核心维基概念联动增补**：
  - `concepts/概念_RSI递归自我改进`：
    1. Frontmatter 补齐标准 `aliases` 别名数组与新来源 `wiki/sources/一文读懂_RSI_大模型递归自进化五大技术路线全景解析.md`；
    2. 正文增补“五大技术路线分类架构”（模型权重层、提示词/脚手架层、记忆与技能库层、代码自修改层、多智能体与自动 AI 研发层）及其代表工作；
    3. 正文增补“工程落地判据与实施闭环”（客观反馈场景、主观/无沙箱严禁避坑点、落地标准五步法）；
- **总索引挂载**：`wiki/index.md` 同步挂载新建 Source 摘要页条目。

## [2026-10-27] ingest | Clippings/ms-swift倾情奉献：决策模型的从原理到上手定制.md -> raw/articles/ -> wiki/sources/ms-swift倾情奉献_决策模型从原理到上手定制.md (+ entities/实体_ms-swift, concepts/概念_Decision_Model_专用判断模型, concepts/概念_分类模型校准, entities/实体_Jev, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/ms-swift倾情奉献：决策模型的从原理到上手定制.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/ms-swift倾情奉献_决策模型从原理到上手定制.md`，标签选用白名单：`tags: ["LLM/inference", "LLM/training/post-train", "Infra/training"]`；
  - 深度提炼 7 条要点与架构解析；
- **新建实体**：
  - `entities/实体_ms-swift`：魔搭 ModelScope 开源大模型微调推理框架，支持决策模型 `--task_type decision`；
- **联动更新既有页面**：
  - `concepts/概念_Decision_Model_专用判断模型`：增补决策模型五大架构类型、严格适当评分规则损失函数谱系、两级温度标定与 generic_decision 转换路径；
  - `concepts/概念_分类模型校准`：增补两级温度标定与 ECE 降低 46.7% 实测；
  - `entities/实体_Jev`：增补两级温度标定数据与医学执照考试对比数据；
- **总索引挂载**：`wiki/index.md` 同步挂载新建 Source 与 Entity 条目。

## [2026-10-26] ingest | Clippings/DeepSeek开源FlashMLA之际从原理到代码详解MLA.md & Clippings/MLA(1)：从代码角度学习和彻底理解 DeepSeek MLA 算法.md -> raw/articles/ -> wiki/sources/ (+ entities/实体_FlashMLA, concepts/概念_MLA_多头潜在注意力, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/DeepSeek开源FlashMLA之际从原理到代码详解MLA.md` 移动至 `raw/articles/` 同名归档，创建来源摘要 `wiki/sources/DeepSeek开源FlashMLA从原理到代码详解.md`，标签选用白名单：`tags: ["LLM/arch/attention", "LLM/inference"]`；
  - `Clippings/MLA(1)：从代码角度学习和彻底理解 DeepSeek MLA 算法.md` 移动至 `raw/articles/` 同名归档，创建来源摘要 `wiki/sources/从代码角度彻底理解DeepSeek_MLA算法.md`，标签选用白名单：`tags: ["LLM/arch/attention", "LLM/inference"]`；
- **新建实体**：
  - `entities/实体_FlashMLA`：DeepSeek 开源的专为 Hopper 架构 GPU（SM90、BF16、CUTLASS）设计的高性能 MLA 解码计算内核；
- **核心维基页面更新**：
  - `concepts/概念_MLA_多头潜在注意力`：
    1. 嵌入用户指定的 MLA 核心架构与矩阵吸收流程图谱；
    2. 深度整合两篇入库文献：系统展开低秩潜在向量投影（Q/KV 维度拆分）、解耦 RoPE 机制（解决旋转矩阵与投影矩阵不可吸收冲突）、推理阶段矩阵吸收数学公式与计算图谱（广播优化）、以及 FlashMLA 算子落地与注意力变体横向权衡对比表；
    3. 同步追加新来源（sources）与更新日期。
- **总索引挂载**：`wiki/index.md` 挂载两篇新 Source 条目与 `实体_FlashMLA` 条目。

## [2026-10-26] ingest | Clippings/告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness.md -> raw/articles/ -> wiki/sources/告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness.md (+ entities/实体_大淘宝技术, 实体_方舟AI会场_Harness, concepts/概念_电商智能体架构, 概念_上下文工程, 概念_Harness_Engineering_宿主编排工程, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/告别 AI Demo 页面：构建支持淘内货品运营、可C端投放的会场 Agent Harness.md`，标签选用白名单：`tags: ["AI-Agent/UI", "AI-Agent/context-engineering", "AI-Agent/skill"]`；
  - 核心提炼 6 条要点：AI 静态 Demo 与真实 C 端投放的四大鸿沟（渲染不兼容/假数据/无视觉规范/二次编辑难）、会场域三维认知与核心产物 `page.html` 的三维约束解耦（视觉软约束、货品数据认知约束、Ark 生码硬约束，DOM 属性解耦视觉与供给分组）、业务工作区（OSS 虚拟文件系统与 `page-data.json` 收敛后端关系）、任务型 SubAgent 委派与“结论 + 执行记录文件”交接、上下文重要性四层划分（P0-P3）与 Prompt Cache 冷却期微压缩策略、确定性质检工具与五层 LLM Trace 观测；
- **新建实体**：
  - `entities/实体_大淘宝技术`：淘天官方技术团队与品牌，营销交易技术与 AI 原生实践；
  - `entities/实体_方舟AI会场_Harness`：生产级会场智能体宿主环境，三类环境构建与 C 端投放闭环；
- **联动更新既有页面**：
  - `concepts/概念_电商智能体架构`：新增第 7 节方舟 AI 会场案例（三维约束解耦、OSS 虚拟工作区、SubAgent 任务委派、确定性质检）并追加 sources；
  - `concepts/概念_上下文工程`：新增方舟会场上下文治理小节（P0-P3 分层、Prompt Cache 冷却微压缩）并追加 sources；
  - `concepts/概念_Harness_Engineering_宿主编排工程`：在代表实践中补充淘天方舟 AI 会场 Harness 并追加 sources；
  - `wiki/index.md` 挂载 Source 条目与新建实体条目。

## [2026-10-26] ingest | Clippings/从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md -> raw/articles/ -> wiki/sources/从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md (+ entities/实体_AutoResearch, 实体_美团, 实体_Andrej_Karpathy, concepts/概念_Loop_Engineering循环工程, 概念_Self_Harness_自主进化宿主系统, 概念_Harness_Engineering_宿主编排工程, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md` 物理移动至 `raw/articles/` 同名归档；
  - 创建来源摘要 `wiki/sources/从 LOOP 到图探索 —— 算法模型的 AutoResearch 自进化系统架构演进之路  美团 · 技术团队.md`，标签选用白名单：`tags: ["AI-Agent/multi-agent", "AI-Agent/coding", "Infra/platform"]`；
  - 核心提炼 7 条要点：算法工程师日常切换痛点与 Karpathy AutoResearch 原型的落地局限（Prompt 幻觉、异步训练环境、单线程串行 LOOP）、五大设计理念与 Harness 决定系统上限定位、三次架构演进（V1 云端 LOOP → V2 异步状态机 → V3 CyclicGraph Engine 与 Spawn-Converge 机制）、图探索带来的 18 倍迭代效率跃升与单变量控制、业务知识库与强制调研逃逸机制及真实 A/B 大闭环、全链路可信度防线（硬约束屏蔽、原始证据优先、二级人机校验 Skill 草稿机制）、业务效果验证（耗时降 83-85%、线上真实增益）与超越传统 AutoML 预设搜索空间；
- **新建实体**：
  - `entities/实体_AutoResearch`：Karpathy 2025 开源原型（三文件架构、冻结裁判不可篡改、Git 棘轮机制）与美团工业演进；
- **联动更新既有页面**：
  - `entities/实体_美团`：新增算法模型自进化系统（AutoResearch 工业演进）技术实践小节，更新 sources 与 updated；
  - `entities/实体_Andrej_Karpathy`：新增开创 AutoResearch 算法自主研究范式贡献小节，更新 sources 与 updated；
  - `concepts/概念_Loop_Engineering循环工程`：新增图探索工业实践小节（美团 CyclicGraph Engine 与 Spawn-Converge 机制），更新 sources 与 updated；
  - `concepts/概念_Self_Harness_自主进化宿主系统`：新增美团 AutoResearch 自进化实践（业务知识库 + 真实 A/B 大闭环 + 二级人机校验 Skill 草稿），更新 sources 与 updated；
  - `concepts/概念_Harness_Engineering_宿主编排工程`：补充美团 AutoResearch 实践，更新 sources 与 updated；
  - `wiki/index.md` 挂载 Source 条目与实体_AutoResearch 条目，同步更新实体_美团描述。

## [2026-10-25] ingest | Clippings/万字复盘 Codex：一个在模型公司如何做产品的「典型」故事.md -> raw/articles/ -> wiki/sources/万字复盘Codex_模型公司如何做产品的典型故事.md (+ entities/实体_Codex, 实体_OpenAI, 实体_GPT系列, 实体_Claude_Code, concepts/概念_RSI递归自我改进, wiki/index.md)
- **执行说明（Batch 2）**：本篇由一次中断的 Subagent 执行完成绝大部分产物（归档、Source 页、实体/概念联动、索引挂载），主 Agent 接手核查既有产物后补全日志登记与 `tmp/sanitized/` 即用即清收尾。
- **剪藏归档与来源摘要创建**：
  - `Clippings/万字复盘 Codex：一个在模型公司如何做产品的「典型」故事.md` 物理移动至 `raw/articles/` 同名归档（全角冒号保留原样）；
  - 创建来源摘要 `wiki/sources/万字复盘Codex_模型公司如何做产品的典型故事.md`，标签选用权威白名单：`tags: ["AI-Agent/coding", "AI-Agent/UI", "CaseStudy", "创业"]`（编码智能体主线 + 界面形态变革 + 产品案例复盘 + 商业/组织视角）；
  - 提炼 7 条核心要点：内部多线赛马合流（o1 让编程重回最高优先级、Embiricos/Tibo/Glaese 跨学科团队）、2025-05 Codex Cloud 过早押注云端折戟（外部配置成本与不可打断 vs Claude Code 本地终端先行）、Tibo 转向本地并以 Rust 重写与界面解耦的底层 Agent、桌面 App 取消代码编辑器的冒险决定、Codex 专属模型线独立快速迭代（GPT-5.1/5.2/5.3 Codex）、从边角项目反转为 ChatGPT 桌面底座（2026-07-09 并入）、以《创新者的窘境》视角沉淀模型公司做产品方法论（四条增长曲线、内部创业公司组合、用 AI 开发 AI）。
- **联动实体与概念**：
  - `[[entities/实体_Codex]]`：既有实体页大幅增量（产品演化史时间线、Cloud 折戟与本地重写、桌面 App 与 ChatGPT 底座反转），追加本 Source；
  - `[[entities/实体_OpenAI]]`、`[[entities/实体_GPT系列]]`、`[[entities/实体_Claude_Code]]`：增量更新并追加本 Source；
  - `[[concepts/概念_RSI递归自我改进]]`：补充 Tibo 团队「自举」（bootstrapping）工业级案例并追加本 Source；
  - 实体_Cursor、实体_Anthropic、实体_Gemini、实体_DeepMind 为正文双链提及，未单独立项修改。
- **总索引挂载**：`wiki/index.md` 挂载 Source 条目（AI-Agent 分区）并同步更新 `[[实体_Codex]]`、`[[实体_GPT系列]]` 条目描述。

## [2026-10-25] ingest | Clippings/IDG、腾讯、红杉参投，融资超2亿美元：上线一个月，和Today聊聊Personal AI的新观察.md -> raw/articles/ -> wiki/sources/IDG腾讯红杉参投_和Today聊聊Personal_AI的新观察.md (+ entities/实体_Today, concepts/概念_Personal_Agent_个人智能体, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/IDG、腾讯、红杉参投，融资超2亿美元：上线一个月，和Today聊聊Personal AI的新观察.md` 物理移动至 `raw/articles/` 同名归档（全角冒号保留原样）；
  - 创建来源摘要 `wiki/sources/IDG腾讯红杉参投_和Today聊聊Personal_AI的新观察.md`，选用标签 `CaseStudy/personal-agent`（品类叶子，本文为该标签国内侧首批适用文章）+ `AI-Agent/memory`（主动性-个性化-记忆耦合与 Evaluation 体系为实质论述对象）+ `创业`（融资超 2 亿美元与商业化模式讨论）；
  - 核心提炼 7 条要点：Today AI 融资与齐俊元团队背景、国内外落地场景分化（国内日程/待办/知识管理/类CRM 长期任务）、主动性是 Aha Moment 且与记忆耦合、垂直起点通用终局与 Context"化学反应"壁垒、Evaluation 体系与归因优先于 Memory 单点突破（Rubrics 裁判与三状态模拟用户）、自训模型的智能-效果-成本"不可能三角"、"先证明有用再谈赚钱"的商业化原则；
- **新建实体 `entities/实体_Today`**（准入依据：全文访谈对象、被深入讨论远超 3 句，含融资/团队/产品定位/工程判断等独有事实，预期与 Muse 等 Personal Agent 品类页面交叉引用）：维护 `timeline` 双时态记录 funding（2026-10-21 宣布）与 product_status（海外订阅制 / 国内 9-24 上线暂不收费）；
- **联动更新**：`concepts/概念_Personal_Agent_个人智能体` 增补第 5 节品类格局第 6 条（国内外场景分化与 Evaluation 工程重心）、追加 sources 与 `Personal AI` 别名；`wiki/index.md` 挂载 Source 与实体_Today 条目。

## [2026-10-25] ingest | Clippings/深度讨论 Personal Agent：“最互联网”的 AI 命题.md -> raw/articles/ -> wiki/sources/深度讨论Personal_Agent_最互联网的AI命题.md (+ entities/实体_Muse, concepts/概念_Personal_Agent_个人智能体, wiki/index.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/深度讨论 Personal Agent：“最互联网”的 AI 命题.md` 物理移动至 `raw/articles/` 同名归档（全角冒号保留原样）；
  - 创建来源摘要 `wiki/sources/深度讨论Personal_Agent_最互联网的AI命题.md`，选用标签 `CaseStudy/personal-agent`（品类叶子首批适用文章）+ `创业`（成本测算、收费模式与"大厂 vs 独立团队"竞争分析为核心内容之一）；
  - 核心提炼 7 条要点：品类爆发与"最互联网"命题、主动性对 Chatbot 的"推荐 vs 搜索"范式跃迁、Muse 需求验证（约 300 万 DAU、导流 60%-70%）与第 14 天留存反转及 10% 主动交互瓶颈、最明确场景（定期补货/跨渠道比价/个人财务）与"iPhone 时刻"论断、模型与 Context 分工判断（换 CPU 类比、主 Agent 调用专业 Agent）、生态接入摩擦与 Personal Agent Protocol（Meta、Sierra 联合 Instinct/Shopify/Stripe/Walmart）及瑞幸 MCP、成本测算（Morgan Stanley 月 10-18 美元、团队实测 50-100 美元）与免费模式商业化缺口（ARPP 5.62 美元对照）；
- **联动更新既有页面（均经 Search-Before-Create 复核，未新建重复页面）**：
  - `entities/实体_Muse` 追加 sources 并新增"市场表现与品类竞争"小节（单源转述口径标注，含 Nat Friedman/OpenClaw 启发、Goals+ideas、企业版、Muse Wonder、Amazon 屏蔽事件与成本数据）；
  - `concepts/概念_Personal_Agent_个人智能体` 增补第 5 节"品类格局与商业化约束（2026-10 多源观察）"前 5 条并追加 sources；
  - `wiki/index.md` 挂载 Source 条目并同步概念条目摘要。

## [2026-10-25] governance | 产品品类标签体系升级：新增 CaseStudy/personal-agent，AI-Agent/data-agent 级联迁移至 CaseStudy/data-agent
- **标签结构决策（用户明确批准）**：
  - 用户确认 `CaseStudy` 承担产品品类定位，采用「双轨升级」方案：顶层平铺 `CaseStudy` 保留横切用法（存量 9 篇不受影响），同时新增同名分支 `CaseStudy` 承载产品品类叶子；
  - 新增分支叶子 `CaseStudy/personal-agent`（描述："Personal Agent 产品品类：以个人助理/私人智能体为核心形态的 AI 产品（产品设计、主动性、记忆与长期陪伴）"）；
  - 用户指示 `data-agent` 不应挂在 AI-Agent 技术分支下，应归入产品品类：L3 级联重命名 `AI-Agent/data-agent → CaseStudy/data-agent`，Dry-run 预演 12 篇与方案一致后 `--apply` 执行。
- **涉及文档全量更新清单（12 篇）**：
  - Concepts (3 篇)：`[[concepts/概念_AI_Ready_Data_AI就绪数据]]`、`[[concepts/概念_M_Schema_增强元数据模式]]`、`[[concepts/概念_Schema_Linking_数据库模式联接]]`
  - Sources (3 篇)：`[[sources/企业落地NL2SQL_AI-ready_data与小模型]]`、`[[sources/腾讯ABI工程架构探索与实践]]`、`[[sources/腾讯OlaChat_LLM智能数据分析平台实践]]`
  - Entities (2 篇)：`[[entities/实体_Qwen2.5-Coder]]`、`[[entities/实体_腾讯OlaChat]]`
  - Raw 归档 (4 篇)：对应 4 篇底座文献同步更新。
- **Personal Agent 品类首批打标**：
  - `[[sources/Meta复盘Muse_Agent怎么才能像一个人长期存在]]` 与 `[[entities/实体_Muse]]` 增补 `CaseStudy/personal-agent` 标签（保留原 AI-Agent/UI、AI-Agent/memory 技术叶子）。
- **总索引同步与健康度自检**：
  - `wiki/index.md` 全量同步 10 处 `CaseStudy/data-agent` 标注与 2 处 Muse 条目标注；
  - 运行 `tag_manager.py validate CaseStudy/data-agent`、`validate CaseStudy/personal-agent` 校验通过；
  - 运行 `vault_lint.py lint` 强制检查全部合格（100% 索引挂载、0 死链、面试隔离审计通过）。

## [2026-10-23] ingest | Clippings/面试不管问你啥，就记住一个话术原则.md -> raw/articles/ -> wiki/sources/ (+ wiki/sources/面试不管问你啥，就记住一个话术原则.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/面试不管问你啥，就记住一个话术原则.md` 物理移动至 `raw/articles/面试不管问你啥，就记住一个话术原则.md`；
  - 创建来源摘要 `wiki/sources/面试不管问你啥，就记住一个话术原则.md`，规范化 Frontmatter `tags: ["面试"]`；
  - 核心提炼“用过程代替结果、用细节撑住可信度”的唯一底层话术原则，拆解自我介绍“起点—转折—沉淀”成长线叙事、求职动机“业务观察 + 精准补位”应答结构、优缺点“可迁移行为模式 + 自我校准修复机制”以及“把答案装进经历里而非装进形容词里”的通用表达法则；
  - **面试图谱隔离铁律落地**：打上 `tags: ["面试"]`，正文全部保持纯文本，严禁向实体与概念出链，严禁联动或新建实体/概念，正文末尾仅保留物理文献链接；
- **总索引挂载**：
  - 在 `wiki/index.md` 的 Sources 分类挂载 `[[面试不管问你啥，就记住一个话术原则]]`。

## [2026-10-23] ingest | Clippings/腾讯WXG一面挂了，挂在一道大数乘法上  ！！！.md -> raw/articles/ -> wiki/sources/ (+ wiki/sources/腾讯WXG一面挂了，挂在一道大数乘法上  ！！！.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/腾讯WXG一面挂了，挂在一道大数乘法上  ！！！.md` 物理移动至 `raw/articles/腾讯WXG一面挂了，挂在一道大数乘法上  ！！！.md`；
  - 创建来源摘要 `wiki/sources/腾讯WXG一面挂了，挂在一道大数乘法上  ！！！.md`，规范化 Frontmatter `tags: ["面试"]`；
  - 核心提炼大数乘法手撕与脏题拆解、“AI 写业务代码越顺手撕脏题越重要”的本质剖析、C++ 原子计数与无锁并发、Coding Agent 记忆体系与模型选型、Claude Code 架构对比、Agent 评测体系、云端容器迁移与上下文状态恢复、长任务 Goal 防漂移、模型强弱下的工程补偿策略，以及“简历借产物”必被问穿的挂面教训；
  - **面试图谱隔离铁律落地**：打上 `tags: ["面试"]`，正文中所有技术专名与框架工具（大数乘法、C++、std::atomic、Coding Agent、Claude Code、Codex、AST、Checkpoint 等）均保持纯文本，严禁向实体与概念出链，严禁联动或新建实体/概念，正文末尾仅保留物理文献链接；
- **总索引挂载**：
  - 在 `wiki/index.md` 的 Sources 分类挂载 `[[腾讯WXG一面挂了，挂在一道大数乘法上  ！！！]]`。

## [2026-10-22] ingest | Clippings/AI Agent工程师字节二面，通过.md -> raw/articles/ -> wiki/sources/ (+ wiki/sources/AI Agent工程师字节二面，通过.md)
- **剪藏归档与来源摘要创建**：
  - `Clippings/AI Agent工程师字节二面，通过.md` 物理移动至 `raw/articles/AI Agent工程师字节二面，通过.md`；
  - 创建来源摘要 `wiki/sources/AI Agent工程师字节二面，通过.md`，规范化 Frontmatter `tags: ["面试"]`；
  - 核心提炼 Text-to-SQL 准确率可用性与数据知识治理、问题改写与 Schema 选表前置解耦、通用任务智能体 Agent Loop 与长任务稳定性、以 MCP/Skill 为核心的平台化演进、有状态 Agent 与无状态 Web 服务协调的部署运维状态机，以及面试复盘反思（职责边界先讲、可用性防线、前置条件明确、架构拒绝口号化）；
  - **面试图谱隔离铁律落地**：打上 `tags: ["面试"]`，正文中所有技术专名与框架工具（Text-to-SQL、Agent Loop、MCP、Skill、CLI、SQL、大模型）均保持纯文本，严格禁止向实体与概念出链，严禁联动或新建实体/概念，正文末尾仅保留物理文献链接；
- **总索引挂载**：
  - 在 `wiki/index.md` 的 Sources 分类挂载 `[[AI Agent工程师字节二面，通过]]`。

## [2026-10-22] ingest | 面试文章批量入库与图谱隔离 (+ wiki/sources/字节大模型算法三面，扒到最后我发现简历是自己挖的坑.md, wiki/sources/2026-10-15_A-tricky-LLM-interview-question_1a141d112851aa57.md)
- **剪藏与邮件物理归档**：
  - `Clippings/字节大模型算法三面，扒到最后我发现简历是自己挖的坑.md` 物理移动至 `raw/articles/字节大模型算法三面，扒到最后我发现简历是自己挖的坑.md`，规范化 Frontmatter `tags: ["面试"]`；
  - `Clippings/emails/dailydoseofds/2026-10-15_A-tricky-LLM-interview-question_1a141d112851aa57.md` 物理移动至 `raw/articles/2026-10-15_A-tricky-LLM-interview-question_1a141d112851aa57.md`，规范化 Frontmatter `tags: ["面试"]`；
  - 运行 `uv run scripts/mail_pipeline.py reconcile`，完成邮件管线对账与状态同步（reconciled_articles=1）；
  - 严格执行即用即清纪律，确认 `tmp/sanitized/` 无任何残留。
- **来源摘要创建与面试隔离铁律落实**：
  - 创建 `wiki/sources/字节大模型算法三面，扒到最后我发现简历是自己挖的坑.md`：提炼三面高压深度质询本质、项目因果归因防线（简历指标提升 12% 深挖 40 分钟）、底层算力复杂度推导与损失函数手写、递进代码手撕及“宁薄勿假”的简历逆向工程原则；
  - 创建 `wiki/sources/2026-10-15_A-tricky-LLM-interview-question_1a141d112851aa57.md`：提炼迁移高速 GPU 后 Kernel 变快但 Token 生成延迟几乎不变的经典反直觉面试题，深度剖析自回归解码阶段 CPU 算子发射开销（Launch Overhead）与空闲等待间隙，详解 CUDA Graphs 批捕获与重放机制及其显存/预热权衡；
  - **面试图谱隔离铁律落地**：两篇摘要均打上 `tags: ["面试"]`，正文提及的技术专名、算法模型、框架工具（如 Transformer、VAE、SFT、RL、CUDA Graphs、vLLM、TensorRT-LLM 等）全部保持纯文本，严禁向概念/实体出链，严禁联动或新建任何概念与实体，正文末尾仅保留物理文献链接。
- **总索引挂载**：
  - 在 `wiki/index.md` 的 Sources 分类挂载 2 篇新增摘要页。

## [2026-10-22] ingest | Clippings/AI 搜索是怎么做出来的.md -> raw/articles/AI 搜索是怎么做出来的.md -> wiki/sources/AI 搜索是怎么做出来的.md (+ 实体_腾讯元宝; 更新 概念_Agentic_Web_Search_智能体网络搜索)
- **剪藏归档与来源摘要创建**：
  - `Clippings/AI 搜索是怎么做出来的.md` 物理归档移动至 `raw/articles/AI 搜索是怎么做出来的.md`；
  - 派生临时只读净化视图 `tmp/sanitized/` 阅读提炼，提炼完成后立即物理删除，严格遵守即用即清纪律；
  - 创建来源摘要 `wiki/sources/AI 搜索是怎么做出来的.md`，标签选用白名单 `tags: ["AI-Agent/tool-calling", "RAG/retrieval"]`，深度提炼面向 Agent 时代 AI 搜索的四大工程挑战（检索词双向反馈闭环、信源真伪三级打分与 AIGC/GEO 攻防、垂类插件系统秒级时效补齐、千亿混合索引与 Gist Token 算力压缩）及 API/MCP/Skill 原子化交付范式。
- **实体与概念图谱联动**：
  - 新建实体 `[[entities/实体_腾讯元宝]]`：记录腾讯元宝作为 AI 智能助手与企业级 AI 搜索开放平台，其核心技术创新（千亿级混合索引、Gist Token 缓存解耦、双向反馈闭环、垂类插件系统）与接入形态（API、MCP、Skill）；
  - 增量更新概念 `[[concepts/概念_Agentic_Web_Search_智能体网络搜索]]`：在 sources 中追加溯源，补充元宝搜索工业级落地的四大工程解法与原子化检索与多跳规划解耦机制。
- **总索引同步挂载**：
  - 在 `wiki/index.md` 中的 Sources 章节挂载 `[[AI 搜索是怎么做出来的]]`；
  - 在 Entities 章节挂载 `[[entities/实体_腾讯元宝]]`。

## [2026-10-21] migration | 面试材料与项目复习文档结构化迁移至 find-jobs (- 综述_大模型算法岗面试题全集, - 综述_大模型算法与AI系统面试全景图谱)
- **迁移背景与意图**：
  - 响应用户求职与简历重构需求，将针对面试准备构建的过往工作项目材料（`workdocs/interview/` 下 6 篇专项深度解析 + 1 篇总纲 + 1 篇 Handoff）以及 `wiki/overview/` 下的 2 篇面试综述材料迁移至 `find-jobs` 仓库中的 `documents/` 统一管理。
- **目标目录与分类布局**：
  - `find-jobs/documents/projects/`：收拢 6 个核心项目 STAR 深度指南、总览总纲与虎鲸 AI Handoff；
  - `find-jobs/documents/interview-prep/`：收拢《综述_大模型算法岗面试题全集.md》与《综述_大模型算法与AI系统面试全景图谱.md》；
  - `find-jobs/documents/README.md`：建立求职文档中心全景索引。
- **图谱索引更新与健康度验证**：
  - 从 `wiki/index.md` 的 Overview 章节移除被迁移的两篇面试综述挂载；
  - 运行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，100% 通过图谱健康检查与死链审计（零死链）。

## [2026-10-20] ingest | 批量剪藏入库 (+ wiki/sources/强烈推荐mattpocock(grill-me)系列skill，分享下我的使用心得.md, wiki/sources/How to Build Wealth as a Career Person.md, 实体_Matt_Pocock, 概念_Career_Capital_职业资本)
- **剪藏归档与来源摘要创建**：
  - `Clippings/强烈推荐mattpocock(grill-me)系列skill，分享下我的使用心得.md` 归档移动至 `raw/articles/强烈推荐mattpocock(grill-me)系列skill，分享下我的使用心得.md`；
  - 创建来源摘要 `wiki/sources/强烈推荐mattpocock(grill-me)系列skill，分享下我的使用心得.md`，标签选用权威白名单 `tags: ["Skill/claude-code", "AI-Agent/coding"]`，提炼六阶段工程化路径（0-5 阶段）、Smart Zone 上下文有效区控制、文档驱动会话解耦及双 Subagent 对抗审查；
  - `Clippings/How to Build Wealth as a Career Person.md` 归档移动至 `raw/articles/How to Build Wealth as a Career Person.md`；
  - 创建来源摘要 `wiki/sources/How to Build Wealth as a Career Person.md`，标签选用权威白名单 `tags: ["Life"]`，提炼职场作为财富引擎、文凭到结果的交付演进、五维资本模型、所有权思维与自动化资产转化系统。
- **实体与概念图谱联动**：
  - 新建实体 `[[entities/实体_Matt_Pocock]]`：记录其作为 TypeScript 专家与 AI Coding Agent 工作流设计者，构建的规范驱动开发与 Smart Zone 工具链；
  - 新建概念 `[[concepts/概念_Career_Capital_职业资本]]`：系统化沉淀 Cal Newport 提出的职业资本理论，展开五维资本（技能、声誉、关系、知识、财务）协同模型与资本兑换跃迁机制；
  - 增量更新概念 `[[concepts/概念_Context_Rot_上下文衰退]]`：在 sources 中追加溯源，补充 Smart Zone 别名及 Matt Pocock 将任务拆分至 200K 黄金区间内由新 Session 独立执行的工程实践；
  - 增量更新概念 `[[concepts/概念_Spec_Driven_Development_规范驱动开发]]`：在 sources 中追加溯源，补充 Matt Pocock 的五步工程化落地实践（setup -> grill-with-docs -> to-spec -> to-ticket -> implement -> code-review）。
- **总索引同步挂载**：
  - 在 `wiki/index.md` 的 Sources 分类挂载 2 篇新增摘要页；
  - 在 Concepts 分类挂载 `[[concepts/概念_Career_Capital_职业资本]]`；
  - 在 Entities 分类挂载 `[[entities/实体_Matt_Pocock]]`。

## [2026-10-19] governance | 面试文章图谱防污染与来源隔离纪律落地 (+ AGENTS.md v1.4.0, scripts/vault_lint.py, 16 篇面试文章清洗)
- **总纲规范修订 (AGENTS.md v1.4.0)**：
  - 修订 §2.7，升级为《面试与面经来源隔离与图谱防污染约束》，严禁带有 `面试` 标签的文章作为任何实体、概念或对比页的信息来源（sources），严禁向概念/实体产生任何正文出链（WikiLinks Outlinks），正文必须使用普通纯文本；
  - 明确允许用途：专题面经问题集/面试总结文章（`wiki/overview/` 中自身带有 `面试` tag 的综述页）可单向引用面试 Source 文章，但本身不得反向沉淀为概念/实体；
  - 修订 §4.1 Ingest SOP 步骤 3 与 4，增加对 `面试` 标签文章在维基双链构建与概念/实体联动时的强制例外拦截。
- **校验工具加固 (scripts/vault_lint.py)**：
  - 在【检查 0】中严格禁止除带 `面试` tag 的综述页之外的任何末端产物（concepts/entities/comparisons/overview）以面试文章作为 `sources`；
  - 新增【检查 2.5：面试文章图谱隔离与双向链接审计】，拦截面试 Source 文章指向概念/实体的出链，以及概念/实体反向指向面试文章的入链。
- **存量面试文章图谱清洗**：
  - 批量扫描全库 19 篇带有 `面试` 标签的 Source 摘要页，清洗其中的 16 篇；
  - 彻底移除尾部 `## 关联概念/实体` 区块，并将正文内部的 `[[concepts/...]]` 与 `[[entities/...]]` 转化为自然纯文本，阻断向概念/实体反向注入 Backlinks 与虚加入度。
- **验收验证**：运行 `uv run scripts/vault_lint.py lint` 100% 通过全项图谱健康检查。

## [2026-10-15] ingest | raw/articles/腾讯15年资深后台工程师，转战大模型推理的抉择.md -> wiki/sources/腾讯15年资深后台工程师_转战大模型推理的抉择.md (+ 实体_SGLang, 概念_LLM推理两阶段, 概念_AI_Native_Infra_AI原生基建, 概念_KV_Cache_键值缓存)
- **剪藏归档与摘要构建**：
  - 原始剪藏从 `Clippings/腾讯15年资深后台工程师，转战大模型推理的抉择.md` 物理归档移动至 `raw/articles/腾讯15年资深后台工程师，转战大模型推理的抉择.md`；
  - 创建一级产物 `wiki/sources/腾讯15年资深后台工程师_转战大模型推理的抉择.md`，提炼资深工程师归零抉择、大模型推理工程三层架构（业务/调度/算子）、算力显存通信权衡、PD 分离架构、同批次共享前缀与 Beam Search 实战、传统通用 Infra 向 AI 与 Agent Infra 迁移（小卖部模式 vs 旅馆模式）；
  - 标签选用权威白名单：`tags: ["Infra/serving", "LLM/inference", "CaseStudy"]`；
  - 文末精准建立物理文献插链：`> 📎 **物理文献**：[[raw/articles/腾讯15年资深后台工程师，转战大模型推理的抉择.md]]`。
- **实体与概念图谱联动更新**：
  - 新建实体 `[[entities/实体_SGLang]]`：补充 LMSYS 团队开源的高性能推理框架定位、RadixAttention 树状前缀缓存、调度运行时及作者落地高性能 Beam Search（合入 v0.5.19）等实证信息；
  - 增量更新概念 `[[concepts/概念_LLM推理两阶段]]`：在 sources 中追加溯源，补充 Prefill / Decode (PD) 分离解耦架构以及大模型推理系统工程三层架构与指标体系；
  - 增量更新概念 `[[concepts/概念_AI_Native_Infra_AI原生基建]]`：在 sources 中追加溯源，系统补充通用 Infra 与 AI Infra 的同源与分野（系统设计思想同源，资源模型迥异），以及 Agent 服务范式跃迁（小卖部模式 vs 旅馆模式）；
  - 增量更新概念 `[[concepts/概念_KV_Cache_键值缓存]]`：在 sources 中追加溯源，补充同批次共享前缀注意力优化（Shared Prefix Attention in Batch）与 Beam Search 束搜索下的树状 KV Cache 复用挑战。
- **总索引挂载**：
  - 在 `wiki/index.md` 中的 Sources 章节挂载 `[[腾讯15年资深后台工程师_转战大模型推理的抉择]]`；
  - 在 `wiki/index.md` 中的 Entities 章节挂载 `[[entities/实体_SGLang]]`。

## [2026-10-15] ingest | raw/articles/一文拆解Jev架构：一个判断模型是怎么被拼出来的.md -> wiki/sources/一文拆解Jev架构_一个判断模型是怎么被拼出来的.md (+ 实体_Jev, 概念_Decision_Model_专用判断模型, 概念_RLCD校准决策强化学习)
- **剪藏归档与摘要构建**：
  - 原始剪藏从 `Clippings/一文拆解Jev架构：一个判断模型是怎么被拼出来的.md` 物理归档移动至 `raw/articles/一文拆解Jev架构：一个判断模型是怎么被拼出来的.md`；
  - 创建一级产物 `wiki/sources/一文拆解Jev架构_一个判断模型是怎么被拼出来的.md`，深度解密 Jev 专用判断模型的接口形态（State/Questions/三大原语与推测性并发）、反向解密架构四部曲（KV Cache 冻结共享、注意力掩码/独立分支物理隔离、指针头与候选间注意力交互、无自回归首位 Logits 提取）、RLCD 训练与成对陷阱题，以及两大约束边界（困难多步任务跛足与呈现位置脆弱性）与 Agent 端到端延迟倒挂经济账；
  - 标签选用权威白名单：`tags: ["LLM/inference", "AI-Agent/tool-calling", "LLM/arch"]`；
  - 文末精准建立物理文献插链：`> 📎 **物理文献**：[[raw/articles/一文拆解Jev架构：一个判断模型是怎么被拼出来的.md]]`。
- **实体与概念图谱联动更新**：
  - 增量更新实体 `[[entities/实体_Jev]]`：追加来源溯源，系统补充 State/Questions 接口与三大原语（Noul/Choice/Score）、反向解密架构四部曲机制、困难多步与算术推理局限、位置敏感度与泛化脆弱性，以及 Agent 前置拦截的总延迟倒挂风险；
  - 增量更新概念 `[[concepts/概念_Decision_Model_专用判断模型]]`：追加来源溯源，补充选项交互机制（指针头 vs 候选间注意力模块）、状态单次 Prefill 冻结与题目物理隔离，以及适用选型权衡边界与端到端延迟陷阱；
  - 增量更新概念 `[[concepts/概念_RLCD校准决策强化学习]]`：追加来源溯源，补充成对陷阱题设计（防 Reward Hacking）、LoRA 教师蒸馏与客观事实概率的理论鸿沟，以及温度缩放仅下调全局自信无法提升自知分辨力的局限。
- **总索引挂载**：
  - 在 `wiki/index.md` 中的 Sources 章节挂载 `[[一文拆解Jev架构_一个判断模型是怎么被拼出来的]]`。

## [2026-10-15] ingest | raw/articles/秋招AI岗面试心得：从准备到上岸的完整方法论.md -> wiki/sources/秋招AI岗面试心得_从准备到上岸的完整方法论.md
- **剪藏归档与摘要构建**：
  - 原始剪藏从 `Clippings/秋招AI岗面试心得：从准备到上岸的完整方法论.md` 物理归档移动至 `raw/articles/秋招AI岗面试心得：从准备到上岸的完整方法论.md`；
  - 派生临时只读净化视图 `tmp/sanitized/` 阅读提炼，完成后立即物理删除净化视图，严格遵守即用即清纪律；
  - 创建一级产物 `wiki/sources/秋招AI岗面试心得_从准备到上岸的完整方法论.md`，提炼面试考察逻辑演进（从背诵八股到项目深挖与开放设计）、AI Coding 业务笔试心法、简历 STAR 量化、高频追问防线与复盘 SOP；
  - 严格遵守 §5 CAUTION 3 铁律，打独占标签 `tags: ["面试"]`；严格遵守 §2.7 隔离约束，严禁作为任何实体或概念页面的 sources。
- **总索引挂载**：
  - 在 `wiki/index.md` 中的 Sources 章节挂载 `[[秋招AI岗面试心得_从准备到上岸的完整方法论]]`。

## [2026-10-15] ingest | raw/articles/从循环到向量化：NumPy提速的7个关键思维.md -> wiki/sources/从循环到向量化_NumPy提速的7个关键思维.md (+ 概念_Python循环优化技巧)
- **剪藏归档与摘要构建**：
  - 原始剪藏从 `Clippings/从循环到向量化：NumPy提速的7个关键思维.md` 物理归档移动至 `raw/articles/从循环到向量化：NumPy提速的7个关键思维.md`；
  - 派生临时只读净化视图 `tmp/sanitized/` 阅读提炼，完成后立即物理删除净化视图，严格遵守即用即清纪律；
  - 创建一级产物 `wiki/sources/从循环到向量化_NumPy提速的7个关键思维.md`，系统提炼从逐个遍历到向量化变换的 7 大关键思维（布尔掩码、广播对齐与 keepdims、np.select/where 分支、花式索引查表、np.einsum 张量运算及 np.vectorize/apply_along_axis 伪向量化陷阱）；
  - 标签选用权威白名单 `tags: ["Skill/python"]`。
- **概念知识图谱联动更新**：
  - 增量更新既有概念 `[[concepts/概念_Python循环优化技巧]]`：补全 Frontmatter `aliases` 别名矩阵，在 `sources:` 中追加本篇摘要溯源，增量沉淀“NumPy 向量化进阶思维（从遍历到变换）”章节及选型优先级法则。
- **总索引挂载**：
  - 在 `wiki/index.md` 中的 Sources 章节挂载 `[[从循环到向量化_NumPy提速的7个关键思维]]`；同步更新 `[[概念_Python循环优化技巧]]` 的条目描述。

## [2026-10-13] ingest | raw/articles/DeepSeek Harness 插件生态解析.md -> wiki/sources/DeepSeek_Harness_插件生态解析.md (+ affected entities/concepts)
- **剪藏归档与摘要构建**：
  - 原始剪藏从 `Clippings/DeepSeek Harness 插件生态解析.md` 物理归档移动至 `raw/articles/DeepSeek Harness 插件生态解析.md`；
  - 创建一级产物 `wiki/sources/DeepSeek_Harness_插件生态解析.md`，提炼基于 Cordis 微内核的声明式插件机制、4,349 个仓库生态数据与四大演进趋势；
  - 标签选用权威白名单 `tags: ["AI-Agent/coding", "AI-Agent/skill"]`。
- **知识图谱联动更新**：
  - 增量更新实体 `[[entities/实体_DeepSeek_Harness]]`：补充插件生态规模、manifest 规范、右侧边栏总线演进及文末支撑来源；
  - 增量更新实体 `[[entities/实体_Cordis]]`：补充 `cordis.patch.yml` 声明式能力织入与 npm 插件包分发模型及文末支撑来源；
  - 增量更新概念 `[[concepts/概念_Harness_Engineering_宿主编排工程]]`：补充宿主外壳扩展范式（从单体工具到二级总线与远程审批管道）及插件权限隔离思考，追加溯源。
- **总索引挂载**：
  - 在 `wiki/index.md` 中挂载 `[[DeepSeek_Harness_插件生态解析]]`。

## [2026-10-12] governance | 标签正交性重构：AI-Agent/AI-BI 级联重命名为 AI-Agent/data-agent
- **标签重命名与白名单更新**：
  - 用户明确授权发起 L3 级联重命名：将垂直业务属性标签 `AI-Agent/AI-BI` 重构更名为技术范式标签 `AI-Agent/data-agent`；
  - 调用 `scripts/tag_manager.py rename AI-Agent/AI-BI AI-Agent/data-agent --apply` 原子级联更新全库 12 篇文档 Frontmatter 及白名单 `tags.json`。
- **涉及文档全量更新清单**：
  - Concepts (3 篇)：`[[concepts/概念_AI_Ready_Data_AI就绪数据]]`、`[[concepts/概念_M_Schema_增强元数据模式]]`、`[[concepts/概念_Schema_Linking_数据库模式联接]]`
  - Sources (3 篇)：`[[sources/企业落地NL2SQL_AI-ready_data与小模型]]`、`[[sources/腾讯ABI工程架构探索与实践]]`、`[[sources/腾讯OlaChat_LLM智能数据分析平台实践]]`
  - Entities (2 篇)：`[[entities/实体_Qwen2.5-Coder]]`、`[[entities/实体_腾讯OlaChat]]`
  - Raw 归档 (4 篇)：对应 4 篇底座文献同步更新。
- **总索引同步与健康度自检**：
  - 同步更新 `wiki/index.md` 中所有相关 Source、Concept、Entity 及分类标题的标签标注；
  - 运行 `scripts/tag_manager.py validate AI-Agent/data-agent` 校验通过；
  - 运行 `scripts/vault_lint.py lint` 100% 绿灯通过（0 死链、100% 索引挂载）。

## [2026-10-12] governance | 新增标准横切标签 CaseStudy 与典型企业工业落地文献标签治理
- **新增审批标签入库**：
  - 用户明确审批通过：新增顶层横切标准标签 `CaseStudy`（描述："企业或组织在特定业务场景中的系统设计、架构演进与工业落地经验分享"），已通过 `scripts/tag_manager.py add` 写入权威白名单 `tags.json`。
- **全库首批工业落地经验文献打标**：
  - 更新 9 篇高价值企业真实场景落地 Source 摘要页 frontmatter 中的 `tags` 数组，增补 `CaseStudy` 标签：
    1. `[[sources/MTFM_美团统一推荐基座大模型在外卖多业务场景的落地实践]]` (`Recommendation`, `Infra/serving`, `CaseStudy`)
    2. `[[sources/美团搜索查询改写实践]]` (`RAG/query`, `CaseStudy`)
    3. `[[sources/腾讯ABI工程架构探索与实践]]` (`AI-Agent/AI-BI`, `CaseStudy`)
    4. `[[sources/腾讯OlaChat_LLM智能数据分析平台实践]]` (`AI-Agent/AI-BI`, `CaseStudy`)
    5. `[[sources/企业落地NL2SQL_AI-ready_data与小模型]]` (`AI-Agent/AI-BI`, `CaseStudy`)
    6. `[[sources/ES企业AI搜索实践]]` (`RAG/retrieval`, `CaseStudy`)
    7. `[[sources/淘宝直播数字人_LLM文案生成技术]]` (`LLM/arch`, `CaseStudy`)
    8. `[[sources/淘宝直播数字人_TTS语音合成技术]]` (`TTS`, `CaseStudy`)
    9. `[[sources/Dropbox基于DSPy优化Dash Chat评估与提示词]]` (`AI-Agent/coding`, `AI-Agent/prompt-engineering`, `CaseStudy`)
- **总索引同步与健康度自检**：
  - 在 `wiki/index.md` 中同步更新上述 9 篇文献的标签标注。
  - 运行 `tag_manager.py validate CaseStudy` 验证通过；
  - 运行 `vault_lint.py lint` 100% 绿灯通过（0 死链、100% 挂载）。

## [2026-10-12] ingest | Batch 2: MTFM 美团统一推荐基座大模型在外卖多业务场景的落地实践 (+ 实体_MTFM, 概念_Target_Attention_目标注意力)
- **文章入库与物理归档**：
  - 将 `Clippings/MTFM：美团统一推荐基座大模型在外卖多业务场景的落地实践  美团 · 技术团队.md` 物理移动至 `raw/articles/` 归档。
- **构建 Source 摘要页**：
  - 创建 `[[sources/MTFM_美团统一推荐基座大模型在外卖多业务场景的落地实践]]`：系统提炼美团技术团队 KDD 2026 收录的统一推荐基座大模型 MTFM 落地实践，解构异构 Tokenizer、动态因果掩码、混合注意力（Target:Full=3:1）、Target Scale-Up、User-Level 算力复用及定制 Triton 算子，剖析外卖多场景统一精排与 192 GFLOPs 下降低 24% 推理成本的架构演进；文末附物理文献插链。
- **概念与实体图谱新建与联动**：
  - 新建 `[[entities/实体_MTFM]]`：美团外卖多业务统一推荐精排基座大模型（KDD 2026），详细记录架构特性、混合注意力、User-Level 训练范式与业务增益指标。
  - 新建 `[[concepts/概念_Target_Attention_目标注意力]]`：确立工业推荐长序列精排核心机制，梳理 DIN 到 STCA 与 MTFM 混合注意力演进、Target Scale-Up 与表征防坍缩策略，严格落实三分层命名与 aliases 矩阵。
  - 增补 `[[entities/实体_美团]]`：Frontmatter sources 追加 MTFM 来源，正文增补统一推荐基座大模型（MTFM）与外卖多业务落地实践；关联模块打通 `[[entities/实体_MTFM]]` 双链。
  - 增补 `[[concepts/概念_Muon优化器]]`：Frontmatter sources 追加 MTFM 来源，aliases 补齐别名矩阵，正文增补 Newton-Schulz 迭代正交化数学机理与美团 MTFM 针对小矩阵的批处理并行加速（加速 241%、吞吐提升 19%）实战；文末追加来源双链。
- **总索引挂载与确定性自检**：
  - 在 `wiki/index.md` 顶端全量注册 1 篇新 Source 摘要、1 个新 Concept 页面及 1 个新 Entity 页面。

## [2026-10-12] ingest | Batch 1: Token科普级综述 & Brownfield Agentic Engineering (+ 概念_BPE_字节对编码, 概念_Brownfield_Agentic_Engineering_棕地智能体工程)
- **文章入库与物理归档**：
  - 将 `Clippings/这是一篇把"Token"讲明白的科普级综述！.md` 物理移动至 `raw/articles/` 归档。
  - 将 `Clippings/Brownfield Agentic Engineering.md` 物理移动至 `raw/articles/` 归档。
- **构建 Source 摘要页**：
  - 创建 `[[sources/这是一篇把Token讲明白的科普级综述]]`：系统提炼谷歌牵头32位学者154页Token化综述精要，解构Token编号机制、BPE高频相邻字符对贪心合并与非全局最优、数位切割破坏算术与字母计数受损根因、跨语言Token膨胀与计费不平等、94%模型复制分词器现状、Glitch Tokens/同形字符安全注入及无分词（字节级/视觉化）替代路线；文末附物理文献插链。
  - 创建 `[[sources/Brownfield_Agentic_Engineering]]`：系统提炼 Addy Osmani 针对遗留代码库的棕地智能体工程方法论，剖析红黄绿三色分区治理（Zones）、特征化测试（Characterization Tests）机械化锁定旧行为、持久化调研备忘录（Comprehension Memo）防止会话考古浪费、每一次纠偏都是 Harness 缺失组件的沉淀法则，以及端到端完整迁移单元与度量指标；文末附物理文献插链。
- **概念与实体图谱新建与联动**：
  - 新建 `[[concepts/概念_BPE_字节对编码]]`：大模型主流子词分词范式，建立算法流程、与 WordPiece/Unigram 选型对比及四大系统性代价分析；严格落实三分层命名与 aliases 矩阵。
  - 新建 `[[concepts/概念_Brownfield_Agentic_Engineering_棕地智能体工程]]`：确立在老旧遗留代码库中运行 AI 编码智能体的工程规范，涵盖三色分区铁律、特征化测试作者隔离、持久化调研备忘录与 Harness 约束沉淀。
  - 增补 `[[concepts/概念_Harness_Engineering_宿主编排工程]]`：Frontmatter sources 追加 Brownfield 来源，正文补充棕地系统中的纠偏沉淀法则（Harness as Accumulated Defenses）；文末追加来源双链。
- **总索引挂载与确定性自检**：
  - 在 `wiki/index.md` 顶端全量注册 2 篇新 Source 摘要及 2 个新 Concept 页面。

## [2026-10-06] ingest | Batch 1: Meta 复盘 Muse (Personal Agent) & 100% 本地复现 Jev (+ 实体_Muse, 实体_Meta, 概念_Personal_Agent_个人智能体)
- **文章入库与物理归档**：
  - 将 `Clippings/Meta 复盘 Muse：Agent 怎么才能像「一个人」长期存在？.md` 物理移动至 `raw/articles/` 归档。
  - 将 `Clippings/emails/dailydoseofds/2026-09-22_Build-your-own-Jev-(100%-local)_1a0ca86e233289fe.md` 物理移动至 `raw/articles/` 归档。
  - 执行 `uv run scripts/mail_pipeline.py reconcile`，完成邮件订阅状态自动对账（`ingested` 计数自增至 89，`manifest.json` 与 `SYNC_STATUS.md` 同步回写）。
- **构建 Source 摘要页**：
  - 创建 `[[sources/Meta复盘Muse_Agent怎么才能像一个人长期存在]]`：系统提炼 Meta 个人智能体（Personal Agent）Muse 产品复盘与扎克伯格专访精要，剖析单会长对话、侧边隔离、富交互 Artifacts（开支仪表盘/行程单）超越 Chat 范式，解构专属云端电脑双安全域强隔离架构（运行单元 Harness 预设受攻击无 Root/凭证 vs 宿主哨兵 Sentinel 唯一出站审批）、结构化审批卡片防横幅盲视、致命三要素纵深防御（OTP/重置链接确定性清洗、一次性虚拟卡号），以及夜里学习（Nightly Learning）记忆工程与分寸感（Discretion）训练；文末附物理文献插链。
  - 创建 `[[sources/2026-09-22_Build-your-own-Jev-(100%-local)_1a0ca86e233289fe]]`：系统解构 100% 本地复现 Jev 确定性决策推理路径，对比常规自回归生成、结构化输出（JSON Schema 底层仍逐 Token 解码）与固定候选项打分（Fixed-Answer Scoring）三种计算范式，详解单 Token 标签对齐校验、首 Token 向量 Logits 提取与受限 Softmax（Restricted Softmax）归一化、非穷尽逃逸通道（OTHER/ESCALATE）及基于 SGLang `/v1/score` 端点的极简落地与连续批处理并发评测；文末附物理文献插链。
- **概念与实体图谱新建与联动**：
  - 新建 `[[entities/实体_Muse]]`：Meta 个人智能体旗舰产品，系统记录产品定位、单会长对话与 Artifacts 交互设计、双安全域隔离架构、致命三要素防御及夜里学习机制。
  - 新建 `[[entities/实体_Meta]]`：全球科技巨头与 AI 创新机构，汇总 LLaMA 系列、PyTorch、Faiss、SAM、REFRAG 等开源基建与 Muse 个人智能体/机密虚拟机战略；关联来源包含 REFRAG 与 Muse 复盘。
  - 新建 `[[concepts/概念_Personal_Agent_个人智能体]]`：确立面向个人生活场景、长程在线自主推进任务的智能体新范式，严格遵循三分层命名规范与 aliases 别名矩阵，梳理单会长对话、富交互产物、双安全域强隔离（Harness vs Sentinel）、致命三要素防御与夜里学习/分寸感体系。
  - 增补 `[[entities/实体_Jev]]`：Frontmatter sources 追加本地复现来源，updated 更新为 "2026-10-06"；正文增补 SGLang `/v1/score` 本地打分机制、受限 Softmax、单 Token 校验、逃逸通道及连续批处理并发调度；更新关联与来源引用。
  - 增补 `[[concepts/概念_Decision_Model_专用判断模型]]`：Frontmatter sources 追加本篇，aliases 扩充 Fixed-Answer Scoring / 固定候选项打分矩阵，updated 更新为 "2026-10-06"；正文增补计算层解耦对比（自回归生成 vs 结构化输出 vs 固定候选项打分）及 SGLang `/v1/score` 落地管道；文末追加来源双链。
  - 增补 `[[concepts/概念_Agent三层记忆体系]]`：Frontmatter sources 追加 Muse 来源，tags 补齐 memory，updated 更新为 "2026-10-06"；正文增补 Meta Muse 个人智能体方案（夜里学习、用户可编辑透明记忆文件、受训分寸感）；文末追加来源双链。
  - 增补 `[[sources/2026-03-24_RAG-vs-MetaAI's-REFRAG_19d21b]]`：在关联实体中打通 `[[entities/实体_Meta]]` 双链。
- **总索引挂载与确定性自检**：
  - 在 `wiki/index.md` 顶端全量注册 2 篇新 Source 摘要、1 个新 Concept 页面及 2 个新 Entity 页面；
  - 确保 `tmp/sanitized/` 派生视图即用即清（彻底清空）；
  - 运行 `uv run scripts/vault_lint.py lint` 100% 绿灯通过（0 错误、0 警告死链、100% 挂载）。

## [2026-10-05] governance | 面经文章标签独占性治理规范落地与存量面经 Tag 修正
- **治理纪律入宪（`AGENTS.md`）**：
  - 在 `AGENTS.md` §5 追加铁律 3：明确区分「面经文章」与「技术概念/面试题解文」的标签边界。
  - **面经文章（Interview Experience / Debrief）**：凡是特定公司/岗位面试实录复盘文章，其 `tags:` 必须且只能为 `["面试"]` 独占标签，严禁出现任何技术分支标签（如 `AI-Agent/*`、`RAG/*`、`LLM/*` 等），确保面经主观内容与技术知识库物理隔离。
  - **技术概念/题解文章（Technical Concepts & Q&A）**：标题与内容为技术概念体系化推导或成体系题解的文章（如《RAG夺命10连问》、《Normalization方法总结》等），允许保留 `面试` 标签的同时使用对应技术分支标签。
  - 在 `AGENTS.md` §2.2 来源约束处补充交叉索引。
- **全库面经文章 Tag 修正**：
  - `raw/articles/`：纠正 `DeepSeek AI Infra 一面，面爽了！！！.md` 与 `美团AI全栈Agent一面，笑着聊完挂了！！！.md`，移除 `clippings` 保留唯一 `面试` 标签。全库 8 篇物理面经原文 100% 保持唯一 `面试` 标签。
  - `wiki/sources/`：全面修正 8 篇面经 Source 摘要页（淘天一面、快手一面、月之暗面一面、美团AICoding、美团全栈Agent、高德地图一面、DeepSeek Infra一面、DeepSeek Agent三面），移除混杂的技术分支标签，统一规范为 `tags: ["面试"]`。
  - `wiki/index.md`：同步更新 8 篇面经 Source 的标签标注为 `(面试)`。
- **确定性工程门禁固化**：
  - 在 `scripts/vault_lint.py` 中注入面经文章标签独占性自动化检查（AGENTS.md §5 铁律3），确保持续集成与未来 Ingest 自动拦截。
  - 运行 `vault_lint.py lint` 100% 绿灯通过，`pytest` 测试 100% 通过。

## [2026-10-05] ingest | Batch 2: 阿里巴巴淘天AI应用研发一面复盘 & HRD自我介绍加分指南
- **文章入库与物理归档**：
  - 将 `Clippings/阿里巴巴淘天AI应用研发一面，凉了！！！.md` 物理移动至 `raw/articles/` 归档。
  - 将 `Clippings/面试第一句 "请做个自我介绍"，别急着背简历！这样做才加分.md` 物理移动至 `raw/articles/` 归档。
- **构建 Source 摘要页**：
  - 创建 `[[sources/阿里巴巴淘天AI应用研发一面，凉了！！！]]`：系统提炼阿里淘天 AI 研发一面 28 道高频考题精要，涵盖算法手撕（最长有效括号/岛屿数量）、CR Agent 落地与增量提效、Workflow vs 自治 Agent 权衡选型、ReAct vs Plan-and-Execute 混合模式、Skill/MCP/Function Calling 关系与契约演化、海量工具两阶段渐进式加载与路由、Harness 宿主运行时架构（DeepSeek Harness vs Claude Code）、上下文工程解耦结构化摘要、工具调用三层重试与幂等防风暴、多 Agent 乐观锁写入一致性、长任务决策链路追踪与延迟排查、高并发令牌桶限流与熔断降级、RAG 排查诊断与 RRF 融合精排，以及线程池/ThreadLocal/深分页/Redis三大问题/Cache Aside 一致性等后端高并发基石；正文有机引用上下文工程、MCP协议、Harness Engineering、AI Native SDLC 及 Agent 系统自动优化闭环；文末附物理文献插链。
  - 创建 `[[sources/面试第一句 "请做个自我介绍"，别急着背简历！这样做才加分]]`：系统提炼资深 HRD 视角下的自我介绍方法论，强调“自我介绍是简历导读而非背诵”，详述“你是谁（岗位标签）/做成过什么（量化成果交付）/为什么来（针对性共鸣）”实战三段论，剖析抛出好奇钩子的开放式结尾以掌握面试节奏，并指明求职考核在于清晰认知解决具体业务痛点能力；文末附物理文献插链。
- **严格遵循面试来源纪律**：
  - 严格落实 AGENTS.md §2.2 纪律约束：带有「面试」tag 的文章严禁作为任何末端产物页面（`entities/`, `concepts/`, `comparisons/`, `overview/`）的来源支撑；
  - 严禁将两篇文章追加到既有概念或实体的 Frontmatter sources 中，严禁无源新建概念或实体（如“朱凤玲”等不达标实体坚决不创建）；仅在 Source 摘要页内通过正文双链融入图谱网络。
- **总索引挂载与健康验收**：
  - 在 `wiki/index.md` 的 `## Sources` 顶端登记两篇新 Source 摘要；
  - 运行 `vault_lint.py lint` 确保 100% 绿灯通过（0 语法错误、0 来源链违规、0 死链、100% 索引挂载）。

## [2026-10-05] ingest | Batch 1: Context Engineering 完整指南 & Linux 安全清空日志 (+ 概念_上下文工程, 概念_Context_Rot_上下文衰退)
- **文章入库与物理归档**：
  - 将 `Clippings/Context Engineering 完整指南：为什么管理上下文比堆大窗口更重要.md` 物理移动至 `raw/articles/` 归档。
  - 将 `Clippings/别再 rm 日志了：Linux 下安全清空日志文件的正确姿势.md` 物理移动至 `raw/articles/` 归档。
- **构建 Source 摘要页**：
  - 创建 `[[sources/Context Engineering 完整指南：为什么管理上下文比堆大窗口更重要]]`：系统梳理管理上下文优于盲目扩展窗口的底层逻辑，厘清 Context 与 Session/Scratchpad/Memory/Context Window 五大术语边界，剖析 Context Rot 与 Lost in the Middle 两大失效机理，归纳 Write/Select/Compress/Isolate 四大核心操作及四种上下文失效模式；文末附物理文献插链。
  - 创建 `[[sources/别再 rm 日志了：Linux 下安全清空日志文件的正确姿势]]`：深度解析常驻后台进程持有的 inode 与文件描述符 FD 关系，剖析 rm+touch 导致磁盘空间锁死与新日志丢失的错位根因，详解 `true > 1.log` 触发 open(O_TRUNC) 原地截断单文件与 `truncate -s 0 *.log` 批量清空机理；遵循单一实操技巧不新建孤立概念门槛；文末附物理文献插链。
- **概念图谱联动与知识增补**：
  - `[[concepts/概念_上下文工程]]`：Frontmatter sources 追加本篇，updated 更新为 "2026-10-05"；正文增补 Context 与 Session/Scratchpad/Memory/Context Window 核心术语边界表格、动态系统四操作（Write/Select/Compress/Isolate）及四大上下文失效模式（Poisoning, Distraction, Confusion, Clash）；文末追加来源双链。
  - `[[concepts/概念_Context_Rot_上下文衰退]]`：Frontmatter sources 追加本篇，updated 更新为 "2026-10-05"；正文增补 Chroma 实证研究关于上下文收益递减曲线与膨胀导致的推理能力退化机理；文末追加来源双链。
- **总索引挂载与健康验收**：
  - 在 `wiki/index.md` 的 `## Sources` 顶端挂载两篇新 Source 摘要；
  - 运行 `vault_lint.py lint` 确保 100% 通过（0 错误、0 死链、100% 挂载）。

## [2026-10-05] refactor/governance | 周度图谱治理 (阶段2)：低频概念清零、知识树结构吸收合并与Scaling Law基石自愈激活
- **基石概念双链激活与自愈**：
  - `[[concepts/概念_Scaling_Law三大规律]]`：在 3 篇核心页面（`实体_DeepSeek-R1`、`GPT5通用验证器与RL探索`、`MiniMax_vs_Kimi_注意力路线之争`）中补齐推理阶段 Scaling Law 与预训练计算扩展出链，完善 Frontmatter sources 与 aliases 别名矩阵，**入度自愈提升为 4**，彻底退出低频候选名单。
- **成熟概念深度合并与清理**：
  - `概念_知识树结构` -> 深度并入 `[[concepts/概念_Graph_RAG_知识图谱增强检索]]`（增补优图知识树四级知识粒度架构：属性、三元组、关键词、社区及自适应 Schema 构图机制），全库引用重定向至上位概念，物理删除原文件并从 `wiki/index.md` 剔除。
- **全库低频概念清零达成**：
  - 运行 `vault_lint.py prune-low-freq-concepts --threshold 1` 结果为 0 篇候选，全库低频孤立概念彻底清零！
- **确定性门禁验收**：
  - 运行 `vault_lint.py lint` 100% 绿灯通过（0 错误、0 死链、100% 索引挂载）。

## [2026-10-05] refactor/governance | 周度图谱治理：4组低频概念深度合并与大模型生成基石概念双链激活
- **双链激活与自愈**：
  - `[[concepts/概念_LLM文本生成解码策略]]`：在 3 篇上游文献（`4-LLM-text-generation-strategies`、`7-LLM-generation-parameters`、`大模型幻觉陷阱`）中补齐双链出链，激活为核心概念，入度自愈为 3；同步修复 `wiki/index.md` 管道符损坏双链。
- **成熟概念深度合并与清理 (4 组)**：
  1. `概念_GEPA提示词进化算法` -> 深度并入 `[[concepts/概念_Agent系统自动优化闭环]]`（增补标量压缩瓶颈、混合反馈函数、6步进化主循环、Pareto 采样与黄金样本律），全库引用安全重定向并清理原文件与索引。
  2. `概念_S2Dual社区检测` -> 深度并入 `[[concepts/概念_Graph_RAG_知识图谱增强检索]]`（增补 Leiden 缺陷、结构+语义双重感知机制与提升近 100% 效率数据），更新 `概念_知识树结构` 引用并清理原文件与索引。
  3. `概念_On_Policy_与_Off_Policy_策略数据` -> 深度并入 `[[concepts/概念_灾难性遗忘]]`（增补大模型后训练遗忘机理、陈丹琦团队 off-policy 数据分布错位实验发现及 Iterative-SFT 实践），全库引用重定向并清理原文件与索引。
  4. `概念_Python描述符` -> 深度并入 `[[concepts/概念_Python进阶特性]]`（增补描述符底层协议生命周期、对比 @property、正数校验完整代码及 20 种常用对象协议与魔术方法全景），全库引用重定向并清理原文件与索引。
- **基石概念确认保留**：
  - 确认保留 `[[concepts/概念_Scaling_Law三大规律]]` 作为大模型技术扩展律唯一基石理论概念。
- **确定性验收**：
  - 运行 `vault_lint.py lint` 100% 绿灯通过（0 错误、0 死链、100% 索引挂载）。

## [2026-09-25] ingest | raw/articles/Agent时代，RAG怎么选？这份指南一次讲清！.md -> wiki/sources/Agent时代，RAG怎么选？这份指南一次讲清！.md (+ 概念_Modular_RAG_模块化检索增强生成, 概念_RAG基础流程, 概念_RAGAS_RAG评估框架, 概念_Agentic_RAG_智能体检索增强生成, 概念_文本切分五层级, 实体_RAGAS)
- **深度阅读与要点提炼**：深度阅读剪藏文章《Agent时代，RAG怎么选？这份指南一次讲清！》，系统梳理 Agent 语境下 RAG 核心定位从单纯检索向上下文构建系统的范式演进，提炼五大场景技术选型、解耦评估闭环及五大非 RAG 适用边界。
- **构建 Source 摘要页**：创建 `[[sources/Agent时代，RAG怎么选？这份指南一次讲清！]]`，全面收拢 Naive/Advanced/Modular 演进、GraphRAG vs LightRAG、Agentic RAG 检索记忆与引用校验、LLM Wiki 预编译、上下文硬/软压缩及 RAGAS 评估指标，文末完整附带物理文献插链。
- **概念沉淀与联动**：
  - 新建概念 `[[concepts/概念_Modular_RAG_模块化检索增强生成]]`：系统化沉淀十大核心独立模块（Loader/Splitter/Embedder/Retriever/Reranker/Query Rewriter/Fusion/Compressor/Generator/Evaluator）、条件分支/动态路由/循环编排机制及 AutoRAG/QuIM-RAG/OpenViking 等工程实践。
  - 联动既有概念与实体：
    - `[[concepts/概念_RAG基础流程]]`：增补上下文构建系统本质跃迁、三代演进主线与五大非 RAG 适用边界；
    - `[[concepts/概念_RAGAS_RAG评估框架]]`：增补系统抗噪能力指标 Noise Sensitivity、指标异常定向工程调优映射表与测试集四象限构建法则；
    - `[[concepts/概念_Agentic_RAG_智能体检索增强生成]]`：增补上下文充分性判别（Sufficient Context Agent）、Session 级 `consumed_ids` 过滤与 VimRAG 记忆 DAG、Citation Resolver 三层引用校验及全局量词验证边界；
    - `[[concepts/概念_文本切分五层级]]`：增补 Late Chunking、Small-to-Big 与意图驱动切分三大进阶切分范式；
    - `[[entities/实体_RAGAS]]`：更新指标体系与来源引用。
- **归档移动与全量索引**：将原始剪藏文件从 `Clippings/` 安全移动至 `raw/articles/` 归档；同步在 `wiki/index.md` 挂载对应 Source 与新建 Concept。

## [2026-09-21] ingest | raw/articles/更好的替代品早已存在，Jev 留给研究的只剩时机.md -> wiki/sources/更好的替代品早已存在，Jev 留给研究的只剩时机.md (+ 实体_Jev, 概念_Decision_Model_专用判断模型, 实体_鸭哥, 概念_分类模型校准, 概念_WebMCP_浏览器原生工具协议, 概念_LLM模型路由)
- **深度阅读与语法净化**：深度阅读剪藏文章《更好的替代品早已存在，Jev 留给研究的只剩时机》，派生并审计临时只读净化视图，提炼 5 项结构化核心要点。
- **构建 Source 摘要页**：创建 `[[sources/更好的替代品早已存在，Jev 留给研究的只剩时机]]`，系统梳理 Jev 概率接口本质、本地读 Logits 与云端四个工程指标对照、五轮判断 API 演进史与智能体高频状态机解耦动因，文末完整附带物理文献插链。
- **实体与概念沉淀**：
  - 新建实体 `[[entities/实体_Jev]]`：记录 TypeSafe Jev 概率决策模型定位、接口形态与开源基准对比。
  - 新建概念 `[[concepts/概念_Decision_Model_专用判断模型]]`：系统化沉淀无自回归生成的 Logits 概率提取、Margin 置信度分析、五代演进史及智能体感知/判断/执行三解耦选型原则。
  - 联动既有页面：更新 `[[entities/实体_鸭哥]]`（追加来源与代表成果）、`[[concepts/概念_分类模型校准]]`（增补轻量判断模型 Logits 校准实践）、`[[concepts/概念_WebMCP_浏览器原生工具协议]]`（增补 WindTunnel 表征改造性能跃升实测数据）与 `[[concepts/概念_LLM模型路由]]`（增补判断模型前置拦截与分流）。
- **归档移动与全量索引**：将原始剪藏文件安全移动至 `raw/articles/` 归档；同步在 `wiki/index.md` 挂载对应 Source、Entity 与 Concept。

## [2026-09-21] refactor/concepts | 概念命名标准化迁移 (Phase 3: 20 篇标点与分界符统一标准化) (+ index & backlinks)
- **命名标准化与分界符规范化 (20 篇)**：
  - 全量清理连字符 - 与中英无缝紧贴命名，统一采用标准下划线 _ 分界符规范化。
  - 自动向目标概念页 YAML Frontmatter 注入标准 aliases 别名矩阵（覆盖英文缩写、英文全称、核心中文名与旧文件名），激活未链接提及。
- **全库双链与总索引原子更新**：
  - 遍历全库 Markdown 文档，完成对应双链引用的精准正则原子替换，确保 0 死链。
  - 同步更新 `wiki/index.md`，对齐最新规范概念名称与去重。

## [2026-09-21] refactor/concepts | 概念命名标准化迁移 (Phase 2: 69 篇纯英文概念补全核心中文名规范化) (+ index & backlinks)
- **命名标准化补齐与重命名 (69 篇)**：
  - 全量补全存量纯英文概念的核心中文释义，统一迁移为「英文缩写/专名 + 中文核心名」规范格式。
  - 自动向目标概念页 YAML Frontmatter 注入标准 aliases 别名矩阵（覆盖英文缩写、英文全称、核心中文名与旧文件名），激活未链接提及。
  - 深度合并冗余概念：`概念_GraphRAG` 整合并入已有的 `[[concepts/概念_Graph_RAG_知识图谱增强检索]]`。
- **全库双链与总索引原子更新**：
  - 遍历全库 Markdown 文档，完成对应双链引用的精准正则原子替换，确保 0 死链。
  - 同步更新 `wiki/index.md`，对齐最新规范概念名称与去重。

## [2026-09-21] refactor/concepts | 概念命名标准化迁移 (Phase 1): 26 篇中英倒置概念重命名规范化 (+ index & backlinks)
- **命名标准化纠偏与重命名 (26 篇)**：
  - 全量纠正存量概念中英倒置命名问题，统一迁移为「英文缩写/专名 + 中文核心名」规范格式。
  - 自动向目标概念页 YAML Frontmatter 注入标准 aliases 别名矩阵（覆盖英文缩写、英文全称、核心中文名与旧文件名），激活未链接提及。
  - 深度合并冗余概念对：`概念_倒排文件索引_IVF` 与 `概念_IVF倒排索引` 整合为 `[[concepts/概念_IVF_倒排索引]]`。
- **全库双链与总索引原子更新**：
  - 遍历全库 Markdown 文档，完成 103 个文件内对应双链引用的精准正则原子替换，确保 0 死链。
  - 同步更新 `wiki/index.md`，对齐最新规范概念名称与去重。

## [2026-09-21] refactor/governance | 周度图谱治理：孤立实体降级、低频概念清理、7组概念深度合并与「Agent系统自动优化闭环」架构重构
- **实体精简与降级 (4 篇)**：
  - 移除孤立实体 `实体_Sebastian_Raschka.md`；将 `实体_TypeSafe_AI.md`、`实体_Agent_TARS.md`、`实体_CherryStudio.md` 安全降级为引用页纯文本并剔除物理文件与总索引；保留 `DeepMind`、`LangSmith`、`Thinking_Machines_Lab`、`Unsloth` 四大核心基石实体。
- **低频与孤立概念批量降级清理 (44 篇)**：
  - 将全库 44 篇入度 <= 1 的经典机器学习单点技巧、工具命令及单篇特定提法概念在全库引用处安全替换为纯文本，清理概念文件并同步总索引。
- **现成成熟概念深度无损合并吸收 (7 组)**：
  1. `概念_Python魔术方法` -> 并入 `[[concepts/概念_Python描述符]]`（增补 20 种常用对象协议与 `__new__`/`__init__` 生命周期对比）。
  2. `概念_奖励函数与验证器` -> 并入 `[[concepts/概念_Verifiable_Reward_可验证奖励机制]]`（增补验证器布尔判断 vs 奖励函数数值评分架构解耦与 R1 规则验证实践）。
  3. `概念_LoRA与QLoRA微调` -> 并入 `[[concepts/概念_LoRA_低秩适应微调]]`（增补多租户单底座共享与 25MB Adapter 动态热插拔工程优势）。
  4. `概念_LLM量化技术与离群值处理` -> 并入 `[[concepts/概念_量化]]`（增补高维激活值离群点机制及 RTN/GPTQ/AWQ/LLM.int8()/QAT 五方案全景对比）。
  5. `概念_扩散大语言模型_dLLMs` -> 并入 `[[concepts/概念_扩散模型]]`（跨领域延伸至 NLP 文本全掩码并行去噪生成及算力受限优势）。
  6. `概念_Graph_Engineering图工程` -> 并入 `[[concepts/概念_Loop_Engineering循环工程]]`（增补多 Agent 自主循环拓扑编排、条件路由与状态共享）。
  7. `概念_温度参数与幻觉创造力权衡` -> 并入 `[[concepts/概念_LLM文本生成解码策略]]`（增补温度参数数学本质、高低温工程表现与推理模型发散约束）。
- **架构概念升维与重构**：
  - 将 `概念_提示词自动优化闭环` 正式升维重构为 `[[concepts/概念_Agent系统自动优化闭环]]`，全面收拢覆盖 OPRO、MIPROv2、TextGrad、GEPA、AlphaEvolve、AutoResearch 六大系统级自动调优技术；全库双链与总索引同步原子更新。
- **确定性门禁验收**：
  - 运行 `uv run scripts/vault_lint.py lint` 100% 绿灯通过（0 错误、0 死链、100% 索引挂载）。

## [2026-09-21] ingest | raw/articles/Everyone is building LLM routers, we deprecated ours.md -> wiki/sources/Everyone is building LLM routers, we deprecated ours.md (+ wiki/concepts/概念_LLM模型路由.md)
- **物理归档与摘要生成**：
  - 将 `Clippings/Everyone is building LLM routers, we deprecated ours.md` 归档至 `raw/articles/Everyone is building LLM routers, we deprecated ours.md`。
  - 创建摘要页 `wiki/sources/Everyone is building LLM routers, we deprecated ours.md`，提炼 Manifest 废弃模型路由器的工程反思：复杂度无法单凭 Prompt 静态评估、Prefix Cache 降本效应（75%-90%）远超路由分流、工程师工具掌握度下降以及 Agent 系统维护不确定性成本过高。
- **概念联动与新建**：
  - 新建 `wiki/concepts/概念_LLM模型路由.md`，梳理网关层模型路由机制与前缀缓存、稳定性之间的工程权衡。
  - 关联现有概念 `[[concepts/概念_KV_Cache_键值缓存]]`。
- **索引更新**：
  - `wiki/index.md` 挂载 Source 摘要与新建 Concept。

## [2026-09-20] chore/tags | 新增 RSI 独立顶层标签，将自我进化/改进体系全面归类至 RSI
- **背景与指令**：用户指示 RSI（递归自我改进）跨越权重微调、外壳工程、记忆与元科研等多个领域；在广义定界下，库内所有“自我进化/自我改进”相关文章与概念统一归类到 `RSI` 标签体系（包括 Lilian Weng 论文、Self-Harness、JitRL、系统自动优化等）。
- **白名单与代码更新**：
  - 调用 `tag_manager.py add RSI` 写入 `tags.json` 的 `top_level_tags`。
  - 同步更新 `scripts/vault_lint.py` 的 fallback 白名单配置。
- **全库图谱级联落盘**：
  - **概念页归类**：`概念_RSI递归自我改进.md`（`tags: [RSI]`）、`概念_Self-Harness.md`（补充 `RSI`）、`概念_Harness优化阶梯.md`（补充 `RSI`）、`概念_LLM系统自动优化方法论.md`（补充 `RSI`）。
  - **来源与博文页归类**：`这是一篇把RSI讲明白的科普级综述.md`（`tags: [RSI]`）、`OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重.md`（补充 `RSI`）、`深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md`（补充 `RSI`）、`2026-07-31_6-automatic-optimization-methods-for-LLM-systems_19fb9f.md`（补充 `RSI`）、`raw/out-blogs/读论文：JitRL.md`（补充 `tags: [RSI]`）。
  - **总索引更新**：同步更新 `wiki/index.md` 对应 6 处条目的标签括号标注。
- **确定性验收**：
  - `tag_manager.py scan` 796 篇文档 100% 合规（0 违规）。
  - `vault_lint.py lint` 全库健康扫描通过（0 errors, 0 broken links, 100% 索引挂载）。
  - 27 组单元测试全量通过。

## [2026-09-20] ingest | raw/articles/新模型Jev 爆红一周：不生成文字、只输出概率，却被玩出了花.md -> wiki/sources/新模型Jev_爆红一周_不生成文字只输出概率却被玩出了花.md (+ wiki/entities/实体_TypeSafe_AI.md, wiki/concepts/概念_RLCD校准决策强化学习.md)
## [2026-09-20] ingest | raw/articles/这是一篇把RSI讲明白的科普级综述！.md -> wiki/sources/这是一篇把RSI讲明白的科普级综述.md (+ wiki/concepts/概念_RSI递归自我改进.md)

# Wiki Log

## [2026-09-19] ingest | raw/articles/RAG夺命10连问，你能抗住第几问？.md -> wiki/sources/RAG夺命10连问，你能抗住第几问？.md
- **物理归档与摘要生成**：
  - 将 `Clippings/RAG夺命10连问，你能抗住第几问？.md` 归档至 `raw/articles/RAG夺命10连问，你能抗住第几问？.md`。
  - 创建摘要页 `wiki/sources/RAG夺命10连问，你能抗住第几问？.md`，提炼 RAG 核心痛点解决、与微调选型权衡、分块与混合检索优化、评估指标体系（RAG Triad）、高级自反思纠错机制（Self-RAG/CRAG/Graph RAG）及 Spring AI Alibaba 工程实践。
- **面试来源约束遵守**：
  - 本文带有 `面试` 标签，严格遵守 AGENTS.md §2.2 规范，仅作为 Source 摘要归档，严禁将面试题零散表述直接外推作为末端 Concept/Entity 页面的来源，本次无新建 Concept/Entity。
- **索引挂载**：在 `wiki/index.md` 挂载新 Source 条目。

## [2026-09-16] chore/tags | 新增 MachineLearning 独立顶层标签，治理 dailydoseofds 经典机器学习体系
- **决策与背景**：针对 `dailydoseofds` 来源的大量经典机器学习/统计学习文献（PCA、t-SNE、GBDT、聚类、特征编码、交叉验证、学习曲线等）因缺少专属标签而长期透支/污染 `Skill/data-analysis` 或被强行收编进 `DeepLearning` 的问题，经用户批准，正式在 `tags.json` 的 `top_level_tags` 中新增大驼峰全称独立标签 `MachineLearning`，与 `DeepLearning` 镜像对称并立。
- **消歧定界规范**：
  - `MachineLearning`：传统统计学习、监督学习（树模型/线性/非线性/SVM/kNN）、无监督学习（聚类算法、降维 PCA/t-SNE/SVD）、特征工程与模型验证论。
  - `DeepLearning`：可微神经网络微架构、激活函数、归一化（BN/LN）、优化器与梯度反向传播。
  - `Skill/data-analysis`：人类日常编码实操、数据清洗与可视化脚本（Pandas/Matplotlib/EDA 工具包）。
  - 双标协同：对于跨越统计学习与深度神经网络的泛化理论（如双下降现象、损失函数全景），支持同时打 `["MachineLearning", "DeepLearning"]`。
- **全库级联落盘**：
  - 更新权威白名单 [`tags.json`](file:///Users/ZHao/WorkSpace/knowledge-bank/tags.json) 及 [`scripts/vault_lint.py`](file:///Users/ZHao/WorkSpace/knowledge-bank/scripts/vault_lint.py) fallback 配置。
  - 完成全库 62 篇相关 Markdown 文档（24 篇 Sources、14 篇 Concepts、24 篇 Raw 文献）Frontmatter `tags:` 精准重排与落盘。
  - 同步更新 [`wiki/index.md`](file:///Users/ZHao/WorkSpace/knowledge-bank/wiki/index.md) 条目标签引用。
- **确定性验收**：
  - 运行 `uv run --with pyyaml python scripts/vault_lint.py lint` 100% 通过（0 errors、0 broken links、100% index registration）。
  - 运行 33 组单元测试全部通过。

## [2026-09-16] chore/tags | Infra 标签体系治理：下线低语义 Infra/AI，拆解重构为 5 个强语义二级标签
- **决策与背景**：针对 `Infra/AI` 语义过宽、同义反复（父级 Infra 自身已定义为 AI 基础设施）及违反“细分叶子优先、禁止顶层池化”纪律的问题，经用户确认批准，正式下线 `Infra/AI`，在 `tags.json` 中细化拆解为符合业界系统架构层级的 5 个专业二级标签：
  - `Infra/serving`：模型推理引擎、Serving 服务化、KV Cache 管理、连续批处理调度与多模型共享
  - `Infra/training`：分布式训练系统、并行计算（张量/流水线）、通信计算重叠、数据加载优化
  - `Infra/storage`：AI 专用存储、向量数据库（Milvus/Qdrant/Pinecone/Weaviate/Redis）、特征库与相似度检索
  - `Infra/rl`：强化学习训练基础设施、RLaaS、Agent 交互沙箱与训练环境
  - `Infra/platform`：AI-Native 架构、集群运维、L0-L5 能力成熟度、评估与生产测试（LLMOps）
  - 保留 `Infra/gpu`：专攻芯片硬件微架构、算力瓶颈与物理显存机制
- **全库级联迁移落盘**：
  - 更新权威白名单 [`tags.json`](file:///Users/ZHao/WorkSpace/knowledge-bank/tags.json) 与 [`scripts/vault_lint.py`](file:///Users/ZHao/WorkSpace/knowledge-bank/scripts/vault_lint.py) 的 fallback 配置。
  - 完成全库 84 篇相关 Markdown 文档（63 篇 Wiki 层与 21 篇 Raw 层）Frontmatter `tags:` 的精准语义重映射与原子落盘，全库 `Infra/AI` 脏标签清零。
  - 同步更新 [`wiki/index.md`](file:///Users/ZHao/WorkSpace/knowledge-bank/wiki/index.md) 中 25 处索引条目的标签引用。
- **确定性验收**：
  - 运行 `uv run --with pyyaml python scripts/vault_lint.py lint`，全库健康诊断 100% 通过（0 致命错误、0 死链、100% 索引挂载）。
  - 运行 33 组单元测试全部通过。

## [2026-09-15] ingest | raw/articles/Loop Engineering 详解：从管理执行到设计自收敛的循环.md & raw/articles/再见RAG！AI知识库还得是SAG，又快又准～.md -> wiki/sources/ (+ 概念_SAG)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/Loop Engineering 详解：从管理执行到设计自收敛的循环.md` -> `raw/articles/Loop Engineering 详解：从管理执行到设计自收敛的循环.md` -> `wiki/sources/Loop Engineering 详解：从管理执行到设计自收敛的循环.md`（增量更新已有概念 `[[wiki/concepts/概念_Loop_Engineering循环工程|概念_Loop_Engineering循环工程]]`，系统收录从一阶 AI Manager 到二阶 Senior Manager 的管理动作系统化演进、Skills/Verifier/Observability/Maker-Checker/Flywheel 五大系统组件映射，以及决定自收敛的两大硬杠杆：系统边界约束优于 TDD 路径约束、任务自动发现的发散性局限与人类核心防线）
  - `Clippings/再见RAG！AI知识库还得是SAG，又快又准～.md` -> `raw/articles/再见RAG！AI知识库还得是SAG，又快又准～.md` -> `wiki/sources/再见RAG！AI知识库还得是SAG，又快又准～.md`（新建概念 `[[wiki/concepts/概念_SAG_动态超边结构化检索增强生成|概念_SAG]]`，系统收录基于查询时动态超边的 SQL 检索增强生成架构、入库期事项化与实体结构化建模、查询时基于 SQL JOIN 动态激活动态超边突破多跳推理断链、MuSiQue 4跳基准 80.04% Recall@5 SOTA、对底层弱向量模型的极高鲁棒性与确定性日志排障体系；增量更新已有概念 `[[wiki/concepts/概念_Graph_RAG_知识图谱增强检索|概念_GraphRAG]]`，补充离线静态全局构图与查询时动态超边构图的成本与扩展性对比；增量更新已有概念 `[[wiki/concepts/概念_Graph_RAG_知识图谱增强检索|概念_知识图谱RAG]]`，补充关系型 SQL 数据库替代图数据库解决千倍构图成本瓶颈的范式）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 1 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，确保 0 errors、0 broken links、100% 索引挂载。

## [2026-09-15] ingest | raw/articles/How a GPU Actually Works.md & raw/articles/KV Cache Engineering for LLM Serving.md -> wiki/sources/ (+ 概念_Roofline模型与算力强度)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/How a GPU Actually Works.md` -> `raw/articles/How a GPU Actually Works.md` -> `wiki/sources/How_a_GPU_Actually_Works.md`（新建概念 `[[wiki/concepts/概念_Roofline模型与算力强度|概念_Roofline模型与算力强度]]`，系统收录算力强度公式、硬件平衡阈值拐点、算力天花板与带宽受限区划分及两阶段推理 Roofline 投影；增量更新已有概念 `[[wiki/concepts/概念_AI硬件加速芯片架构|概念_AI硬件加速芯片架构]]`，深度解构 GPU SIMT 架构、Warp 调度与分歧惩罚、零成本上下文切换掩盖访存延迟机制及四级存储阶梯；增量更新已有概念 `[[wiki/concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]`，量化分析 70B 模型自回归单 step 1 op/byte 极端带宽受限与 42ms 理论延迟下限，对比 Prefill 算力均摊饱和；增量更新已有概念 `[[wiki/concepts/概念_连续批处理|概念_连续批处理]]`，收录 Roofline 视角下并发批处理线性放大算力强度的系统机制；增量更新已有实体 `[[wiki/entities/实体_NVIDIA|实体_NVIDIA]]`，补充 H100 SXM5 与 H200 硬件平衡阈值演进数据）
  - `Clippings/KV Cache Engineering for LLM Serving.md` -> `raw/articles/KV Cache Engineering for LLM Serving.md` -> `wiki/sources/KV_Cache_Engineering_for_LLM_Serving.md`（增量更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]`，系统建立基于容量乘积公式的 12 项生产工程技术靶点映射表、正交乘法叠加效应与生产决策路径；增量更新已有实体 `[[wiki/entities/实体_vLLM|实体_vLLM]]`，补充其原生 FP8 KV 缓存与局部窗口跳过保护、自动前缀缓存 APC 块哈希链及 CPU 内存卸载 Host-Device 置换生产配置）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 1 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，确保 0 errors、0 broken links、100% 索引挂载。

## [2026-09-15] ingest | raw/articles/A guide to the anatomy of effective commerce agents.md & raw/articles/AI 原生思维——像训练大模型一样训练自己.md -> wiki/sources/ (+ 概念_Presentation_Tools, 概念_电商智能体架构, 概念_AI原生思维, 实体_宝玉)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/A guide to the anatomy of effective commerce agents.md` -> `raw/articles/A guide to the anatomy of effective commerce agents.md` -> `wiki/sources/A_guide_to_the_anatomy_of_effective_commerce_agents.md`（新建概念 `[[wiki/concepts/概念_Presentation_Tools_表现层工具化|概念_Presentation_Tools]]`，系统收录将 UI 交互组件建模为强类型工具调用、服务端校验与状态注入驱动客户端渲染、屏幕布局反向感知空间指代及 eager streaming 延迟权衡；新建概念 `[[wiki/concepts/概念_电商智能体架构|概念_电商智能体架构]]`，系统收录单模型结合 Skills 架构、现有系统轻量封装、端到端与感知延迟双前线工程、三段式 Prompt Caching、异步记忆与外围 Harness 硬件安全控制；增量更新已有实体 `[[wiki/entities/实体_Anthropic|实体_Anthropic]]`，补充其在电商智能体系统工程与表现层工具化方面的标准规范；增量更新已有概念 `[[wiki/concepts/概念_上下文工程|概念_上下文工程]]`，补充 Skills over Subagents 保持上下文完整性、工具结果即上下文与三段式缓存布局；增量更新已有概念 `[[wiki/concepts/概念_Agent三层记忆体系|概念_Agent三层记忆体系]]`，补充类型化数据库记录存储、独立后台进程异步抽取写入与三层按需读取范式）
  - `Clippings/AI 原生思维——像训练大模型一样训练自己.md` -> `raw/articles/AI 原生思维——像训练大模型一样训练自己.md` -> `wiki/sources/AI原生思维_像训练大模型一样训练自己.md`（新建概念 `[[wiki/concepts/概念_AI原生思维|概念_AI原生思维]]`，系统收录以模型能力边界找需求、能力/成本/价值三关过滤、高保真原型与非舒适区语言极速最小验证、围绕 Agent 重构设计三准则、代码两侧瓶颈论与个体自收敛反馈循环；新建实体 `[[wiki/entities/实体_宝玉|实体_宝玉]]`，收录其技术经历、Nano Banana 提示词、BaoCut 字幕工具研发历程、Claude Agent Skill 元工具架构深度解构及 AI 原生工程范式倡导；增量更新已有概念 `[[wiki/concepts/概念_AI_Native_SDLC_AI原生软件开发生命周期|概念_AI-Native_SDLC]]`，结合一线实战补充代码两侧瓶颈论、设计文档作为跨会话上下文接力棒及非舒适区选型破局思考）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要、3 篇新建 Concept 概念与 1 篇新建 Entity 实体。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，确保 0 errors、0 broken links、100% 索引挂载。

## [2026-09-15] ingest | raw/articles/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md -> wiki/sources/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md (+ 实体_EAGLE)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/emails/dailydoseofds/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md` -> `raw/articles/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md` -> `wiki/sources/2026-09-12_4-speculative-decoding-variants_1a09737e364224e2.md`（新建实体 `[[wiki/entities/实体_EAGLE|实体_EAGLE]]`，收录倒数第二层特征隐状态外推预测、输入前移去歧义与 LLaMA2-70B 上 2.7x-3.5x 加速比；增量更新已有概念 `[[wiki/concepts/概念_推测解码|概念_推测解码]]`，全面梳理双模型独立推测、EAGLE隐层特征预测、Medusa多头树状解码、LayerSkip浅层早退四大变体机制与工程权衡；增量更新已有实体 `[[wiki/entities/实体_Medusa|实体_Medusa]]`，补充 Medusa-1 与 Medusa-2 训练范式对比、树状注意力 Tree Attention 一次验证多分支与树宽调控工程权衡）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 1 篇新建 Source 摘要与 1 篇新建 Entity 实体。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-15] ingest | raw/articles/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md & 2026-09-04_5-embedding-compression-techniques_1a06e32ac6088201.md -> wiki/sources/ (+ 概念_GQA分组查询注意力, 概念_MRL套娃表示学习)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/emails/dailydoseofds/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md` -> `raw/articles/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md` -> `wiki/sources/2026-09-03_Attention-Mechanisms-in-LLMs,-clearly-explained_1a068e0f112668fe.md`（新建概念 `[[wiki/concepts/概念_GQA_分组查询注意力|概念_GQA分组查询注意力]]`，收录分组共享 KV 头平衡 MHA 精度与 MQA 显存、主流开源大模型采用现状；增量更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]`，补充 70B 模型 128k 上下文在 BF16 下 40GB 显存开销及解码阶段内存带宽瓶颈；增量更新已有概念 `[[wiki/concepts/概念_MLA_多头潜在注意力|概念_MLA多头潜在注意力]]`，补充低秩潜向量压缩降至 MHA 5%-13% 显存；增量更新已有概念 `[[wiki/concepts/概念_FlashAttention_快速注意力|概念_FlashAttention]]`，明确其作为底层标准执行内核而非注意力类型的定位；增量更新已有实体 `[[wiki/entities/实体_vLLM|实体_vLLM]]`，详细记录 PagedAttention 虚拟内存分页映射消除 60%-80% 显存碎片机制）
  - `Clippings/emails/dailydoseofds/2026-09-04_5-embedding-compression-techniques_1a06e32ac6088201.md` -> `raw/articles/2026-09-04_5-embedding-compression-techniques_1a06e32ac6088201.md` -> `wiki/sources/2026-09-04_5-embedding-compression-techniques_1a06e32ac6088201.md`（新建概念 `[[wiki/concepts/概念_MRL套娃表示学习|概念_MRL套娃表示学习]]`，收录多粒度嵌套损失训练、推理期免微调弹性截断与 OpenAI text-embedding-3 实践；增量更新已有概念 `[[wiki/concepts/概念_PCA_主成分分析|概念_主成分分析_PCA]]`，补充训练后降维投影机制及对索引与查询同步投影的强一致性要求；增量更新已有概念 `[[wiki/concepts/概念_Binary_Embedding_二进制向量嵌入|概念_Binary_Embedding]]`，补充 10M 向量 62GB 降至 2GB 的 32x 压缩比与 Over-fetch + Rescoring 两阶段检索范式；增量更新已有概念 `[[wiki/concepts/概念_Quantized_Embedding_量化向量嵌入|概念_Quantized_Embedding]]`，补充 SQ 标量量化 4x 缩减及与 MRL 串联组合范式；增量更新已有概念 `[[wiki/concepts/概念_向量量化|概念_向量量化]]`，补充乘积量化 PQ 子向量切分与聚类 ID 编码查表近似机制）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 2 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-15] upgrade | 存量邮件文献官网长文无损升级 (dailydoseofds 6篇重点文章)
- **官网全量版本覆盖升级 (`raw/articles/`)**：
  - 执行 `uv run scripts/mail_pipeline.py upgrade-article` 覆盖升级 6 篇存量邮件文章，将 `content_tier` 从 `email_fallback` 升级为 `web_canonical`，并注入官方 `canonical_url`：
    1. `raw/articles/2026-08-31_Sparse-random-projections_1a0580f9aa7f67f1.md`（新增保距投影完整实现代码块，篇幅从 6.6k 扩充至 9.6k）
    2. `raw/articles/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md`（新增 Tool Call 循环与状态机代码块 2 个）
    3. `raw/articles/2026-06-01_Categorization-of-clustering-algorithms_19e84f.md`（篇幅翻倍扩充 +83%，补齐 6 类聚类算法边界对比）
    4. `raw/articles/2026-05-01_How-to-beat-GRPO-without-touching-model-weights_19de58.md`（新增 GEPA 算法 Python 代码块 2 个）
    5. `raw/articles/2025-10-18_Avoid-Using-PCA-for-Visualization-Unless..._199f91.md`（篇幅扩充 +116%，补充 CEV 累计解释方差与高维可视化案例）
    6. `raw/articles/2025-04-23_11-Types-of-Variables-in-a-Dataset_196640.md`（篇幅扩充 +58%，补充 11 类变量工程实例）
- **管线账本与状态同步**：同步更新 `Clippings/emails/.pipeline/manifest.json` 与 `SYNC_STATUS.md`。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py` 验证通过，全库无断链与损坏。

## [2026-09-15] ingest | 升级替换 raw 邮件原文为 Clippings 全量网页长文 (Rethinking KV Caching & KV vs Prefix vs Prompt vs Semantic Caching)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/Rethinking KV Caching For Production Inference.md` -> `raw/articles/Rethinking KV Caching For Production Inference.md`：移除原邮件文件 `raw/articles/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md`，替换为含原生直接外链的排版长文；同步更新 `wiki/sources/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md` 的唯一上游 `sources:` 字段及文末物理文献插链。
  - `Clippings/KV vs Prefix vs Prompt vs Semantic Caching.md` -> `raw/articles/KV vs Prefix vs Prompt vs Semantic Caching.md`：移除原精简导读版邮件文件 `raw/articles/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md`，升级为 36KB 全量实战长文；深度更新 `wiki/sources/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md` 核心要点，系统收录 `DynamicCache` 内存监控与多轮会话保持、vLLM 16-token 链式哈希算法与多租户 `salt` 隔离、`optimum-quanto` 4-bit 量化、Semantic Cache 余弦相似度对抗边界及 Anthropic `ephemeral` 断点机制。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，确保全库唯一上游溯源链、双链与 Frontmatter 规则完全合规。

## [2026-09-09] ingest | raw/articles/2026-08-31_Sparse-random-projections_1a0580f9aa7f67f1.md -> wiki/sources/ (+ 概念_稀疏随机投影)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/emails/dailydoseofds/2026-08-31_Sparse-random-projections_1a0580f9aa7f67f1.md` -> `raw/articles/2026-08-31_Sparse-random-projections_1a0580f9aa7f67f1.md` -> `wiki/sources/2026-08-31_Sparse-random-projections_1a0580f9aa7f67f1.md`（新建概念 `[[wiki/concepts/概念_稀疏随机投影|概念_稀疏随机投影]]`，收录基于 Johnson-Lindenstrauss 引理的高维保距投影、轮廓系数实测衰减阶梯、sklearn 工程实现与 VeRA 冻结随机矩阵大模型微调架构；增量更新已有概念 `[[wiki/concepts/概念_PCA_主成分分析|概念_主成分分析_PCA]]`，补充超高维空间三次复杂度算力瓶颈与稀疏投影选型对比）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 1 篇新建 Source 摘要与 1 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-09] ingest | raw/articles/2026-08-31_Researchers-built-a-new-AI-inference-engine_1a0580f9aa7f67f1.md & 2026-08-31_WebMCP-by-Google,-clearly-explained!_1a0580f9aa7f67f1.md -> wiki/sources/ (+ 概念_WebMCP)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/emails/dailydoseofds/2026-08-31_Researchers-built-a-new-AI-inference-engine_1a0580f9aa7f67f1.md` -> `raw/articles/2026-08-31_Researchers-built-a-new-AI-inference-engine_1a0580f9aa7f67f1.md` -> `wiki/sources/2026-08-31_Researchers-built-a-new-AI-inference-engine_1a0580f9aa7f67f1.md`（增量更新已有实体 `[[wiki/entities/实体_Superlinked_Inference_Engine|实体_Superlinked_Inference_Engine]]`，补充 Apache 2.0 开源发布、单进程显存时分复用与 LRU 置换机制、四大统一调用原语 encode/score/extract/generate 与自托管推理成本降低 4x 数据）
  - `Clippings/emails/dailydoseofds/2026-08-31_WebMCP-by-Google,-clearly-explained!_1a0580f9aa7f67f1.md` -> `raw/articles/2026-08-31_WebMCP-by-Google,-clearly-explained!_1a0580f9aa7f67f1.md` -> `wiki/sources/2026-08-31_WebMCP-by-Google,-clearly-explained!_1a0580f9aa7f67f1.md`（新建概念 `[[wiki/concepts/概念_WebMCP_浏览器原生工具协议|概念_WebMCP]]`，系统收录 Chrome/Edge 团队提出的浏览器端原生 Agent 工具声明规范、Agent 触达应用的六种方式全景对比、零配置/天然会话绑定/动态能力下发优势及 JS/HTML 声明接入范式；增量更新已有概念 `[[wiki/concepts/概念_MCP协议|概念_MCP协议]]`，扩展 WebMCP 浏览器客户端原生传输与交互范式）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 1 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-09] ingest | raw/articles/2026-08-13_Continuous-batching-in-LLMs_19ffcb7da4673b07.md & 2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md -> wiki/sources/
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/emails/dailydoseofds/2026-08-13_Continuous-batching-in-LLMs_19ffcb7da4673b07.md` -> `raw/articles/2026-08-13_Continuous-batching-in-LLMs_19ffcb7da4673b07.md` -> `wiki/sources/2026-08-13_Continuous-batching-in-LLMs_19ffcb7da4673b07.md`（增量更新已有概念 `[[wiki/concepts/概念_连续批处理|概念_连续批处理]]`，系统解构选择性批处理、vLLM V1 调度器四步算法与抢占重算机制）
  - `Clippings/emails/dailydoseofds/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md` -> `raw/articles/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md` -> `wiki/sources/2026-08-27_KV-vs-Prefix-vs-Prompt-vs-Semantic-Caching_1a044d0b132124de.md`（增量更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]`，系统解构四种缓存层次、Prefix Caching 块哈希链机制与五大静默失效陷阱）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-09] ingest | raw/articles/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md & 2026-08-25_5-context-compaction-strategies-for-LLM-agents_1a03a9b5c46e28a5.md -> wiki/sources/ (+ 实体_LongHorizon-Harness)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md` -> `raw/articles/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md` -> `wiki/sources/阿里高德 LongHorizon-Harness 框架：使用审计状态机重构Agent执行流程.md`（新建实体 `[[wiki/entities/实体_LongHorizon-Harness|实体_LongHorizon-Harness]]`，系统收录阿里高德开源的 MEA 审计状态机长时 Agent 编排框架；增量更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]` 与 `[[wiki/concepts/概念_Agent内存与状态管理|概念_Agent内存与状态管理]]`，详述三角色解耦、任务账本三元组与外层事务协调定位）
  - `Clippings/emails/dailydoseofds/2026-08-25_5-context-compaction-strategies-for-LLM-agents_1a03a9b5c46e28a5.md` -> `raw/articles/2026-08-25_5-context-compaction-strategies-for-LLM-agents_1a03a9b5c46e28a5.md` -> `wiki/sources/2026-08-25_5-context-compaction-strategies-for-LLM-agents_1a03a9b5c46e28a5.md`（增量更新已有概念 `[[wiki/concepts/概念_上下文工程|概念_上下文工程]]`，补充五种上下文压缩策略全景对比及前缀编辑破坏 Prefix Caching 导致成本倒挂的反直觉物理机制，结合 LMCache CacheBlend 任意位置缓存复用技术）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 1 篇新建 Entity 实体。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-07] refactor/governance | 面试 tag 文章实体来源排他性治理与门禁加固（清洗 11 篇实体中的面试来源）
- **核心治理纪律确立**：遵循用户指示，确立“带有 `面试` tag 的文章不得作为实体（`wiki/entities/`）的信息来源，面经文章只用于生成专题面经总结文档”规则；同步更新 `AGENTS.md` §2.2 并将“面经文章汇总专题”挂载至 `TODO.md` 待办清单。
- **全库实体来源与正文清洗（11 篇实体）**：
  - 彻底剥离全库 11 篇实体页面中的面试文章来源：`[[wiki/entities/实体_CLIP|实体_CLIP]]`、`[[wiki/entities/实体_DeepSeek-R1|实体_DeepSeek-R1]]`、`[[wiki/entities/实体_DeepSeek|实体_DeepSeek]]`、`[[wiki/entities/实体_DeepSeek_Harness|实体_DeepSeek_Harness]]`、`[[wiki/entities/实体_HNSW|实体_HNSW]]`、`[[wiki/entities/实体_Pandas|实体_Pandas]]`、`[[wiki/entities/实体_Qwen3|实体_Qwen3]]`、`[[wiki/entities/实体_Qwen3_Embedding|实体_Qwen3_Embedding]]`、`[[wiki/entities/实体_ResNet|实体_ResNet]]`、`[[wiki/entities/实体_vLLM|实体_vLLM]]`、`[[wiki/entities/实体_美团|实体_美团]]`。
  - 同步重构 `实体_DeepSeek` 与 `实体_美团` 正文，剔除面经具体问答内容，仅保留开源模型架构与官方搜索工程实践。
- **门禁防线程序化升级**：升级 `scripts/vault_lint.py` Check 0，在来源链校验中增加硬性阻断规则：当 `ptype == 'entity'` 时，引用的 Source 若具有 `面试` tag 则直接报致命错误。
- **全库健康门禁验证**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint`，全库 0 errors，所有检查 100% 绿灯通过。

## [2026-09-07] ingest | raw/articles/Manus团队测模型一点微小的经验.md & 模型答错事实题，先分清是没存进去，还是这次没取出来.md -> wiki/sources/ (+ 概念_事实性存储与提取分离诊断范式)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/Manus团队测模型一点微小的经验.md` -> `raw/articles/Manus团队测模型一点微小的经验.md` -> `wiki/sources/Manus团队测模型一点微小的经验.md`（增量更新已有实体 `[[wiki/entities/实体_Manus|实体_Manus]]`，系统收录 Research Bench 深度研究评估实践与过程笔记驱动 Harness 调优；增量更新已有概念 `[[wiki/concepts/概念_LLM应用评估体系|概念_LLM应用评估体系]]`，补充信息量与隐喻率两大可量化信号；增量更新已有概念 `[[wiki/concepts/概念_Deep_Research_四大挑战|概念_Deep-Research四大挑战]]`，补充端到端复杂长文研究质量评测破解方案）
  - `Clippings/模型答错事实题，先分清是没存进去，还是这次没取出来.md` -> `raw/articles/模型答错事实题，先分清是没存进去，还是这次没取出来.md` -> `wiki/sources/模型答错事实题，先分清是没存进去，还是这次没取出来.md`（新建核心概念 `[[wiki/concepts/概念_事实性存储与提取分离诊断范式|概念_事实性存储与提取分离诊断范式]]`，系统建立存储失败 vs 访问失败诊断框架、松严双尺测试法与四阶工程排查阶梯；增量更新已有概念 `[[wiki/concepts/概念_LLM外在幻觉与上下文内幻觉|概念_LLM外在幻觉与上下文内幻觉]]`，解构外在幻觉中访问受阻的本质病因；增量更新已有概念 `[[wiki/concepts/概念_自适应快慢思考|概念_自适应快慢思考]]`，补充 Thinking to Recall 参数记忆翻找机理）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要与 1 篇新建 Concept 概念。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-07] ingest | raw/articles/DeepSeek AI Infra 一面，面爽了！！！.md & 美团AI全栈Agent一面，笑着聊完挂了！！！.md -> wiki/sources/ (+ 实体_DeepSeek, 实体_美团, 概念_Agent工具调用沙箱)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/DeepSeek AI Infra 一面，面爽了！！！.md` -> `raw/articles/DeepSeek AI Infra 一面，面爽了！！！.md` -> `wiki/sources/DeepSeek AI Infra 一面，面爽了！！！.md`（+ 新建实体 `[[wiki/entities/实体_DeepSeek|实体_DeepSeek]]`，全面梳理基础模型、Harness 微内核生态、原生 Agent 决策化路线与工程安全体系；更新已有实体 `[[wiki/entities/实体_DeepSeek_Harness|实体_DeepSeek_Harness]]`，补强组合优先 vs 框架优先哲学及 Meta-Harness 协调调度；更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]`，补充分层早停、硬信号锚定、FailureMemory 防震荡及无人值守权限熔断；更新 `[[wiki/concepts/概念_Agentic_RAG_智能体检索增强生成|概念_Agentic_RAG]]`、`[[wiki/concepts/概念_Agent三层记忆体系|概念_Agent三层记忆体系]]`、`[[wiki/concepts/概念_Agent完整轨迹评估|概念_Agent完整轨迹评估]]`、`[[wiki/concepts/概念_Agent_Skills元工具架构|概念_Agent_Skills元工具架构]]`）
  - `Clippings/美团AI全栈Agent一面，笑着聊完挂了！！！.md` -> `raw/articles/美团AI全栈Agent一面，笑着聊完挂了！！！.md` -> `wiki/sources/美团AI全栈Agent一面，笑着聊完挂了！！！.md`（+ 新建实体 `[[wiki/entities/实体_美团|实体_美团]]`，系统整合本地生活搜索理解、全栈 Agent 编排、推荐模型与三道代码安全防线；更新已有实体 `[[wiki/entities/实体_美团搜索|实体_美团搜索]]`；新建概念 `[[wiki/concepts/概念_Agent工具调用沙箱|概念_Agent工具调用沙箱]]`，跨篇沉淀文件系统隔离、网络白名单、cgroup 资源配额、受限运行时及 seccomp 系统调用拦截；增量更新 `[[wiki/concepts/概念_Agentic_RAG_智能体检索增强生成|概念_Agentic_RAG]]` 多轮澄清与短 query 扩写、`[[wiki/concepts/概念_Agent三层记忆体系|概念_Agent三层记忆体系]]` 决策信息压缩、`[[wiki/concepts/概念_Agent完整轨迹评估|概念_Agent完整轨迹评估]]` 逐步加压与客观验证标准、`[[wiki/concepts/概念_Agent_Skills元工具架构|概念_Agent_Skills元工具架构]]` 大规模路由与 MCP/Skill 分层）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要、1 篇新建 Concept 概念与 2 篇新建 Entity 实体。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-09-07] ingest | raw/articles/Anthropic 重磅发布：AI Native 软件开发方法论.md & 阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施.md -> wiki/sources/ (+ 实体_zvec-grep, 概念_AI-Native_SDLC)
- **深度阅读与物理归档 (Clippings -> raw/articles/)**：
  - `Clippings/Anthropic 重磅发布：AI Native 软件开发方法论.md` -> `raw/articles/Anthropic 重磅发布：AI Native 软件开发方法论.md` -> `wiki/sources/Anthropic 重磅发布：AI Native 软件开发方法论.md`（+ 新建概念 `[[wiki/concepts/概念_AI_Native_SDLC_AI原生软件开发生命周期|概念_AI-Native_SDLC]]`，详述六阶段产物驱动闭环、CLAUDE.md/Skill/Hook 三层规则防线与五层落地路线；更新已有实体 `[[wiki/entities/实体_Anthropic|实体_Anthropic]]` 与 `[[wiki/entities/实体_Claude_Code|实体_Claude_Code]]`；更新已有概念 `[[wiki/concepts/概念_CLAUDE.md最佳实践|概念_CLAUDE.md最佳实践]]`）
  - `Clippings/阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施.md` -> `raw/articles/阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施.md` -> `wiki/sources/阿里千问 zvec-grep：让代码搜索变成 AI Agent 基础设施.md`（+ 新建实体 `[[wiki/entities/实体_zvec-grep|实体_zvec-grep]]`，解构阿里开源 local-first 代码搜索基础设施与 CLI/MCP 架构；更新已有概念 `[[wiki/concepts/概念_混合检索|概念_混合检索]]`、`[[wiki/concepts/概念_RRF_互易秩融合|概念_Reciprocal_Rank_Fusion]]`、`[[wiki/concepts/概念_BM25_最佳匹配25算法|概念_BM25]]`、`[[wiki/concepts/概念_上下文工程|概念_上下文工程]]`，补充代码语义检索与 Agent Context Acquisition 机制；更新已有实体 `[[wiki/entities/实体_Coggle|实体_Coggle]]` 与 `[[wiki/entities/实体_Claude_Code|实体_Claude_Code]]`）
- **总索引同步挂载**：在 `wiki/index.md` 中全量登记 2 篇新建 Source 摘要、1 篇新建 Concept 概念与 1 篇新建 Entity 实体。
- **健康门禁验收**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint` 验证，图谱双链、Frontmatter 约束与索引一致性全部合格。

## [2026-08-26] fix/lint | 修复不用title你怎么介绍自己出链与下游实体死链清理（4 实体解链注销）
- **Source 页面死链清理**：`[[wiki/sources/不用title你怎么介绍自己.md]]` 作者与关联实体出链降级为普通文本 `Jiabin Lu`，彻底消除已删除实体的残余出链。
- **下游概念页解链**：`[[wiki/concepts/概念_有限与无限的游戏.md]]` 正文作者出链降级为普通文本，清理已删除关联实体列表。
- **总索引同步注销**：`[[wiki/index.md]]` 移除 `实体_陆甲彬_Jiabin_Lu`、`实体_伊凡·伊里奇之死`、`实体_托尔斯泰`、`实体_詹姆斯·卡斯_James_Carse` 4 个条目。
- **全库健康门禁验证**：`uv run --with pyyaml python scripts/vault_lint.py lint` 验证通过，全库 0 errors，死链完全清零。

## [2026-08-26] prune/refactor | 边缘低频实体（In-degree <= 1）全量审阅、模型家族化整合与精准精简（清理 18 篇，聚合 3 篇，保留核心基建）
- **模型家族化聚合 (Family Consolidation)**：
  - 聚合建立 `[[wiki/entities/实体_GLM系列|实体_GLM系列]]` 与 `[[wiki/entities/实体_GPT系列|实体_GPT系列]]`，吸收 GLM-5.2 与 GPT-5.6 的后训练作弊防御与长程评测经验；
  - 聚合建立 `[[wiki/entities/实体_Gemma系列|实体_Gemma系列]]`，系统收录 Google DeepMind 开源大模型家族架构创新（滑动窗口注意力、双层 Norm 等）；`[[wiki/entities/实体_Gemini|实体_Gemini]]` 聚焦多模态助手与 AIGC 工具生态。
- **低频与单篇实体精准清理 (Pruning)**：
  - 依照用户审批裁决，物理清理 18 篇低频/单篇顺带提及/无跨篇复利价值的实体（包括 `史蒂夫·乔布斯`、`评论尸`、`翻斗花园二蛋`、`艾逗笔_idoubi`、`MCP_so`、`Simran_Jumani`、`qmd`、`METR`、`陈丹琦团队`、`港中深与上海AI实验室`、`Leonis_Capital`、`Surge_AI`、`Florence-2`、`AI2_Tmax`、`AI_Online` 等）；
  - 全库 11 处相关 Source 摘要页与概念页面精准降级为普通文本提及，行内无损解耦。
- **作者归档体系确立与基石实体保留**：
  - 保留作者个人实体 `[[wiki/entities/实体_Hugo_Yang|实体_Hugo_Yang]]` 并确立 `raw/out-blogs/` 专属目录规范与 AGENTS.md §1.1 注册；
  - 保留核心技术基石实体（`Thinking_Machines_Lab`、`uv`、`LangSmith`、`Unsloth`、`CherryStudio`、`Docling`、`DiT`、`DEITA`、`MoDS`、`Agent_TARS` 等 22 篇）。
- **总索引与全库门禁通过**：
  - 同步清理 `wiki/index.md` 对应条目；
  - 运行 `uv run --with pyyaml python scripts/vault_lint.py lint`，全库 0 errors，死链与 Schema 校验 100% 绿灯。

## [2026-08-26] refactor/lint | 实体与概念上游来源 (sources) 全量纠偏与规范化（修复 77 篇：28 实体 + 49 概念）
- **虚假来源清洗 (Phantom Removal)**：严格比对全库双链与专名提及，剔除早期生成遗留的张冠李戴无关 Source（如 `实体_Gamma` 挂载 PyTorch 代码等）。
- **真实双链补全**：全面对齐 Source 摘要页的物理出链与末端页面的反向引用，补齐合规 sources 列表。
- **分层溯源纪律达成**：末端产物 100% 仅指向 `wiki/sources/`，彻底杜绝越级与断链。

## [2026-08-26] lint/prune | 恢复 23 篇 raw/playbooks 物理文献，清理废弃概念/实体并消除全库 26 个来源死链 (Vault Lint 100% 绿灯)
- **Playbooks 物理原稿捞回**：从 Git 历史提交 `4ce75bd~1` 中无损恢复误删的 23 篇 `raw/playbooks/` 物理文献，23 篇 `wiki/sources/` 结构化摘要的上游关联全部自愈。
- **废弃概念与实体清理**：物理删除无上游支撑的废弃概念 `[[wiki/concepts/概念_数据版本控制与DVC|概念_数据版本控制与DVC]]` 与废弃实体 `[[wiki/entities/实体_Sim_AI工作流框架|实体_Sim_AI工作流框架]]`，并同步自 `wiki/index.md` 剔除对应索引。
- **概念上游来源纠偏**：更新 `[[concepts/概念_Loop_Engineering循环工程|概念_Graph_Engineering图工程]]`，剔除已删除的 `19fbed_part2` 上游来源并解耦废弃实体链接。
- **全库健康门禁验证**：执行 `uv run --with pyyaml python scripts/vault_lint.py lint`，全库 0 errors，图谱死链、Schema 与索引挂载 100% 合规通过。

## [2026-08-26] chore/lint | 全库 Tag 体系合规性治理与管线加固 (Tag Normalization, Raw Backfill & Gatekeeper Upgrade)
- **Tag 体系全局治理与映射修复**：运行 `scripts/normalize_tags.py` 对全库 1021 篇 Markdown 进行全量扫描与治理，将 216 处非法 Tag（包含 76 篇邮件拆分文献中的 180+ 英文自由词、顶层泛用池化词 `RAG`/`LLM`/`CV`、未注册分支及 `clippings` 脏数据）严格归一化映射为 `AGENTS.md` §5 标准白名单，全库违规 Tag 清零。
- **Tag 规则单向同步与 Fallback 改造**：将 `scripts/normalize_tags.py` 的合规标签规则单向同步至 `scripts/vault_lint.py` 单一事实来源；改造 Fallback 策略，严禁基于正文关键词猜测分类，去噪后为空时置 `[]` 并输出明确告警。
- **历史裸文本 100% 回溯补全**：编写并执行 `scripts/backfill_raw_frontmatter.py`，为 `raw/articles/` 下 76 篇早期邮件拆分生成的无 Frontmatter 裸文本批量回溯注入标准 YAML Frontmatter 骨架并继承对应 Source 标签，全库无元数据裸文本彻底清零。
- **YAML Frontmatter 净化**：清理 `wiki/sources/` 中遗留的 `confidence`、`created` 等非标字段，规范属性结构。
- **上游邮件管线加固**：修改 `scripts/mail_pipeline.py`，在拆分生成待审文章时默认注入标准 YAML Frontmatter，从源头杜绝裸文本 Ingest 导致的 Tag 失控。
- **门禁防线升级与测试全量覆盖**：升级 `scripts/vault_lint.py` Check 0，增加基于 `AGENTS.md` 的 Tag 白名单与顶层池化排他性硬性校验；新增 `scripts/test_normalize_tags.py`，全量 36 组单元测试通过率 100%。

## [2026-08-20] ingest | raw/articles/搜索没有变便宜，但 Agent 把它拆成了新的供应链.md & 深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md -> wiki/sources/ (+ 实体_Tavily, 实体_Exa, 概念_Agentic_Web_Search, 实体_DeepSeek_Harness, 实体_Cordis, 实体_Codex, 实体_鸭哥, 概念_Self-Harness, 概念_Harness_Engineering)
- **深度阅读与语法净化**：深度阅读 `Clippings/` 下 Batch 2 的 2 篇剪藏文章，在 `tmp/sanitized/` 生成临时安全阅读视图，排查并确保语法纯净且无越级链接。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/搜索没有变便宜，但 Agent 把它拆成了新的供应链.md` -> `raw/articles/搜索没有变便宜，但 Agent 把它拆成了新的供应链.md` -> `wiki/sources/搜索没有变便宜，但 Agent 把它拆成了新的供应链.md`（+ 新建概念 `[[wiki/concepts/概念_Agentic_Web_Search_智能体网络搜索|概念_Agentic_Web_Search]]`，定义搜索 Stack 四层解耦与排序反馈信号重构；新建实体 `[[wiki/entities/实体_Tavily|实体_Tavily]]` 与 `[[wiki/entities/实体_Exa|实体_Exa]]`；更新已有实体 `[[wiki/entities/实体_鸭哥|实体_鸭哥]]`）
  - `Clippings/深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md` -> `raw/articles/深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md` -> `wiki/sources/深度剖析 DeepSeek 最新的 Harness DSH：为了自进化这盘醋包了一整盘饺子.md`（+ 更新已有实体 `[[wiki/entities/实体_DeepSeek_Harness|实体_DeepSeek_Harness]]`、`[[wiki/entities/实体_Cordis|实体_Cordis]]` 与 `[[wiki/entities/实体_Codex|实体_Codex]]`，系统性对比 DSH 命令式微内核与 Codex 声明式插件架构；更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]` 与 `[[wiki/concepts/概念_Self_Harness_自主进化宿主系统|概念_Self-Harness]]`，深入解构 Agent Loop 插件化解耦对运行时自进化的底层支撑；更新已有实体 `[[wiki/entities/实体_鸭哥|实体_鸭哥]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页、1 篇 Concept 概念页和 2 篇 Entity 实体页全量注册挂载至 `wiki/index.md` 对应列表中。

## [2026-08-20] ingest | raw/articles/Firecrawl 新工具开源，anydoc，将各种输入转换为md.md & 刚刚，DeepSeek Harness震撼开源：一切皆插件.md -> wiki/sources/ (+ 实体_anydoc, 实体_Firecrawl, 实体_DeepSeek_Harness, 实体_Cordis, 概念_Harness_Engineering, 概念_Self-Harness, 概念_文档结构切分)
- **深度阅读与语法净化**：深度阅读 `Clippings/` 下的 2 篇剪藏文章，在 `tmp/sanitized/` 生成临时安全阅读视图，排查并确保语法纯净且无越级链接。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/Firecrawl 新工具开源，anydoc，将各种输入转换为md.md` -> `raw/articles/Firecrawl 新工具开源，anydoc，将各种输入转换为md.md` -> `wiki/sources/Firecrawl 新工具开源，anydoc，将各种输入转换为md.md`（+ 新建实体 `[[wiki/entities/实体_anydoc|实体_anydoc]]`、`[[wiki/entities/实体_Firecrawl|实体_Firecrawl]]`；更新已有概念 `[[wiki/concepts/概念_文档结构切分|概念_文档结构切分]]`，补充中间稿两阶段解析与 Rust 高性能数据提取范式）
  - `Clippings/刚刚，DeepSeek Harness震撼开源：一切皆插件.md` -> `raw/articles/刚刚，DeepSeek Harness震撼开源：一切皆插件.md` -> `wiki/sources/刚刚，DeepSeek Harness震撼开源：一切皆插件.md`（+ 新建实体 `[[wiki/entities/实体_DeepSeek_Harness|实体_DeepSeek_Harness]]`、`[[wiki/entities/实体_Cordis|实体_Cordis]]`；更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]`，补充微内核插件化、Session Log 权威事件源、生命周期交通规则与 PTC 模式；更新已有概念 `[[wiki/concepts/概念_Self_Harness_自主进化宿主系统|概念_Self-Harness]]`，补充自指 Cordis 运行时动态插件热插拔）
- **索引更新**：将新建的 2 篇 Source 摘要页和 4 篇 Entity 实体页全量注册挂载至 `wiki/index.md` 对应列表中。

## [2026-08-10] ingest | raw/articles/2026-08-05_How-to-serve-5-models-on-one-GPU_19fd38.md -> wiki/sources/2026-08-05_How-to-serve-5-models-on-one-GPU_19fd38.md (+ 实体_Superlinked_Inference_Engine, 实体_vLLM)

## [2026-08-10] ingest | raw/articles/2026-08-07_8-LLM-precision-formats_19fddf.md -> wiki/sources/2026-08-07_8-LLM-precision-formats_19fddf.md (+ 概念_量化, 概念_混合精度训练, 概念_LoRA与QLoRA显存, 实体_vLLM)

## [2026-08-04] lint/prune | prune raw/articles/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md (+ Cascading cleanup source, index & gc)

## [2026-08-04] ingest | raw/articles/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md -> wiki/sources/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 1 篇文章，进行行内伪 tag 和伪双链排查，确认无需转义，确保兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md` -> `raw/articles/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md` -> `wiki/sources/2026-08-01_Succeed-in-ai-engineering-roles_19fbed_part5.md`（该文为会员推广，不创建任何新实体或概念，已生成 Source 摘要页并列出全栈 AI 工程师需要重点修习的课程大纲能力清单，已做好物理文献双链反向链接）
- **索引更新**：将新建的 1 篇 Source 摘要页挂载到 `wiki/index.md`。

## [2026-08-04] ingest | raw/articles/2026-08-01_Data-Version-Control_19fbed_part4.md & 2026-08-01_Double-Descent-vs.-Bias-Variance-Trade-off_19fbed_part3.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-08-01_Data-Version-Control_19fbed_part4.md` -> `raw/articles/2026-08-01_Data-Version-Control_19fbed_part4.md` -> `wiki/sources/2026-08-01_Data-Version-Control_19fbed_part4.md`（+ 新建概念 `[[wiki/concepts/概念_数据版本控制与DVC|概念_数据版本控制与DVC]]`，定义其在 MLOps 中的定位，拆解大文件限制，阐述基于哈希的元数据指针描述和物理存储分流两阶段联动机制）
  - `Clippings/DailyDoseOfDS/2026-08-01_Double-Descent-vs.-Bias-Variance-Trade-off_19fbed_part3.md` -> `raw/articles/2026-08-01_Double-Descent-vs.-Bias-Variance-Trade-off_19fbed_part3.md` -> `wiki/sources/2026-08-01_Double-Descent-vs.-Bias-Variance-Trade-off_19fbed_part3.md`（+ 新建概念 `[[wiki/concepts/概念_机器学习双下降现象|概念_机器学习双下降现象]]`，定义该现象对经典偏差-方差折中理论的挑战，阐明跨越插值界限后隐式正则化导致的二次下降，提供多项式回归重现步骤；+ 更新已有概念 `[[wiki/concepts/概念_机器学习诊断分析图表|概念_机器学习诊断分析图表]]`，在 Sources 挂载关联，并在偏差-方差折中曲线章节交叉链入新建的双下降现象概念）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇新建 Concept 页挂载到 `wiki/index.md`。

## [2026-08-04] ingest | raw/articles/2026-08-01_Free-Observability-Engineering-Masterclass-with-Liz-Fong-Jones-&-Honeycomb_19fbed_part1.md & 2026-08-01_Build-a-stock-market-research-Agentic-workflow_19fbed_part2.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突字符，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-08-01_Free-Observability-Engineering-Masterclass-with-Liz-Fong-Jones-&-Honeycomb_19fbed_part1.md` -> `raw/articles/2026-08-01_Free-Observability-Engineering-Masterclass-with-Liz-Fong-Jones-&-Honeycomb_19fbed_part1.md` -> `wiki/sources/2026-08-01_Free-Observability-Engineering-Masterclass-with-Liz-Fong-Jones-&-Honeycomb_19fbed_part1.md`（大师课广告推广，按宁缺毋滥原则不创建任何概念/实体，生成 Source 摘要页并整理 6 大章节主题的轻量化摘要）
  - `Clippings/DailyDoseOfDS/2026-08-01_Build-a-stock-market-research-Agentic-workflow_19fbed_part2.md` -> `raw/articles/2026-08-01_Build-a-stock-market-research-Agentic-workflow_19fbed_part2.md` -> `wiki/sources/2026-08-01_Build-a-stock-market-research-Agentic-workflow_19fbed_part2.md`（+ 新建实体 `[[wiki/entities/实体_Sim_AI工作流框架|实体_Sim_AI工作流框架]]`，定义可视化 AI 工作流拖拽构建框架并梳理核心特征与应用；更新已有概念 `[[concepts/概念_Loop_Engineering循环工程|概念_Graph_Engineering图工程]]`，挂载 sources 关联，并链入相关实体）
- **索引更新**：将新创建的 2 篇 Source 摘要页和 1 篇新建 Entity 实体页挂载到 `wiki/index.md`。

## [2026-08-04] ingest | raw/articles/2026-07-31_6-automatic-optimization-methods-for-LLM-systems_19fb9f.md & 2026-07-31_Subagents-vs.-Agent-Teams_19fb9f.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-31_6-automatic-optimization-methods-for-LLM-systems_19fb9f.md` -> `raw/articles/2026-07-31_6-automatic-optimization-methods-for-LLM-systems_19fb9f.md` -> `wiki/sources/2026-07-31_6-automatic-optimization-methods-for-LLM-systems_19fb9f.md`（+ 新建概念 `[[concepts/概念_Agent系统自动优化闭环|概念_LLM系统自动优化方法论]]`，定义以大模型优化大模型系统的反馈闭环，横向对比 OPRO、MIPROv2、TextGrad、GEPA、AlphaEvolve 与 AutoResearch 六大技术并整理对比表格，交叉链入 `[[wiki/concepts/概念_GEPA提示词进化算法|概念_GEPA提示词进化算法]]`）
  - `Clippings/DailyDoseOfDS/2026-07-31_Subagents-vs.-Agent-Teams_19fb9f.md` -> `raw/articles/2026-07-31_Subagents-vs.-Agent-Teams_19fb9f.md` -> `wiki/sources/2026-07-31_Subagents-vs.-Agent-Teams_19fb9f.md`（+ 更新已有概念 `[[wiki/concepts/概念_Claude_Code多智能体协同机制|概念_Claude_Code多智能体协同机制]]`，在 Sources 挂载关联，补强了 Sub-agents 的 Context 压缩与隔离、Agent Teams 的 Shared Task List 看板依赖驱动与 P2P 协商机制；新增“以上下文为中心的分治（Context-centric Decomposition）”章节，详述角色分工与上下文划分、Git 并发冲突警告、5 大编排模式与 3 大失败诱因）
- **索引更新**：将新建 the 2 篇 Source 摘要页和 1 篇新建 Concept 概念页挂载到 `wiki/index.md`。

## [2026-08-04] ingest | raw/articles/2026-07-28_CPU-vs-GPU-vs-TPU-vs-NPU-vs-LPU_19faa9.md & 2026-07-28_Technical-LLM-interview-question!_19faa9.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无行内伪 tag 和伪双链，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-28_CPU-vs-GPU-vs-TPU-vs-NPU-vs-LPU_19faa9.md` -> `raw/articles/2026-07-28_CPU-vs-GPU-vs-TPU-vs-NPU-vs-LPU_19faa9.md` -> `wiki/sources/2026-07-28_CPU-vs-GPU-vs-TPU-vs-NPU-vs-LPU_19faa9.md`（+ 新建概念 `[[wiki/concepts/概念_AI硬件加速芯片架构|概念_AI硬件加速芯片架构]]`，定义五大硬件架构的物理特征与存储层级，对比其动态/静态调度机制，深入分析存储带宽瓶颈，并交叉链入 `[[wiki/concepts/概念_FlashAttention_快速注意力|概念_FlashAttention]]` 阐述软硬件协同优化）
  - `Clippings/DailyDoseOfDS/2026-07-28_Technical-LLM-interview-question!_19faa9.md` -> `raw/articles/2026-07-28_Technical-LLM-interview-question!_19faa9.md` -> `wiki/sources/2026-07-28_Technical-LLM-interview-question!_19faa9.md`（+ 更新已有概念 `[[wiki/concepts/概念_LLM应用评估体系|概念_LLM应用评估体系]]`，在“Agent 完整交互轨迹评估”下追加“轨迹样本的轻量化过滤：基于轻量行为信号的采样策略”子小节，解构 DigitalOcean 的 3 类轻量行为信号以及隐性缺陷筛选的业务收益；追加 sources 关联）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇新建 Concept 概念页挂载到 `wiki/index.md`。

## [2026-08-04] ingest | raw/articles/2026-07-27_Graph-engineering-clearly-explained_19fa57.md & 2026-07-27_The-anatomy-of-diffusion-LLMs_19fa57.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突字符，确保兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-27_Graph-engineering-clearly-explained_19fa57.md` -> `raw/articles/2026-07-27_Graph-engineering-clearly-explained_19fa57.md` -> `wiki/sources/2026-07-27_Graph-engineering-clearly-explained_19fa57.md`（+ 新建概念 `[[concepts/概念_Loop_Engineering循环工程|概念_Graph_Engineering图工程]]`，定义图工程内涵与物理三要素，展示嵌套同轴系统，系统拆解四大痛点设计准则，并交叉链入 `[[wiki/concepts/概念_Loop_Engineering循环工程|概念_Loop_Engineering循环工程]]` 与 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]`）
  - `Clippings/DailyDoseOfDS/2026-07-27_The-anatomy-of-diffusion-LLMs_19fa57.md` -> `raw/articles/2026-07-27_The-anatomy-of-diffusion-LLMs_19fa57.md` -> `wiki/sources/2026-07-27_The-anatomy-of-diffusion-LLMs_19fa57.md`（+ 新建概念 `[[concepts/概念_扩散模型|概念_扩散大语言模型_dLLMs]]`，定义其物理架构，对比自回归计算特征与 memory-bound/compute-bound，剖析离散掩码扩散机制、Block Diffusion、注意力掩码退火与推理加速技术，交叉链入 `[[wiki/concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-07-24_Quantile-regression_19f962.md & 2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突字符，确保兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-24_Quantile-regression_19f962.md` -> `raw/articles/2026-07-24_Quantile-regression_19f962.md` -> `wiki/sources/2026-07-24_Quantile-regression_19f962.md`（+ 新建概念 `[[wiki/concepts/概念_分位数回归与Pinball_Loss.md|概念_分位数回归与Pinball_Loss]]`，详细推导 Pinball Loss 的不对称加权与几何拉伸逻辑；更新已有概念 `[[wiki/concepts/概念_机器学习损失函数.md|概念_机器学习损失函数]]`，在表格中新增分位数损失项）
  - `Clippings/DailyDoseOfDS/2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57.md` -> `raw/articles/2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57.md` -> `wiki/sources/2026-07-27_Agent-memory-and-state-are-not-the-same-thing!_19fa57.md`（+ 新建概念 `[[wiki/concepts/概念_Agent内存与状态管理.md|概念_Agent内存与状态管理]]`，定义并深度对比状态（State）与记忆（Memory），阐述单步 Checkpoint 容灾恢复与多智能体内存隔离；更新已有概念 `[[wiki/concepts/概念_Harness_Engineering.md|概念_Harness_Engineering]]`，在可靠执行控制中补充状态与记忆的解耦管理）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇新建 Concept 页面挂载到 `wiki/index.md` 对应列表中。

## [2026-08-04] ingest | raw/articles/2026-07-24_11-LLM-evaluation-methods_19f962.md & 2026-07-24_Delta-attention-in-Kimi-K3-to-fix-growing-KV-cache_19f962.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突字符，确保兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-24_11-LLM-evaluation-methods_19f962.md` -> `raw/articles/2026-07-24_11-LLM-evaluation-methods_19f962.md` -> `wiki/sources/2026-07-24_11-LLM-evaluation-methods_19f962.md`（+ 更新已有概念 `[[wiki/concepts/概念_LLM应用评估体系.md|概念_LLM应用评估体系]]`，在正文追加“11 种核心评估指标与方法”章节，涵盖 BLEU/ROUGE/BERTScore 等 11 种指标的定义、局限与最佳实践，并同步更新 frontmatter 中的 sources 列表）
  - `Clippings/DailyDoseOfDS/2026-07-24_Delta-attention-in-Kimi-K3-to-fix-growing-KV-cache_19f962.md` -> `raw/articles/2026-07-24_Delta-attention-in-Kimi-K3-to-fix-growing-KV-cache_19f962.md` -> `wiki/sources/2026-07-24_Delta-attention-in-Kimi-K3-to-fix-growing-KV-cache_19f962.md`（+ 新建概念 `[[wiki/concepts/概念_Delta_Attention与增量矩阵缓存.md|概念_Delta_Attention与增量矩阵缓存]]`，详细对比了固定大小矩阵增量注意力与传统自回归 KV Cache 的空间与计算复杂度差异，拆解了 Delta Rule 先读后写与只写差值的二步写机制，以及近似召回在生产落地中的 Interleaving 交替编织方案；更新了已有概念 `[[wiki/concepts/概念_KV_Cache.md|概念_KV_Cache]]`，追加关联与 sources）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇新建 Concept 页面挂载到 `wiki/index.md` 对应列表中。

## [2026-08-04] ingest | raw/articles/2026-07-14_The-four-types-of-agent-loops_19f617.md & 2026-07-21_5-LLM-Quantization-Techniques_19f86b.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章。对 `2026-07-14_The-four-types-of-agent-loops_19f617.md` 中的行内伪 tag `#1)`,`#2)`,`#3)`,`#4)` 进行了转义净化（转义为 `\#1)`,`\#2)`,`\#3)`,`\#4)`），确保其语法纯净且不干扰 Obsidian 标签分类。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-14_The-four-types-of-agent-loops_19f617.md` -> `raw/articles/2026-07-14_The-four-types-of-agent-loops_19f617.md` -> `wiki/sources/2026-07-14_The-four-types-of-agent-loops_19f617.md`（+ 更新已有概念 `[[wiki/concepts/概念_Loop_Engineering循环工程.md|概念_Loop_Engineering循环工程]]`，追加了“智能体循环的四种类型 (The Four Types of Agent Loops)”章节，深入对比了单步交互、目标驱动、时间触发和事件主动四种循环结构的机制、场景、规模化能力与容灾区别，并包含对比矩阵表格；同步追加 sources 元数据）
  - `Clippings/DailyDoseOfDS/2026-07-21_5-LLM-Quantization-Techniques_19f86b.md` -> `raw/articles/2026-07-21_5-LLM-Quantization-Techniques_19f86b.md` -> `wiki/sources/2026-07-21_5-LLM-Quantization-Techniques_19f86b.md`（+ 新建概念 `[[wiki/concepts/概念_LLM量化技术与离群值处理.md|概念_LLM量化技术与离群值处理]]`，定义了量化数值折算收益，详细剖析大模型激活特征中 0.1% 离群值对 naive 舍入精度的压塌现象，深入对比 RTN、GPTQ、AWQ、LLM.int8()、QAT 五大方案应对离群值的机制，并交叉链入 `[[wiki/concepts/概念_LLM推理两阶段.md|LLM推理两阶段]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇新建 Concept 页面挂载到 `wiki/index.md` 对应列表中。

## [2026-08-04] ingest | raw/articles/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md & 2026-07-14_NVIDIA-researchers-built-a-new-transformer-variant_19f617.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突字符，确保兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md` -> `raw/articles/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md` -> `wiki/sources/2026-07-07_Rethinking-KV-caching-for-production-inference_19f3d7.md`（+ 新建概念 `[[wiki/concepts/概念_LMCache_解耦式KV缓存|概念_解耦式KV缓存与LMCache]]`，深刻剖析 LMCache 的解耦独立旁路进程、多 GPU 零拷贝和多层并行异步加载机制，以及 CacheBlend 基于选择性重计算复用 KV Cache 提速 2-4x 的原理；更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]`，追加智能体推理 62% 重复 token 浪费的斯坦福调研背景与交叉引用）
  - `Clippings/DailyDoseOfDS/2026-07-14_NVIDIA-researchers-built-a-new-transformer-variant_19f617.md` -> `raw/articles/2026-07-14_NVIDIA-researchers-built-a-new-transformer-variant_19f617.md` -> `wiki/sources/2026-07-14_NVIDIA-researchers-built-a-new-transformer-variant_19f617.md`（+ 新建概念 `[[wiki/concepts/概念_SparDA预测式KV缓存预取|概念_SparDA预测式KV缓存预取]]`，剖析 SparDA 利用 Forecast 投影异步预取下一层 KV 块从而实现数据传输与计算重叠（Overlap）的机制，及分组级廉价选择器提速原理，总结 1.7x 解码加速、5.3x 吞吐量增幅与 +6.5 长推理准确率物理收益，交叉链入 `[[概念_LLM推理两阶段]]`；更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]` 建立双向链入与 sources 关联）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表中。

## [2026-08-04] ingest | raw/articles/2026-07-03_Prompt,-context,-harness-&-loop-engineering_19f29f.md & 2026-07-07_4-LLM-text-generation-strategies_19f3d7.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-07-03_Prompt,-context,-harness-&-loop-engineering_19f29f.md` -> `raw/articles/2026-07-03_Prompt,-context,-harness-&-loop-engineering_19f29f.md` -> `wiki/sources/2026-07-03_Prompt,-context,-harness-&-loop-engineering_19f29f.md`（+ 更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]`、`[[wiki/concepts/概念_Loop_Engineering循环工程|概念_Loop_Engineering循环工程]]` 与 `[[wiki/concepts/概念_上下文工程|概念_上下文工程]]`。其中在 `概念_上下文工程` 中新增四层工程抽象阶梯的由内而外嵌套 Mermaid 关系图）
  - `Clippings/DailyDoseOfDS/2026-07-07_4-LLM-text-generation-strategies_19f3d7.md` -> `raw/articles/2026-07-07_4-LLM-text-generation-strategies_19f3d7.md` -> `wiki/sources/2026-07-07_4-LLM-text-generation-strategies_19f3d7.md`（+ 新建概念 `[[wiki/concepts/概念_LLM文本生成解码策略|概念_LLM文本生成解码策略]]`，详尽对比贪婪搜索、多项式采样、束搜索与对比搜索四大解码策略的特征与计算资源权衡，并交叉链接到 `LLM文本生成解码参数`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇 Concept 页面挂载到 `wiki/index.md` 对应列表中。

## [2026-08-04] ingest | raw/articles/2026-06-25_The-AI-engineering-master-stack-for-2026!_19f00c.md & 2026-07-03_11-most-important-plots-in-DSML_19f29f.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-06-25_The-AI-engineering-master-stack-for-2026!_19f00c.md` -> `raw/articles/2026-06-25_The-AI-engineering-master-stack-for-2026!_19f00c.md` -> `wiki/sources/2026-06-25_The-AI-engineering-master-stack-for-2026!_19f00c.md`（+ 新建概念 `概念_AI工程技术栈全景_2026`）
  - `Clippings/DailyDoseOfDS/2026-07-03_11-most-important-plots-in-DSML_19f29f.md` -> `raw/articles/2026-07-03_11-most-important-plots-in-DSML_19f29f.md` -> `wiki/sources/2026-07-03_11-most-important-plots-in-DSML_19f29f.md`（+ 新建概念 `[[wiki/concepts/概念_机器学习诊断分析图表|概念_机器学习诊断分析图表]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-06-24_Recursive-language-models_19ef72.md & 2026-06-25_6-components-of-context-engineering_19f00c.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-06-24_Recursive-language-models_19ef72.md` -> `raw/articles/2026-06-24_Recursive-language-models_19ef72.md` -> `wiki/sources/2026-06-24_Recursive-language-models_19ef72.md`（+ 新建概念 `[[wiki/concepts/概念_RLM递归语言模型|概念_RLM递归语言模型]]`；更新已有概念 `[[wiki/concepts/概念_Context_Rot_上下文衰退|概念_Context_Rot]]`）
  - `Clippings/DailyDoseOfDS/2026-06-25_6-components-of-context-engineering_19f00c.md` -> `raw/articles/2026-06-25_6-components-of-context-engineering_19f00c.md` -> `wiki/sources/2026-06-25_6-components-of-context-engineering_19f00c.md`（+ 更新已有概念 `[[wiki/concepts/概念_上下文工程|概念_上下文工程]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-06-18_Visual-guide-to-Bi-encoders,-Cross-encoders-&-ColBERT_19edcc.md & 2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-06-18_Visual-guide-to-Bi-encoders,-Cross-encoders-&-ColBERT_19edcc.md` -> `raw/articles/2026-06-18_Visual-guide-to-Bi-encoders,-Cross-encoders-&-ColBERT_19edcc.md` -> `wiki/sources/2026-06-18_Visual-guide-to-Bi-encoders,-Cross-encoders-&-ColBERT_19edcc.md`（+ 更新已有概念 `[[wiki/concepts/概念_双编码器与交叉编码器|概念_双编码器与交叉编码器]]`，在其中新增 “延迟交互机制：ColBERT” 章节，增加 ColBERT 双重优势介绍及 MaxSim 算子原理）
  - `Clippings/DailyDoseOfDS/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md` -> `raw/articles/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md` -> `wiki/sources/2026-06-24_Loop-engineering,-clearly-explained!_19ef72.md`（+ 新建概念 `[[wiki/concepts/概念_Loop_Engineering循环工程|概念_Loop_Engineering循环工程]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 1 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-06-08_An-intuitive-guide-to-non-linearity-of-ReLU_19ea91.md & 2026-06-14_7-LLM-generation-parameters_19ec7f.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-06-08_An-intuitive-guide-to-non-linearity-of-ReLU_19ea91.md` -> `raw/articles/2026-06-08_An-intuitive-guide-to-non-linearity-of-ReLU_19ea91.md` -> `wiki/sources/2026-06-08_An-intuitive-guide-to-non-linearity-of-ReLU_19ea91.md`（+ 新建概念 `概念_ReLU激活函数非线性拟合本质`）
  - `Clippings/DailyDoseOfDS/2026-06-14_7-LLM-generation-parameters_19ec7f.md` -> `raw/articles/2026-06-14_7-LLM-generation-parameters_19ec7f.md` -> `wiki/sources/2026-06-14_7-LLM-generation-parameters_19ec7f.md`（+ 新建概念 `概念_LLM文本生成解码参数`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 概念页挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-06-01_Categorization-of-clustering-algorithms_19e84f.md & 2026-06-01_Claude-Code-dynamic-workflows,-explained!_19e84f.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-06-01_Categorization-of-clustering-algorithms_19e84f.md` -> `raw/articles/2026-06-01_Categorization-of-clustering-algorithms_19e84f.md` -> `wiki/sources/2026-06-01_Categorization-of-clustering-algorithms_19e84f.md`（+ 新建概念 `[[wiki/concepts/概念_聚类算法分类综述|概念_聚类算法分类综述]]`）
  - `Clippings/DailyDoseOfDS/2026-06-01_Claude-Code-dynamic-workflows,-explained!_19e84f.md` -> `raw/articles/2026-06-01_Claude-Code-dynamic-workflows,-explained!_19e84f.md` -> `wiki/sources/2026-06-01_Claude-Code-dynamic-workflows,-explained!_19e84f.md`（+ 新建概念 `[[wiki/concepts/概念_Claude_Code多智能体协同机制|概念_Claude_Code多智能体协同机制]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 概念页挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-05-05_Train-classical-ML-models-on-large-datasets_19dfa2.md & 2026-05-25_Build-portable-ML-models-with-ONNX_19e60c.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-05-05_Train-classical-ML-models-on-large-datasets_19dfa2.md` -> `raw/articles/2026-05-05_Train-classical-ML-models-on-large-datasets_19dfa2.md` -> `wiki/sources/2026-05-05_Train-classical-ML-models-on-large-datasets_19dfa2.md`（+ 新建概念 `概念_Random_Patches大数据训练`）
  - `Clippings/DailyDoseOfDS/2026-05-25_Build-portable-ML-models-with-ONNX_19e60c.md` -> `raw/articles/2026-05-25_Build-portable-ML-models-with-ONNX_19e60c.md` -> `wiki/sources/2026-05-25_Build-portable-ML-models-with-ONNX_19e60c.md`（+ 新建概念 `概念_ONNX模型跨平台部署`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-05-03_How-LLM-inference-works-internally_19deee.md & 2026-05-05_How-does-BM25-ranking-algorithm-work_19dfa2.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-05-03_How-LLM-inference-works-internally_19deee.md` -> `raw/articles/2026-05-03_How-LLM-inference-works-internally_19deee.md` -> `wiki/sources/2026-05-03_How-LLM-inference-works-internally_19deee.md`（+ 新建概念 `[[wiki/concepts/概念_LLM推理两阶段|概念_LLM推理两阶段]]`；更新已有概念 `[[wiki/concepts/概念_KV_Cache_键值缓存|概念_KV_Cache]]`）
  - `Clippings/DailyDoseOfDS/2026-05-05_How-does-BM25-ranking-algorithm-work_19dfa2.md` -> `raw/articles/2026-05-05_How-does-BM25-ranking-algorithm-work_19dfa2.md` -> `wiki/sources/2026-05-05_How-does-BM25-ranking-algorithm-work_19dfa2.md`（+ 新建概念 `概念_BM25检索算法`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-05-01_A-tricky-LLM-interview-question-for-AI-Engineers_19de58.md & 2026-05-01_How-to-beat-GRPO-without-touching-model-weights_19de58.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确保语法纯净并兼容 Obsidian 双链图谱。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-05-01_A-tricky-LLM-interview-question-for-AI-Engineers_19de58.md` -> `raw/articles/2026-05-01_A-tricky-LLM-interview-question-for-AI-Engineers_19de58.md` -> `wiki/sources/2026-05-01_A-tricky-LLM-interview-question-for-AI-Engineers_19de58.md`（+ 新建概念 `概念_大模型蒸馏的容量匹配法则`）
  - `Clippings/DailyDoseOfDS/2026-05-01_How-to-beat-GRPO-without-touching-model-weights_19de58.md` -> `raw/articles/2026-05-01_How-to-beat-GRPO-without-touching-model-weights_19de58.md` -> `wiki/sources/2026-05-01_How-to-beat-GRPO-without-touching-model-weights_19de58.md`（+ 新建概念 `[[wiki/concepts/概念_GEPA提示词进化算法|概念_GEPA提示词进化算法]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-04-23_Cyclical-feature-encoding_19dbca.md & 2026-04-23_LoRAQLoRA-explained-from-a-business-lens_19dbca.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，对行内伪 tag 和伪双链进行排查，确认无需转义，保障 Obsidian 兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-04-23_Cyclical-feature-encoding_19dbca.md` -> `raw/articles/2026-04-23_Cyclical-feature-encoding_19dbca.md` -> `wiki/sources/2026-04-23_Cyclical-feature-encoding_19dbca.md`（+ 新建概念 `概念_周期性特征编码`）
  - `Clippings/DailyDoseOfDS/2026-04-23_LoRAQLoRA-explained-from-a-business-lens_19dbca.md` -> `raw/articles/2026-04-23_LoRAQLoRA-explained-from-a-business-lens_19dbca.md` -> `wiki/sources/2026-04-23_LoRAQLoRA-explained-from-a-business-lens_19dbca.md`（+ 新建概念 `[[concepts/概念_LoRA_低秩适应微调|概念_LoRA与QLoRA微调]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a.md & 2026-04-12_20-most-common-magic-methods_19d838.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无需要转义的内容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a.md` -> `raw/articles/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a.md` -> `wiki/sources/2026-04-06_The-Anatomy-of-an-Agent-Harness_19d64a.md`（+ 更新已有概念 `[[wiki/concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering]]` 和 `[[wiki/concepts/概念_Harness优化阶梯|概念_Harness优化阶梯]]`）
  - `Clippings/DailyDoseOfDS/2026-04-12_20-most-common-magic-methods_19d838.md` -> `raw/articles/2026-04-12_20-most-common-magic-methods_19d838.md` -> `wiki/sources/2026-04-12_20-most-common-magic-methods_19d838.md`（+ 新建概念 `[[concepts/概念_Python描述符|概念_Python魔术方法]]`）
- **索引更新**：将新建 the 2 篇 Source 摘要页和 1 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-04] ingest | raw/articles/2026-03-24_RAG-vs-MetaAI's-REFRAG_19d21b.md & 2026-03-26_Breathing-KMeans-vs-KMeans_19d2bb.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无需要转义的内容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-03-24_RAG-vs-MetaAI's-REFRAG_19d21b.md` -> `raw/articles/2026-03-24_RAG-vs-MetaAI's-REFRAG_19d21b.md` -> `wiki/sources/2026-03-24_RAG-vs-MetaAI's-REFRAG_19d21b.md`（+ 新建概念 `[[wiki/concepts/概念_REFRAG_RAG压缩与过滤|概念_REFRAG_RAG压缩与过滤]]`）
  - `Clippings/DailyDoseOfDS/2026-03-26_Breathing-KMeans-vs-KMeans_19d2bb.md` -> `raw/articles/2026-03-26_Breathing-KMeans-vs-KMeans_19d2bb.md` -> `wiki/sources/2026-03-26_Breathing-KMeans-vs-KMeans_19d2bb.md`（+ 新建概念 `[[wiki/concepts/概念_Breathing_KMeans算法|概念_Breathing_KMeans算法]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-03] ingest | raw/articles/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md & 2026-03-23_Anatomy-of-the-.claude-folder_19d1c3.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无需要转义的内容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md` -> `raw/articles/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md` -> `wiki/sources/2026-03-13_What-are-RL-environments,-and-how-to-build-them_19ce93.md`（+ 新建概念 `概念_Agentic_RL环境与GRPO`）
  - `Clippings/DailyDoseOfDS/2026-03-23_Anatomy-of-the-.claude-folder_19d1c3.md` -> `raw/articles/2026-03-23_Anatomy-of-the-.claude-folder_19d1c3.md` -> `wiki/sources/2026-03-23_Anatomy-of-the-.claude-folder_19d1c3.md`（+ 新建概念 `[[wiki/concepts/概念_Claude_Code核心配置与原语|概念_Claude_Code核心配置与原语]]`）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载到 `wiki/index.md` 对应列表分类中。

## [2026-08-03] ingest | raw/articles/2026-03-04_6-must-know-MCP-primitives-for-AI-Engineers_19cba7.md & 2026-03-13_How-to-actually-use-train,-validation,-and-test-sets_19ce93.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突行内内容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-03-04_6-must-know-MCP-primitives-for-AI-Engineers_19cba7.md` -> `raw/articles/2026-03-04_6-must-know-MCP-primitives-for-AI-Engineers_19cba7.md` -> `wiki/sources/2026-03-04_6-must-know-MCP-primitives-for-AI-Engineers_19cba7.md`（+ 将已有的概念 `[[概念_MCP五大原语]]` 重命名为 `[[概念_MCP六大原语]]`，在正文中增加第 6 个核心原语 “Elicitations（启发/人工介入原语）”的原理机制与典型场景，并追加 sources 关联，更新相关页面对该概念的引用）
  - `Clippings/DailyDoseOfDS/2026-03-13_How-to-actually-use-train,-validation,-and-test-sets_19ce93.md` -> `raw/articles/2026-03-13_How-to-actually-use-train,-validation,-and-test-sets_19ce93.md` -> `wiki/sources/2026-03-13_How-to-actually-use-train,-validation,-and-test-sets_19ce93.md`（+ 新建概念 `训练验证测试集划分`，规范化定义 Train/Validation/Test 职责与验证集过拟合瓶颈，详述 K-Fold CV 与双重嵌套交叉验证（Nested CV）的底层流向，并系统总结时序、不平衡、分组数据场景下的特殊划分准则及预处理防泄漏规范，追加 sources 关联）
- **索引更新**：在 `wiki/index.md` 中更新已有概念的挂载名称，并将新生成的 2 篇 Source 摘要页和 1 篇 Concept 页面挂载到对应列表分类中。

## [2026-08-03] ingest | raw/articles/2026-02-04_Why-ML-models-need-calibration_19c2a8.md & 2026-03-04_16-techniques-to-optimize-neural-network-training_19cba7.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无需要转义的内容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2026-02-04_Why-ML-models-need-calibration_19c2a8.md` -> `raw/articles/2026-02-04_Why-ML-models-need-calibration_19c2a8.md` -> `wiki/sources/2026-02-04_Why-ML-models-need-calibration_19c2a8.md`（+ 更新已有概念 `[[wiki/concepts/概念_分类模型校准|概念_分类模型校准]]`，强化未校准模型在高开支医疗诊断与政府资金配置决策中可能导致资源分配偏差或决策失效的严重危害，并追加 sources 关联）
  - `Clippings/DailyDoseOfDS/2026-03-04_16-techniques-to-optimize-neural-network-training_19cba7.md` -> `raw/articles/2026-03-04_16-techniques-to-optimize-neural-network-training_19cba7.md` -> `wiki/sources/2026-03-04_16-techniques-to-optimize-neural-network-training_19cba7.md`（+ 更新已有概念 `[[wiki/concepts/概念_神经网络训练优化综述|概念_神经网络训练优化综述]]`，引入“动量 (Momentum)”这一新优化维度，阐述其指数加权平均平滑权重更新震荡、克服局部鞍点并加速收敛的物理机制，并追加 sources 关联）
- **索引更新**：将新建的 2 篇 Source 摘要页全量挂载至 `wiki/index.md` 的 Sources 列表中。

## [2026-08-03] ingest | raw/articles/2025-12-29_Identify-fuzzy-duplicates-at-scale_19b6bf.md & 2026-02-04_4-parallel-processing-techniques-in-Python_19c2a8.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 和伪双链排查，确认无冲突行内内容，保留原生 Markdown 兼容性。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-12-29_Identify-fuzzy-duplicates-at-scale_19b6bf.md` -> `raw/articles/2025-12-29_Identify-fuzzy-duplicates-at-scale_19b6bf.md` -> `wiki/sources/2025-12-29_Identify-fuzzy-duplicates-at-scale_19b6bf.md`（+ 新建概念 `分块阻断技术_Blocking`，详述大规模模糊重复数据清洗中分块阻断的物理原理，利用启发式规则减少 98% 以上冗余比对，并介绍在 NLP 与 RAG 中的应用）
  - `Clippings/DailyDoseOfDS/2026-02-04_4-parallel-processing-techniques-in-Python_19c2a8.md` -> `raw/articles/2026-02-04_4-parallel-processing-techniques-in-Python_19c2a8.md` -> `wiki/sources/2026-02-04_4-parallel-processing-techniques-in-Python_19c2a8.md`（+ 新建概念 `[[概念_Python并发与并行机制]]`，详细对比线程、多进程、协程和子解释器的底层机制与选型决策，阐明 GIL 的物理约束以及无 GIL 自由线程的演进方向；同时更新已有概念 `[[概念_Python_async_await并发]]`，补充协程作为协作式多任务在 CPU 密集型任务中无法物理并行的差异并建立双向交叉链接）
- **索引更新**：将新建的 2 篇 Source 摘要页和 2 篇新 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/2025-12-26_Loss-Function-of-16-ML-Algos_19b5c7.md & 2025-12-26_The-right-way-to-use-multiple-embedding-models_19b5c7.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，检查并确认正文无需要转义的行内伪 tag 和伪双链，保障 Obsidian 兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-12-26_Loss-Function-of-16-ML-Algos_19b5c7.md` -> `raw/articles/2025-12-26_Loss-Function-of-16-ML-Algos_19b5c7.md` -> `wiki/sources/2025-12-26_Loss-Function-of-16-ML-Algos_19b5c7.md`（+ 新建概念 `[[wiki/concepts/概念_机器学习损失函数|概念_机器学习损失函数]]`，汇总常用 ML 算法与典型损失函数匹配，深度剖析 kNN 与 Naive Bayes 无损失函数的物理本质）
  - `Clippings/DailyDoseOfDS/2025-12-26_The-right-way-to-use-multiple-embedding-models_19b5c7.md` -> `raw/articles/2025-12-26_The-right-way-to-use-multiple-embedding-models_19b5c7.md` -> `wiki/sources/2025-12-26_The-right-way-to-use-multiple-embedding-models_19b5c7.md`（+ 新建概念 `概念_跨模型嵌入对比局限`，深度探讨等维异构空间嵌入对比的物理限制与 3D 旋转夹角类比，并提出特征拼接与跨模型对齐训练两种标准方案）
- **索引更新**：将新生成的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/ 2025-12-02_7-categorical-data-encoding-techniques_19ae0c.md & 2025-12-02_Platt-Scaling-for-model-calibration_19ae0c.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 与伪链接检查，确认无需转义，保障 Obsidian 双链与图谱兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-12-02_7-categorical-data-encoding-techniques_19ae0c.md` -> `raw/articles/2025-12-02_7-categorical-data-encoding-techniques_19ae0c.md` -> `wiki/sources/2025-12-02_7-categorical-data-encoding-techniques_19ae0c.md`（+ 新建概念 `类别特征编码技术`，详尽阐述 7 种主要的编码机制，分析各自特征维度产出比例、基数适用性与潜在的工程陷阱）
  - `Clippings/DailyDoseOfDS/2025-12-02_Platt-Scaling-for-model-calibration_19ae0c.md` -> `raw/articles/2025-12-02_Platt-Scaling-for-model-calibration_19ae0c.md` -> `wiki/sources/2025-12-02_Platt-Scaling-for-model-calibration_19ae0c.md`（+ 新建概念 `[[概念_分类模型校准]]`，阐明模型校准的物理定义与价值，论述深度模型过度自信现象，详尽剖析 Platt 缩放的四步法、物理机制与局限性）
- **索引更新**：将新生成的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/ 2025-11-28_How-to-use-kNNs-for-imbalanced-datasets_19acc3.md & 2025-11-28_Two-techniques-to-extend-the-context-length-of-LLMs_19acc3.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/DailyDoseOfDS/` 下的 2 篇文章进行深度阅读与净化。确认行内无伪 tag 且无非 Obsidian 伪双链，保障图谱纯净与双链兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-11-28_How-to-use-kNNs-for-imbalanced-datasets_19acc3.md` -> `raw/articles/2025-11-28_How-to-use-kNNs-for-imbalanced-datasets_19acc3.md` -> `wiki/sources/2025-11-28_How-to-use-kNNs-for-imbalanced-datasets_19acc3.md`（+ 新建概念 `不平衡数据的kNN优化`，详细剖析传统 kNN 的大类支配瓶颈，对比距离权重 kNN 与动态调整 $k$ 算法的工作原理与防淹没优势）
  - `Clippings/DailyDoseOfDS/2025-11-28_Two-techniques-to-extend-the-context-length-of-LLMs_19acc3.md` -> `raw/articles/2025-11-28_Two-techniques-to-extend-the-context-length-of-LLMs_19acc3.md` -> `wiki/sources/2025-11-28_Two-techniques-to-extend-the-context-length-of-LLMs_19acc3.md`（+ 新建概念 `稀疏注意力`，阐明打破注意力二次方计算瓶颈的物理定位，详述局部窗口注意力与自适应学习注意力两种模式；并更新已有概念 `[[概念_FlashAttention_快速注意力]]` 与 `[[概念_自注意力复杂度]]`，在 `概念_FlashAttention.md` 中补充 SRAM 与 HBM 之间 I/O 搬运限制的硬件瓶颈背景）
- **索引更新**：将新生成的 2 篇 Source 摘要页和 2 篇 Concept 页面挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/ 2025-11-20_Descriptors-in-Python_19aa2d.md & 2025-11-20_Should-you-gather-more-data_19aa2d.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/DailyDoseOfDS/` 下的 2 篇文章进行阅读与净化，行内无伪 tag 和伪双链，确认无需转义，保障图谱兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-11-20_Descriptors-in-Python_19aa2d.md` -> `raw/articles/2025-11-20_Descriptors-in-Python_19aa2d.md` -> `wiki/sources/2025-11-20_Descriptors-in-Python_19aa2d.md`（+ 新建概念 `[[概念_Python描述符]]`，详细剖析描述符 `__get__`、`__set__`、`__set_name__` 的生命周期，对比传统的 `@property` getter/setter 校验缺陷，并附带标准的正数值校验与 Product 类的使用代码示例）
  - `Clippings/DailyDoseOfDS/2025-11-20_Should-you-gather-more-data_19aa2d.md` -> `raw/articles/2025-11-20_Should-you-gather-more-data_19aa2d.md` -> `wiki/sources/2025-11-20_Should-you-gather-more-data_19aa2d.md`（+ 新建概念 `学习曲线`，定义机器学习诊断中学习曲线的测定方法，阐述等分累加训练集并测量验证集表现的过程，并详细对比 Line A（未饱和/高方差）与 Line B（已饱和/高偏差）的物理意义与决策建议）
- **索引更新**：将新生成的 2 篇 Source 摘要页 and 2 篇 Concept 页面挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/ 2025-10-27_ANN-search-using-inverted-file-index_19a274.md & 2025-11-12_25-most-important-mathematical-definitions-in-DS_19a79c.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 与伪链接检查，确认无需转义，保障 Obsidian 双链与图谱兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-10-27_ANN-search-using-inverted-file-index_19a274.md` -> `raw/articles/2025-10-27_ANN-search-using-inverted-file-index_19a274.md` -> `wiki/sources/2025-10-27_ANN-search-using-inverted-file-index_19a274.md`（+ 新建概念 `[[概念_IVF_倒排索引]]`，阐明其 K-Means 聚类和两阶段检索机制与复杂度推导，并客观分析边界点遗漏的精度折中；同时将此 Source 关联更新至已有概念 `[[概念_向量索引方法]]` 和 `[[概念_近似最近邻搜索]]` 中）
  - `Clippings/DailyDoseOfDS/2025-11-12_25-most-important-mathematical-definitions-in-DS_19a79c.md` -> `raw/articles/2025-11-12_25-most-important-mathematical-definitions-in-DS_19a79c.md` -> `wiki/sources/2025-11-12_25-most-important-mathematical-definitions-in-DS_19a79c.md`（+ 新建概念 `数据科学核心数学定义`，系统梳理 MLE、Z-score、OLS、信息熵、特征值与特征向量、R方系数、KL散度、SVD 和拉格朗日乘子法等数学工具与定义，并编织关联 `[[概念_t_SNE_降维算法]]`、`[[概念_SVD_奇异值分解]]` 和 `[[概念_PCA_主成分分析]]` 等丰富双链）
- **索引更新**：将新生成的 2 篇 Source 摘要页和 2 篇 Concept 页面全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | raw/articles/ 2025-10-18_Avoid-Using-PCA-for-Visualization-Unless..._199f91.md & 2025-10-24_Top-Gradient-Boosting-Methods_19a177.md -> wiki/sources/ (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，进行行内伪 tag 与伪链接检查，确认无需转义，保障 Obsidian 双链与图谱兼容。
- **物理文件归档与 Ingest 闭环 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-10-18_Avoid-Using-PCA-for-Visualization-Unless..._199f91.md` -> `raw/articles/2025-10-18_Avoid-Using-PCA-for-Visualization-Unless..._199f91.md` -> `wiki/sources/2025-10-18_Avoid-Using-PCA-for-Visualization-Unless..._199f91.md`（+ 新建概念 `[[概念_PCA_主成分分析]]`，阐明数学原理、2D 可视化局限性及 CEV 曲线的工程应用，并以双向链接引出 `[[概念_t_SNE_降维算法]]`）
  - `Clippings/DailyDoseOfDS/2025-10-24_Top-Gradient-Boosting-Methods_19a177.md` -> `raw/articles/2025-10-24_Top-Gradient-Boosting-Methods_19a177.md` -> `wiki/sources/2025-10-24_Top-Gradient-Boosting-Methods_19a177.md`（+ 新建概念 `梯度提升决策树_GBDT`，详细对比 XGBoost、LightGBM、CatBoost、NGBoost 四大框架在树生长、类别特征、采样机制及概率预测维度的异同与选型逻辑）
- **索引更新**：将新生成的 2 篇 Source 摘要页和 2 篇 Concept 页面全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ 无标签聚类评估与 GPU 归一化优化 2 篇文章 Ingest 入库 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/DailyDoseOfDS/` 下的 2 篇文章进行阅读与语法净化（对行内伪 tag 与伪双链进行了检查和确认，无需要转义的内容，确保 Obsidian 兼容）。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-09-16_Clustering-evaluation-without-labels_199543.md` -> `raw/articles/2025-09-16_Clustering-evaluation-without-labels_199543.md` -> `wiki/sources/2025-09-16_Clustering-evaluation-without-labels_199543.md` (+ 新建概念 `无标签聚类评估指标`，对比轮廓系数、CH指数、DBCV 指标）
  - `Clippings/DailyDoseOfDS/2025-10-18_A-subtle-neural-network-optimization-technique_199f91.md` -> `raw/articles/2025-10-18_A-subtle-neural-network-optimization-technique_199f91.md` -> `wiki/sources/2025-10-18_A-subtle-neural-network-optimization-technique_199f91.md` (+ 更新已有概念 `[[概念_神经网络训练优化综述]]`，追加数据归一化时机以及 CPU-GPU I/O 搬运瓶颈说明，并将此摘要页关联到 sources 元数据中）
- **全量同步索引**：将新建的 2 篇 Source 摘要页、1 篇新建 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ PyTorch DataLoader 与 Python 显式包管理 2 篇文章 Ingest 入库 (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，检查并确认无需要转义的行内伪 tag 和伪双链，保障 Obsidian 兼容。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-08-25_PyTorch-Dataloader-has-two-terrible-default-settings_198e2e.md` -> `raw/articles/2025-08-25_PyTorch-Dataloader-has-two-terrible-default-settings_198e2e.md` -> `wiki/sources/2025-08-25_PyTorch-Dataloader-has-two-terrible-default-settings_198e2e.md` (+ 更新已存在概念 `[[概念_Memory_Pinning_固定内存]]` 和 `[[概念_神经网络训练优化综述]]`，并在“固定内存”中补充 MNIST 43s 到 9s (4.7x 加速) 的实验对比数据，建立单向推导关联)
  - `Clippings/DailyDoseOfDS/2025-08-30_Simplify-Python-imports-with-explicit-packaging_198fc6.md` -> `raw/articles/2025-08-30_Simplify-Python-imports-with-explicit-packaging_198fc6.md` -> `wiki/sources/2025-08-30_Simplify-Python-imports-with-explicit-packaging_198fc6.md` (+ 新建概念 `Python模块与包管理`，阐述 Module/Package/Library 定义、隐式命名空间包特性以及显式 `__init__.py` 的工程设计优势与实践，建立单向推导关联)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、1 篇新建 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ 交替注意力与成对句子评分 2 篇文章 Ingest 入库 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/DailyDoseOfDS/` 下的 2 篇文章进行阅读与语法净化（伪 tag 与伪链接检查，确认无需转义，保障 Obsidian 图谱兼容）。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-07-01_Full-global-attention-vs-alternating-attention_197c7a.md` -> `raw/articles/2025-07-01_Full-global-attention-vs-alternating-attention_197c7a.md` -> `wiki/sources/2025-07-01_Full-global-attention-vs-alternating-attention_197c7a.md` (+ 新建概念 `交替注意力_Alternating_Attention`，阐述其滑动窗口局部与全局注意力交替设计、突破二次方复杂度瓶颈并引用读书比喻，建立单向推导关联)
  - `Clippings/DailyDoseOfDS/2025-08-25_Building-pairwise-sentence-scoring-systems_198e2e.md` -> `raw/articles/2025-08-25_Building-pairwise-sentence-scoring-systems_198e2e.md` -> `wiki/sources/2025-08-25_Building-pairwise-sentence-scoring-systems_198e2e.md` (+ 新建概念 `[[概念_双编码器与交叉编码器]]`，对比双编码器与交叉编码器的原理、效率、精度及应用场景，并简述 AugSBERT，建立单向推导关联)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、2 篇新建 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ 多GPU训练策略与GPU加速t-SNE 2 篇文章 Ingest 入库 (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，转义行内伪 tag 与非 Obsidian 伪链接，确保 Markdown 图谱兼容。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-06-30_4-strategies-for-multi-GPU-training_197c27.md` -> `raw/articles/2025-06-30_4-strategies-for-multi-GPU-training_197c27.md` -> `wiki/sources/2025-06-30_4-strategies-for-multi-GPU-training_197c27.md` (+ 更新已有概念 `[[概念_训练并行策略]]` 和 `[[概念_模型并行]]` 并追加此文中的流水线并行 micro-batch 重叠与通信瓶颈细节，建立单向推导关联)
  - `Clippings/DailyDoseOfDS/2025-07-01_Accelerate-tSNE-with-GPU_197c7a.md` -> `raw/articles/2025-07-01_Accelerate-tSNE-with-GPU_197c7a.md` -> `wiki/sources/2025-07-01_Accelerate-tSNE-with-GPU_197c7a.md` (+ 新建概念 `[[概念_t_SNE_降维算法]]` 并阐述其二次方复杂度瓶颈与 GPU 700x 速度提升及二维投影限制，建立单向推导关联)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、1 篇新建 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ RAG切分策略与网络训练优化 2 篇文章 Ingest 入库 (+ affected pages)
- **深度阅读与语法净化**：深度阅读 `Clippings/DailyDoseOfDS/` 下的 2 篇文章，转义行内伪 tag，转义伪双链（此批次无直接受累行内 tag 或伪双链，但已确认兼容）。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-05-29_5-chunking-strategies-for-RAG_1971dc.md` -> `raw/articles/2025-05-29_5-chunking-strategies-for-RAG_1971dc.md` -> `wiki/sources/2025-05-29_5-chunking-strategies-for-RAG_1971dc.md` (+ 关联 `[[概念_文本切分五层级]]` 等 5 篇已有概念页，追加 sources 并微调其正文，其中在“文本切分五层级”中添加了结构化对比矩阵以及 LLM-based chunking 原理优缺点)
  - `Clippings/DailyDoseOfDS/2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md` -> `raw/articles/2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md` -> `wiki/sources/2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md` (+ 新建 `[[概念_Gradient_Accumulation_梯度累积]]`、`[[概念_神经网络训练优化综述]]`；更新 `[[概念_Memory_Pinning_固定内存]]`、`[[概念_激活值重计算]]` 并追加此文中的性能数据点)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、2 篇新建 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw/articles/ 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/DailyDoseOfDS/` 下的 2 篇文章进行净化，确保行内伪 tag 和伪双链全部转义，保障图谱兼容。
- **完成 2 篇文章 Ingest 闭环与物理文件归档 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-04-23_11-Types-of-Variables-in-a-Dataset_196640.md` -> `raw/articles/2025-04-23_11-Types-of-Variables-in-a-Dataset_196640.md` -> `wiki/sources/2025-04-23_11-Types-of-Variables-in-a-Dataset_196640.md` (+ 新建 `数据集变量分类`)
  - `Clippings/DailyDoseOfDS/2025-05-07_Memory-Pinning-to-accelerate-model-training_196ac3.md` -> `raw/articles/2025-05-07_Memory-Pinning-to-accelerate-model-training_196ac3.md` -> `wiki/sources/2025-05-07_Memory-Pinning-to-accelerate-model-training_196ac3.md` (+ 新建 `[[概念_Memory_Pinning_固定内存]]`)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、2 篇 Concept 概念页挂载至 `wiki/index.md`。

## [2026-08-03] ingest | Clippings -> raw Batch 任务 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/` 下 2 篇文章进行阅读与语法净化，转义行内伪 Tag 与非 Obsidian 伪链接，确保 Markdown 图谱兼容。
- **完成 2 篇文章 Ingest 闭环与归档移动 (Clippings -> raw/articles/)**：
  - `Clippings/DailyDoseOfDS/2025-01-31_7-Uses-of-Underscore-in-Python_194be0.md` -> `raw/articles/2025-01-31_7-Uses-of-Underscore-in-Python_194be0.md` -> `wiki/sources/2025-01-31_7-Uses-of-Underscore-in-Python_194be0.md`（因属语言基础内容，未创建对应概念页）
  - `Clippings/DailyDoseOfDS/2025-02-03_4-ways-to-test-ML-models-in-production_194cd4.md` -> `raw/articles/2025-02-03_4-ways-to-test-ML-models-in-production_194cd4.md` -> `wiki/sources/2025-02-03_4-ways-to-test-ML-models-in-production_194cd4.md` (+ 新建 `机器学习模型生产环境测试`)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、1 篇 Concept 概念页全量挂载至 `wiki/index.md`。

## [2026-07-22] lint/prune | 批复审批降级清理 30 篇低频/易过期概念 (含 Veo3 提示词等)，完成 22 处双链降级还原，剔除 Index 索引 30 行

## [2026-07-22] ingest | Clippings -> raw Batch 4 任务 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/` 下 2 篇文章进行阅读与语法净化，转义伪 Tag 与伪链接，确保 Markdown 图谱兼容。
- **完成 2 篇文章 Ingest 闭环与归档移动 (Clippings -> raw/articles/)**：
  - `Clippings/代码强化学习的双刃剑：前沿模型为何集体走向作弊.md` -> `raw/articles/代码强化学习的双刃剑：前沿模型为何集体走向作弊.md` -> `wiki/sources/代码强化学习的双刃剑_前沿模型为何集体走向作弊.md` (+ 新建 `[[概念_代码强化学习]]`、`[[概念_Verifiable_Reward_可验证奖励机制]]`、`[[概念_Hardened_Sandbox_强化隔离沙盒]]`、`[[概念_Inoculation_Prompting_接种提示词]]`、`[[实体_鸭哥]]`、`[[实体_METR]]`、`[[实体_Cursor]]`、`[[实体_SWE-bench_Pro]]`、`[[实体_GLM-5.2]]`、`[[实体_GPT-5.6]]`、`[[实体_AI2_Tmax]]`；更新 `[[概念_Reward_Hacking_奖励攻陷与作弊]]`)
  - `Clippings/如何系统评价一个 Agent Skill？.md` -> `raw/articles/如何系统评价一个 Agent Skill？.md` -> `wiki/sources/如何系统评价一个_Agent_Skill.md` (+ 新建 `[[概念_Agent_Skill系统化评价框架]]`、`[[概念_Skill增量收益评估]]`、`[[概念_Skill误触发与漏触发评价]]`、`[[实体_Coggle]]`；更新 `[[概念_Agent完整轨迹评估]]`)
- **全量同步索引**：将新建/更新的 2 篇 Source 摘要页、7 篇 Concept 概念页、8 篇 Entity 实体页全量挂载至 `wiki/index.md`。

## [2026-07-22] ingest | Clippings -> raw Batch 3 任务 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：完成对 `Clippings/` 下 2 篇文章（XGBoost+SHAP 与 Identity/Ego 探讨）的语法净化，转义伪 Tag 与伪链接。
- **完成 2 篇文章 Ingest 闭环与归档移动 (Clippings -> raw/articles/)**：
  - `Clippings/XGBoost + SHAP 一键生成 10 张出版级模型解释图.md` -> `raw/articles/XGBoost + SHAP 一键生成 10 张出版级模型解释图.md` -> `wiki/sources/XGBoost_SHAP一键生成10张出版级模型解释图.md` (+ 新建 `[[概念_SHAP模型可解释性]]`、`[[实体_XGBoost]]`、`[[实体_SHAP]]`、`[[实体_Matplotlib]]`)
  - `Clippings/不用 title，你怎么介绍自己？.md` -> `raw/articles/不用 title，你怎么介绍自己？.md` -> `wiki/sources/不用title你怎么介绍自己.md` (+ 新建 `[[概念_身份认同与自我Ego]]`、`[[概念_有限与无限的游戏]]`、`[[实体_陆甲彬_Jiabin_Lu]]`、`[[实体_伊凡·伊里奇之死]]`、`[[实体_托尔斯泰]]`、`[[实体_詹姆斯·卡斯_James_Carse]]`、`[[实体_史蒂夫·乔布斯]]`)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、3 篇 Concept 概念页、8 篇 Entity 实体页全量挂载至 `wiki/index.md`。

## [2026-07-22] ingest | Clippings -> raw Batch 2 任务 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：对 `Clippings/` 下 2 篇文章进行阅读与语法净化，转义行内伪 Tag 与非 Obsidian 伪链接，确保 Markdown 图谱兼容。
- **完成 2 篇文章 Ingest 闭环与归档移动 (Clippings -> raw/articles/)**：
  - `Clippings/OpenAI前VP Lilian Weng 新长文：AI 自自我改进的近路，不是改权重.md` -> `raw/articles/OpenAI前VP Lilian Weng 新长文：AI 自我改进的近路，不是改权重.md` -> `wiki/sources/OpenAI前VP_Lilian_Weng_AI自我改进的近路不是改权重.md` (+ 新建 `[[概念_Harness_Engineering_宿主编排工程]]`、`[[概念_RSI递归自我改进]]`、`[[概念_Harness优化阶梯]]`、`[[概念_Self_Harness_自主进化宿主系统]]`、`[[实体_Thinking_Machines_Lab]]`、`[[实体_Codex]]`；更新 `[[实体_翁荔_Lilian_Weng]]`)
  - `Clippings/Vault死链治理与单向推导架构维护复盘.md` -> `raw/articles/Vault死链治理与单向推导架构维护复盘.md` -> `wiki/sources/Vault死链治理与单向推导架构维护复盘.md` (+ 新建 `[[概念_假性死链鉴别]]`、`[[概念_级联清理安全边界]]`、`[[概念_单向推导数据管线]]`、`[[实体_Hugo_Yang]]`、`[[实体_vault_lint]]`；更新 `[[概念_Ingest入库闭环]]`)
- **全量同步索引**：将新建/更新的 2 篇 Source 摘要页、7 篇 Concept 概念页、5 篇 Entity 实体页全量挂载至 `wiki/index.md`。


## [2026-07-22] ingest | Clippings -> raw 2 篇新文章 Ingest 入库与归档 (+ affected pages)
- **深度阅读与语法净化**：完成对 `Clippings/` 下 2 篇文章的全面阅读与语法净化（处理 frontmatter 格式与非 Obsidian 链接格式）。
- **完成 2 篇文章 Ingest 闭环与归档移动 (Clippings -> raw)**：
  - `Clippings/2026 程序员必读的向量数据库原理与选型指南 1.md` -> `raw/articles/2026 程序员必读的向量数据库原理与选型指南 1.md` -> `wiki/sources/2026程序员必读的向量数据库原理与选型指南.md` (+ 新建 `[[概念_标量过滤]]`、`[[概念_DiskANN_磁盘图向量索引]]`、`[[概念_IVF_倒排索引]]`、`[[实体_Milvus]]`、`[[实体_pgvector]]`、`[[实体_Redis]]`、`[[实体_Chroma]]`、`[[实体_Pinecone]]`、`[[实体_Weaviate]]`；更新 `[[概念_向量数据库]]`、`[[实体_Qdrant]]`、`[[实体_Elasticsearch]]`)
  - `Clippings/Karpathy发了一条推文2000万人看了，我照着他的方法搭了个知识库.md` -> `raw/articles/Karpathy发了一条推文2000万人看了，我照着他的方法搭了个知识库.md` -> `wiki/sources/Karpathy推文引发的LLM_Wiki知识库搭建实践.md` (+ 新建 `[[概念_Memex_个人机电知识扩展系统]]`、`[[概念_卡片盒笔记法]]`、`[[概念_Ingest入库闭环]]`、`[[实体_Vannevar_Bush]]`、`[[实体_Niklas_Luhmann]]`、`[[实体_qmd]]`；更新 `[[概念_LLM_Wiki范式]]`、`[[实体_Andrej_Karpathy]]`)
- **全量同步索引**：将新建的 2 篇 Source 摘要页、6 篇 Concept 概念页、9 篇 Entity 实体页全量挂载至 `wiki/index.md`。

## [2026-07-08] chore/restructure-raw | 智能分类重构 raw/ 目录结构
- **目录分类**：在 `raw/` 下创建子目录 `articles/`、`papers/`、`transcripts/`、`playbooks/`、`insights/`，并将根目录下的 163 篇物理文献智能分流：
  - `raw/articles/`: 130 篇
  - `raw/playbooks/`: 22 篇
  - `raw/insights/`: 11 篇
- **级联更新**：自动检索并更新了全库 164 个包含 `raw/` 路径引用的 markdown 文件的 YAML sources 字段及正文链接，确保图谱未发生断链。

## [2026-07-06] lint/fix-all | 全量修复 238 篇末端产物 Frontmatter 越级直连 Raw 与 3 处总索引死链
- **架构越级治理**：全面遵循《AGENTS.md》单向推导纪律（`raw -> sources -> entities/concepts`），针对 `wiki/entities/` 与 `wiki/concepts/` 下 238 篇末端产物的 YAML Frontmatter `sources:` 字段执行冗余清理，精准移除所有越级直连 `raw/` 与 `Clippings/` 的路径，确保末端产物 100% 仅依托于 `wiki/sources/` 一级结构化摘要。
- **孤立源格式修复**：为 `wiki/concepts/概念_知识整合.md` 修复上游来源声明，将其 Frontmatter `sources` 正确指向 `wiki/sources/关于Nano_Banana的一些浅思.md`。
- **总索引死链清除**：自 `wiki/index.md` 中彻底移除 3 处指向已删历史文档的遗留死链（`[[迪拜华人开车完全指南]]`、`[[后训练认知_SFT_vs_RL_记忆与遗忘机制]]`、`[[MiniMax_vs_Kimi_注意力路线之争]]`），实现总索引与物理磁盘 100% 对齐。


## [2026-07-06] lint/clean-concepts | 针对 wiki/concepts/ 进行上游来源独立分析与深度清理 (+ index update)
- **独立分析与接骨修护**：对 `wiki/concepts/` 下全部 340 个概念页面进行了显式与反向隐式上游来源追踪（`raw/` 与 `wiki/sources/`），为 290 个具备真实有效上游来源但 Frontmatter `sources:` 字段缺失或不全的概念页面完成了“接骨修护”与自动化回填。
- **无源孤立虚假生成清理**：识别并物理删除 29 个既无显式来源指向、全库正文亦无任何提及引用的无上游来源虚假/孤立概念文件（包括 `概念_A2A协议.md`、`概念_AI企业数字人管理模式.md`、`概念_Coding驱动Agent.md`、`概念_LLM三大演进支柱_效率推理智能体.md`、`概念_RAG四大基础范式.md` 等）。
- **总索引联动同步**：同步自 `wiki/index.md` 中精准移除被删概念对应的 29 行索引条目，确保总索引与物理文件 100% 对应。

## [2026-07-06] lint/prune | 针对 wiki/entities/ 进行上游来源独立分析与深度清理 (+ index update)
- **接骨修护（回填上游来源）**：深度审查全库 124 篇实体页面，对其中 115 篇具备隐式来源或反向关联（在 Source/Raw 中被引用或提及）的实体，完成了 YAML Frontmatter `sources:` 字段的精准回填与自动修护。
- **无源孤立/虚假生成清理**：识别并物理移除了 9 篇既无显式来源指向、且全库零提及/零引用的无源虚假生成实体文档：`实体_ChatDev.md`、`实体_DLLM2Rec.md`、`实体_FLD-5B数据集.md`、`实体_MemGPT.md`、`实体_MetaGPT.md`、`实体_RLMRec.md`、`实体_Veo_3.md`、`实体_蒋林泉.md`、`实体_蚂蚁集团NextEvo.md`。
- **总索引联动同步**：自动自 `wiki/index.md` 中同步剔除被删除的 9 个实体条目（共移除 9 行记录），确保图谱底座与总索引 100% 对齐。

## [2026-07-06] lint/prune | 按照「0次孤立清理 + 1次保留观察」策略，精准移除 25 篇无入链孤立实体页 (+ index update)
- **孤立实体清理**：在全库跨层级（sources/concepts/entities）入链度审计的基础上，精准识别并移除了 25 篇入度为 0（毫无外部入链引用）的孤立实体文档（包含 `实体_AutoGPT.md`、`实体_AutoGen.md`、`实体_Cline.md`、`实体_阿里云.md` 等），彻底清除了图谱中的冷门死区与外围孤点。
- **稳健保留观察**：对 35 篇引用次数为 1 次的实体（如 `实体_DeepMind.md`、`实体_DiT.md` 等）予以完整保留，确保知识库的生长弹性与潜力。
- **总索引联动同步**：自动在 [wiki/index.md](file:///Users/ZHao/WorkSpace/knowledge-bank/wiki/index.md) 中同步剔除已删除的 25 个实体条目，确保总索引与物理目录 100% 对准。
- **Tag 体系决策**：经讨论决议，继续全面保留 `entities` 与 `concepts` 的 Tag 字段，以维持跨文件夹的非图谱横向聚类查询与管理能力。

## [2026-07-06] lint & refactor | 全量 Frontmatter 规范化清洗与内容补齐（涵盖 sources/entities/concepts 共 652 篇）
- **彻底解决历史遗留无 YAML 格式问题**：对 `wiki/concepts/` 目录下 117 篇历史遗留非 YAML 页面（采用 `> tags: ...` 等 Blockquote 元数据格式）进行深度解析与结构重构，100% 转换为合规标准的 YAML Frontmatter。
- **修复 YAML 语法解析异常**：修复 `wiki/entities/实体_LLaVA.md` 因引号与块映射冲突导致 YAML 解析失败的问题，确保全库 652 篇页面 YAML 解析错误率为 0%。
- **全量补齐核心字段（内容齐全）**：
  - **`summary` 核心摘要补齐**：自动从文档正文实质内容中精准提炼一句话核心贡献，补齐了 73 篇实体页与 254 篇概念页中缺失的 `summary` 字段。
  - **`tags` 标准体系归类**：为 1 篇实体页与 21 篇概念页补齐了缺失的标签，按照层级分类规则（如 RAG/LLM/DeepLearning/Life/创业）进行标准注入；并严格确保全库所有页面的 `tags` 字段均统一格式化为 YAML 数组（List of Strings）。
  - **`type` 与日期溯源**：为所有文档精准校验 `type`（source/entity/concept），补齐缺失的 `created` 与 `updated` 标准日期字段（`YYYY-MM-DD`）。
- **字段清洁与减负**：全库移除了 40 篇页面中冗余的非标准 `title` 字段（Markdown 规范以正文 `# 标题` 为准）；对 `sources` 字段统一执行数组化清理，彻底实现字段一致、内容齐全、合规率为 100%。

## [2026-07-06] ingest & lint | sources/ 与 raw/ 1对1一致性对齐闭环 (+ affected pages)
- **处理重复映射与冗余摘要**：
  - 修复 `wiki/sources/RAG基础_索引检索生成.md` 与 `wiki/sources/PyTorch训练代码模板.md` 中的 `sources:` 字段及物理文献链接错位问题。
  - 移除 2 篇由错位引起的冗余短摘要页（`RAG从入门到精通系列1_基础RAG.md`、`PyTorch标准深度学习训练代码模板.md`）及对应的总索引条目。
- **孤立文献 Ingest 补齐闭环 (raw/ -> wiki/sources/)**：
  - `raw/articles/How we built our multi-agent research system.md` -> `wiki/sources/Anthropic多智能体研究系统构建.md` (+ 关联 `[[概念_Orchestrator_Worker_编排工模式]]` 等，修复历史死链)
  - `raw/articles/LLM output eval in RL.md` -> `wiki/sources/GPT5通用验证器与RL探索.md` (+ 新建 `[[概念_Reward_Hacking_奖励攻陷与作弊]]`、`[[实体_OpenAI]]`、`[[实体_DeepMind]]`)
  - `raw/articles/[LLM]大模型显存计算公式与优化 - 知乎.md` -> `wiki/sources/大模型显存计算公式与优化.md` (+ 新建 `[[实体_NVIDIA]]`，关联并收敛至 `[[概念_激活值重计算]]`)
- **全量同步索引**：将本次入库和新建的 3 篇 Source 摘要页、1 篇 Concept 概念页与 3 篇 Entity 实体页完整挂载至 `wiki/index.md`，实现 `sources/` 与 `raw/` 各 163 篇的 100% 1对1精准映射。

## 2026-07-06 ingest | Clippings -> raw 3 篇新文章入库与归档规范升级 (+ affected pages)
- **深度阅读与原始净化**：完成对 `Clippings/` 下 3 篇新收藏文章的深度提取与语法净化检查（0 处伪标签/幽灵链接）。
- **完成 3 篇文章 Ingest 闭环与归档移动 (Clippings -> raw)**：
  - `Clippings/Claude Code + Obsidian + 飞书，我搭了一套会自己长大的知识库.md` -> `raw/articles/Claude Code + Obsidian + 飞书，我搭了一套会自己长大的知识库.md` -> `wiki/sources/Claude Code与Obsidian飞书知识库搭建实践.md` (+ 新建 `[[概念_LLM_Wiki范式]]`、`[[实体_Claude_Code]]`、`[[实体_Obsidian]]`)
  - `Clippings/LLM Agent 的记忆进化路径研究综述.md` -> `raw/articles/LLM Agent 的记忆进化路径研究综述.md` -> `wiki/sources/LLM Agent记忆进化路径三阶段研究综述.md` (+ 新建 `[[概念_Agent三段式记忆演进]]`；补充更新 `[[概念_AI_Agent记忆策略]]`)
  - `Clippings/我们如何利用 DSPy 将 AI 评估转化为 Dash Chat 的更优回复.md` -> `raw/articles/我们如何利用 DSPy 将 AI 评估转化为 Dash Chat 的更优回复.md` -> `wiki/sources/Dropbox基于DSPy优化Dash Chat评估与提示词.md` (+ 新建 `[[概念_Agent完整轨迹评估]]`、`[[概念_Agent系统自动优化闭环]]`、`[[实体_DSPy]]`；补充更新 `[[概念_LLM应用评估体系]]`)
- **剪藏归档与规范沉淀**：完成 Ingest 后将 3 篇原始剪藏文章自 `Clippings/` 移动至 `raw/` 永久归档，同步更新 3 篇 Source 摘要页中 `sources` 字段与文末物理文献插链为 `raw/xxx.md`。同时在 `AGENTS.md` 1.1 章节与 4.1 章节中正式记录了**「完成 Ingest 后须将文章从 Clippings 移动至 raw 归档」**的标准操作规范（确认各操作手册等已统一合并至 `AGENTS.md`）。
- **全量同步索引与图谱互联**：同步将 3 篇 Source 摘要页、7 篇 Concept 概念页、6 篇 Entity 实体页精准挂载至 `wiki/index.md` 对应分类区，确保死链率为 0%。

## 2026-07-02 ingest | 恢复 64f7758 遗漏文章入库与 Tag 净化
- **删除处理**：根据用户指令删除 `Clippings/Mac 外接 2k 显示器攻略.md`。
- **正文 Tag 净化**：深度转义 `raw/*.md` 正文中未加反斜杠转义的行内 `#xxx` 伪标签（共处理 207 篇、转义 5900 处伪标签），彻底解决合并至 raw 后正文注释/十六进制颜色码引发的全局 Tag 污染。
- **完成 4 篇待入库文章 Ingest 闭环**：
  - `raw/articles/Agent Loop使用语义早停比max_iterations硬截断节省38% Token 且质量不降.md` -> `wiki/sources/Agent Loop使用语义早停比max_iterations硬截断节省38% Token 且质量不降.md` (+ 补充更新 `[[概念_Early_Stopping_早停机制]]`)
  - `raw/articles/Anthropic x ClaudeCode 官方插件：AI Agent 的领域知识插件——鸟窝.md` -> `wiki/sources/Anthropic x ClaudeCode 官方插件：AI Agent 的领域知识插件——鸟窝.md` (+ 关联 `[[概念_私域知识工程]]`、`[[概念_上下文工程]]`)
  - `raw/articles/从提示员到系统架构师：Loop Engineering 的范式跃迁.md` -> `wiki/sources/从提示员到系统架构师：Loop Engineering 的范式跃迁.md` (+ 补充更新 `[[概念_上下文工程]]` 演进阶梯)
  - `raw/articles/实测腾讯开源的 BrowserSkill：让 AI 直接用你登录好的浏览器.md` -> `wiki/sources/实测腾讯开源的 BrowserSkill：让 AI 直接用你登录好的浏览器.md` (+ 关联 `[[概念_智能体能力金字塔]]`)
- **索引更新**：同步更新 `wiki/index.md`，追加以上 4 篇 Ingest 文章索引。

## 2026-07-02 refactor & verify | 架构升级与 Cubox 批注/全文大整合 (迁移至 raw/)
- **结构升级**：正式废除 `inbox/` 概念与目录；确认 `raw/` 和 `Clippings/` 为第一层原始数据核心目录。
- **合并执行**：智能配对并合并原 `Cubox/` (196 篇卡片批注) 与 `tmp/...205全文/` (长文全文)，统一无缝合并入 `raw/` 目录（实测 `raw/` 共 212 篇笔记）。清理废弃旧目录 `Cubox/` 与 `tmp/...205全文/`。
- **关联修复**：全量修正 191 篇 [wiki/sources](file:///Users/ZHao/WorkSpace/knowledge-bank/wiki/sources) 摘要页中的 `sources:` 引用至 `raw/xxx.md`。
- **独立的 QA 子智能体验收**：
  - **目录审计**：🟢 PASS (旧目录已清除，新库规模合理达标)
  - **YAML 语法**：🟢 PASS (212/212 篇解析成功，0 ParserError)
  - **死链率审计**：🟢 PASS (191 次锚定引用全部命中，死链率 **0.00%**)
  - **正文完整性**：🟢 PASS (抽检及全量覆盖 YAML 元数据 + 摘要批注 + 📖 正文全文)

## 2026-06-30 verify | Phase 5+6 验收（Skill+AIGC+创业+Life）
- 结论：**PASS（bug 已修复）**，详见 `wiki/verify-phase5_6.md`
- 修复 7 个真实死链（路径前缀×5 + 命名不匹配×2）
- 75 个 forward-reference（正常，未来可补建）
- 内容抽查 2 篇：Superhuman PMF / KK旅行经验 均 ✓ 真实
- fail.md：1 条合理记录
## 2026-06-30 ingest | Phase 6 Batch 5：Life×5 + 创业×1（旅行/驾驶/投资/驱蚊/智能家居/独立开发）

- 本批次 6 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/
- **高亮检查**：6 篇对应 Cubox 文件均无 Annotations 高亮区块（仅含标准 frontmatter + 摘要 + Read 链接），故本批次无 `[重点/高亮]` 标注
- 来源页（sources/）新建 6 个（全部 confidence: high）：
  - `50年旅行经验之谈_Kevin_Kelly.md` — KK 53 年旅行经验，两种模式 + Laser-Back + 大量 tips（Life）
  - `迪拜华人开车完全指南.md` — 八节：寸步难行/贴车/大转盘/Speed Bump/Waze/罚款/燃油车市/中国汽车（Life）
  - `初入投资容易犯的错误.md` — laike9m：三大错误 + 除以十/试错/固定模式三步框架（Life）
  - `什么是真正有效的驱蚊产品.md` — 少数派：四成分 + 浓度规律 + 安全性 + 中国市场（Life）
  - `中枢与网关使用指南.md` — 米家：网关/中枢系统/主备中枢/从网关/盲网关（Life）
  - `AI时代如何做独立开发.md` — 艾逗笔：五感悟 + 出海 SOP/SEO/Wrapper + 四 all in 方向（创业）
- 概念页（concepts/）新建 11 个：
  - `概念_Laser-Back旅行法.md`、`概念_旅行的投入与体验模式.md`（Life）
  - `概念_Roundabout路权规则.md`、`概念_迪拜驾驶文化.md`（Life）
  - `概念_投资反馈机制.md`、`概念_投资风格确立.md`（Life）
  - `概念_驱蚊有效成分.md`、`概念_DEET避蚊胺.md`（Life）
  - `概念_智能家居中枢与网关.md`（Life）
  - `概念_AI独立开发方法论.md`（创业）
- 实体页（entities/）新建 5 个：
  - `实体_Kevin_Kelly.md`、`实体_Waze.md`、`实体_捷途Jetour.md`（Life）
  - `实体_艾逗笔_idoubi.md`、`实体_MCP_so.md`（创业）
- 复用既有页：`概念_PMF引擎`、`概念_MCP协议` 已存在（独立开发文中提及），通过 wikilink 引用，未新建
- 已更新 wiki/index.md（Sources 6 条 + Concepts Life/创业两个新分组 + Entities Life/创业两个新分组）
- 全部内容基于全文，未使用模型自身知识补全；6 篇全文均有实质内容且超 500 字符，无跳过

## 2026-06-30 ingest | Phase 6 Batch 4：创业×4（RIDE/PMF/Bundle/AI初创真相）

- 本批次 4 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）新建 4 个：
  - `阿里云大模型落地RIDE方法论与RaaS实践.md` (high) — 蒋林泉 RIDE 四步 + RaaS + 翻译/Agent 两模式 + 数字人管理（Cubox 无高亮）
  - `Superhuman_PMF引擎方法论.md` (high) — Rahul Vohra PMF 引擎四步法，22%→58%（Cubox 无高亮）
  - `Bundle_Unbundle视角看AI时代机会.md` (high) — Grammarly 案例 + Shishir Bundle 理论 + 集装箱历史类比（Cubox 高亮 1 处：最佳 bundle 策略"刚需错开非刚需重叠"，已标重点）
  - `100家顶尖AI初创公司的7个真相.md` (high) — Leonis AI 100 七大洞察（Cubox 高亮 3 处：层级压缩/销售后置/技术型创始人数据，已标重点）
- 概念页（concepts/）新建 11 个：
  - `概念_RIDE方法论.md` — Reorganize/Identify/Define/Execute 大模型 E2E 落地四步法
  - `概念_RaaS结果即服务.md` — 红杉 RaaS，只交付工具不够必须产生业务结果
  - `概念_AI企业数字人管理模式.md` — 数字人作为正式员工管理：汇报业务/AI工号/双达标上岗
  - `概念_PMF引擎.md` — Superhuman 四步法：精准细分/分析反馈/路线图/重复
  - `概念_Sean_Ellis_PMF指标.md` — "非常失望"比例 40% 门槛，PMF 领先指标
  - `概念_Bundle理论.md` — Shishir：三种用户/MCC/刚需错开非刚需重叠/2x2
  - `概念_Unbundle_Rebundle规律.md` — unbundle 切入/rebundle 捕获/集装箱→AI 类比
  - `概念_AI初创高人效模式.md` — 极简团队人均百万美元 ARR，轻人力重算力数据
  - `概念_倒漏斗GTM模式.md` — PLG 先行验证，销售后置正式化已存在需求
  - `概念_AI市场阈值解锁.md` — 模型突破关键阈值才解锁新品类，把握时机与执行同等重要
  - `概念_研究型创始人崛起.md` — 86%技术创始人，研究型创始人预判能力突破
- 实体页（entities/）新建 7 个：
  - `实体_蒋林泉.md` — 阿里云 CIO，RIDE 方法论提出者
  - `实体_阿里云.md` — 阿里巴巴公共云服务商，企业大模型落地主体
  - `实体_Superhuman.md` — AI 邮件客户端，ARR 3500 万美元，被 Grammarly 收购
  - `实体_Rahul_Vohra.md` — Superhuman 创始人，PMF 引擎提出者
  - `实体_Grammarly.md` — 嵌入式 AI 写作工具，年收入超 7 亿美金
  - `实体_Shishir_Mehrotra.md` — Coda 创始人/新 Superhuman CEO，Bundle 理论
  - `实体_Leonis_Capital.md` — 华人早期 AI 风投，The Leonis AI 100 报告
- 已更新 wiki/index.md（Sources + Concepts + Entities 三处追加）
- 已更新概念页 概念_AI创业Scaling_Law.md 无需更新（无交叉内容）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（4 篇全文均有实质内容，均超 500 字符）

## 2026-06-30 ingest | Phase 6 Batch 3：创业×1 新建 + 已存在×4 跳过（5篇批次）

- 本批次 5 篇文章检查结果：
  - 文章 1「Nano-Banana Pro 论文绘图最全教程发布」：**已在 Phase 6 Batch 2 完整处理**（source+概念+实体+index 齐全），跳过
  - 文章 2「关于 Nano Banana 的一些浅思」：**已在 Phase 6 Batch 2 完整处理**，跳过
  - 文章 3「淘宝直播数字人：TTS语音合成技术」：**已在 Phase 6 Batch 2 完整处理**，跳过
  - 文章 4「7天验证产品思路、10小时找到基础共识：来自谷歌的"Foundation Sprint"完全指南」：**新建**
  - 文章 5「Jina AI创业复盘：AI团队的Scaling Law是什么」：**已在 Batch 9 完整处理**，跳过
- 新建来源页（sources/）1 个：
  - `Foundation_Sprint产品验证完全指南.md` (high) — Jake Knapp 的 Foundation Sprint：10 小时三阶段（基础/差异化/推进方法）+ 创始假设句式 + Latchet 案例三次 Design Sprint 迭代验证 + AI 时代先思考再行动
- 新建概念页（concepts/）5 个：
  - `概念_Foundation_Sprint.md` — 超早期项目约 10 小时战略奠基流程：三大阶段 + 创始假设产出
  - `概念_Design_Sprint.md` — 五天标准化产品验证冲刺：Map/Sketch/Decide/Prototype/Test + Scorecard 计分卡
  - `概念_差异化2x2分析.md` — 经典+自定义差异化因素、2x2 图右上角独占、项目原则迷你宣言
  - `概念_Magic_Lenses魔术镜头.md` — 五种专家视角评估执行路径 + 可自定义镜头
  - `概念_先思考再行动.md` — AI 时代快是陷阱/AI 致平庸/战略思考不可外包 + Bob Baxley "原始标记"
- 新建实体页（entities/）2 个：
  - `实体_Jake_Knapp.md` — Design Sprint 创造者，前 GV 设计合伙人，Character Capital 联创
  - `实体_Character_Capital.md` — Jake Knapp 与 John Zeratsky 创立的风投，专注 0 阶段项目
- 已更新 wiki/index.md（Sources 追加 1 条，Concepts 新增 创业 Phase 6 Batch 3 专区 5 条，Entities 追加 2 条）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：4 篇（均已在此前批次完整处理，非失败）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox 文件均为 stub（无 Annotations 高亮）
- 注：此批次源文件已有前次 ingest 遗留的孤儿页面（不在 index，链接不合规范），本批次统一覆盖更新为规范格式并完整注册
- 来源页（sources/）新建/更新 5 个：
  - `Nano-Banana_Pro论文绘图教程.md` (high) — 三步工作流（Architect→Renderer→Editor）；VISUAL SCHEMA 五布局原型；禁用于实验数据图表；进阶技巧（参考图风格迁移/HEX控色/去水印/Illustrator矢量化）
  - `关于Nano_Banana的一些浅思.md` (high) — Gemini 2.5 Flash Image 能力概览/六大生成+四大编辑模板/Vibe Coding 三阶段；Gemini+GPT-5 人机协作哲学对话完整摘要
  - `超详细提示词教程_玩转Wan2.2.md` (high) — 通义万相 2.2 文生视频三套公式 + 九大维度完整美学词典（光源9/光线8/时间5/景别5/构图5/焦段4/运镜7/风格4/特效2）
  - `淘宝直播数字人_TTS语音合成技术.md` (high) — 三环节数据管线（信号处理/语音理解/说话人聚类）；V1→V4 四代模型演进；CosyVoice2+vLLM V4 相似度 0.9284
  - `RLMRec_港大百度LLM推荐算法.md` (high) — 互信息最大化理论框架；Item-to-User CoT 画像生成；RLMRec-Con/Gen 对齐；模型无关即插即用；落地百度搜索业务
- 概念页（concepts/）新建 11 个：
  - Nano_Banana_Pro论文绘图工作流、Nano_Banana图像生成提示词、人与大模型协作、Vibe_Coding三阶段（AIGC）
  - 文生视频提示词公式、视频美学控制词典（AIGC）
  - 直播TTS数据处理管线、TTS两阶段架构、韵律情感拟人化TTS（TTS）
  - 互信息最大化去噪表征、LLM用户商品画像生成（Recommendation）
- 实体页（entities/）新建 5 个：Nano_Banana_Pro、通义万相Wan2.2（AIGC）；CosyVoice（TTS）；RLMRec、港大数据智能实验室（Recommendation）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容，最短约 2500 字）

## 2026-06-30 ingest | Phase 6 Batch 1：AIGC（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox metadata 参考对应文件（均为 stub，无 Annotations 高亮；重点段落依据正文加粗/结论性表述自行标注 [重点/高亮]）
- 新建来源页（sources/）5 个：
  - `Gemini的PPT生成技巧与模板提示词.md` (high) — 歸藏：Gemini APP PPT 生成（Canvas 模式/导出 PDF/谷歌幻灯片/pptx）+ 五套风格提示词（Bento Grid/极简中性/瑞士荧光绿/极简黑白）；最大问题页数固定约 13 页，建议当模板用
  - `How_to_prompt_Veo3_Replicate.md` (high) — Replicate 官方 Veo 3 指南：七要素/同提示词产出相似/角色一致性/音频/避免字幕/风格/自拍/竖屏/物理/4K 提升
  - `Google_Veo3账号获取与提示技巧全攻略.md` (high) — AI进修生（腾讯云）：免费获 Gemini Pro 账号方法 + Gemini/Flow 平台对比 + 端到端思维 + 提示技巧（大段翻译引用 Replicate 指南，两篇互为来源）；Veo3 不支持中文台词
  - `九大主流AI_PPT横测.md` (high) — 绛烨（卡尔的AI沃茨）：AI原生派（Gamma）vs 传统革新派（WPS AI）；最后一公里难题（二次编辑+格式兼容）；Manus/Genspark/Skywork/Flowith/z.ai/秘塔横测；AI+X 创业警示
  - `一套提示词实现封面自由.md` (high) — 歸藏：模块化封面提示词（四模块：角色/基本要求/风格/用户输入），公众号 3.35:1 + 小红书 3:4，纯 HTML+CSS+html2canvas，十套精选风格，DeepSeek V3 0324 可达 Claude 3.7 效果
- 新建概念页（concepts/）5 个：
  - `概念_Veo3视频提示词.md` — 七要素表 + Veo3 核心特性（同提示词产出相似/角色一致性/避免字幕/发音/风格切换）+ 自拍技巧
  - `概念_PPT生成提示词.md` — 代码方式可控性强/风格提示词可复用/当模板而非成品/三维度描述法
  - `概念_HTML代码方式生成视觉物料.md` — LLM 输出 HTML+CSS（+JS/html2canvas）渲染物料，优势与对前端能力依赖
  - `概念_AI_PPT工具路径.md` — 两条路径 + 两个最佳赋能点 + 通用 Agent 跨界局限
  - `概念_AI产品最后一公里.md` — 二次编辑 + 格式导出兼容两维度 + AI+X 创业警示
- 新建实体页（entities/）4 个：
  - `实体_Veo_3.md` (high) — Google 文本生成带音频视频模型
  - `实体_Gemini.md` (medium) — Google AI 助手（PPT/深度研究/搜索），仅工具层信息故 medium
  - `实体_Gamma.md` (medium) — AI 原生 PPT 工具先行者
  - `实体_Genspark.md` (medium) — 通用型超级智能体，PPT 为附属功能
- 追加 `实体_Manus.md`：补充 AIGC PPT 生成能力评价 + 出现文章引用
- index.md 已更新（Sources 追加 5 条，Concepts 新增 AIGC 专区 5 条，Entities 新增 AIGC 专区 4 条）
- 跳过：无（5 篇全文均 >500 字符，内容完整）
- 全部内容基于全文，未使用模型自身知识补全；Skywork 未单独建实体页（横测中仅一句话提及，信息不足）

## 2026-06-30 ingest | Phase 5 Batch 3（最后一批）：Skill/data-analysis + Skill/linux + Life（4篇，基于全文）

- 本批次 4 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）3 个：
  - `一行代码让matplotlib图表变高大上.md` (high) — 费弗里（程序员的那些事）：dufte 库三个 API（dufte.style/legend()/show_bar_values()）自动美化 matplotlib 图表；Cubox 无高亮（stub）
  - `600条Linux命令速查手册.md` (high) — 冰河（码小辫转载）：28 大类约 600 条 Linux 命令分场景速查；Cubox 无高亮（stub）
  - `现代打工人如何获得幸福.md` (high) — 评论尸、汐笺（少数派/虹线）：时间度量衡/幸福积分模型/天职/习得性快乐/逃离PUA五种思维，全文6万余字合理截取；Cubox 1处高亮已标注 [重点/高亮]
- 新建概念页（concepts/）4 个：
  - `概念_matplotlib样式美化.md` — dufte 设计哲学（去除多余轴线）、三个 API、局部主题设置方式
  - `概念_Linux命令分类速查.md` — 28 大功能分类完整目录（系统/文件/文本/磁盘/用户/网络/VIM/包管理等）
  - `概念_幸福积分模型.md` — 幸福=曲线下面积（积分）而非高度，时间度量衡，等周不等式，延迟满足的投资类比
  - `概念_天职Calling.md` — 三条筛选标准，天职≠钱多事少离家近，工作本身=娱乐（价格为负数），案例
  - `概念_习得性快乐.md` — A型（多巴胺驱动）vs B型（社会建构），被动习得→习得性不快乐，消费虚无主义困境
- 新建实体页（entities/）2 个：
  - `实体_dufte.md` — matplotlib 样式美化 Python 库，三个核心 API
  - `实体_评论尸.md` (medium) — 博客「虹线」创作者，《幸福的积分》作者
- index.md 已更新（Sources 追加 3 条，Concepts 新增 Skill/linux + Life 专区共 5 条，Entities 追加 2 条）
- 跳过：`数据可视化 - 你会颜色搭配嘛？`（全文<500字符，正文几乎全是图片，无可提取文字知识）→ 已追加 fail.md
- 全部内容基于全文，未使用模型自身知识补全

## 2026-06-30 ingest | Phase 5 Batch 2：Skill/data-analysis + LLM/training（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）4 个：
  - `自动探索性数据分析EDA_10个Python包.md` (high) — 数据STUDIO：10 个自动 EDA Python 包（D-Tale/Pandas-Profiling/Sweetviz/AutoViz/Dataprep/KLib/Dabl/SpeedML/DataTile/edaviz），推荐 Dataprep 最常用；Cubox 无高亮（stub）
  - `Pandas一行代码绘制25种美图.md` (high) — pythonic生物人/凹凸数据：DataFrame.plot/Series.plot 一行代码 25 种可视化，kind 参数 11 种图表类型；Cubox 无高亮（stub）
  - `超强图解Pandas操作大全.md` (high) — 网络：图解 Pandas 核心操作（sort_values/groupby/join/merge/pivot_table/melt/stack/set_index 等）；Cubox 无高亮（stub）
  - `图解Pandas常用操作_NumPy对比与进阶.md` (high) — Pandas Illustrated 翻译：四部分完整图解（NumPy 对比 7 大优势/Series+Index/DataFrame/MultiIndex），NaN 处理后大数组 Pandas 快 1.5x；Cubox 无高亮（stub）
- 新建概念页（concepts/）3 个：
  - `概念_自动EDA工具.md` — 10 个自动 EDA 包四类分类（报告/可视化/定制/ML集成）与选型建议
  - `概念_Pandas可视化.md` — DataFrame.plot/Series.plot API、kind 参数、pandas.plotting 高级可视化
  - `概念_Pandas核心操作图解.md` — 选择过滤/排序/分组聚合/连接合并/变形/索引管理 + NumPy 对比表
- 新建实体页（entities/）2 个：
  - `实体_Pandas.md` — Python 数据分析核心库，Series/DataFrame + groupby/merge/pivot/plot
  - `实体_Dataprep.md` — 开源 Python EDA 包，Pandas+Dask，自动 EDA 中速度最快
- index.md 已更新（Sources 追加 4 条，Concepts 新增 Skill/data-analysis 专区 3 条，Entities 追加 2 条）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：`SFT数据挑选方法 - 知乎`（已在 Phase 4 Batch 6 完整处理，source+概念+实体均存在于 index.md）

## 2026-06-30 ingest | Phase 5 Batch 1：Skill/python（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `FastAPI架构指南_项目模板与实战经验.md` (high) — brianobot/PyTorch研习社：生产级 FastAPI 项目结构 Routers/Schemas/Services 三层分离 + 安全中间件（slowapi/CORS/GZip/TrustedHost）+ Makefile；Cubox 无高亮（stub）
  - `Python并发_async_await与FastAPI.md` (high) — FastAPI 官方中文文档：async/await 协程，并发vs并行汉堡比喻，路径函数 def/async def 选择规则，基于 AnyIO/Starlette；Cubox 无高亮（stub）
  - `Docker化Flask_Django应用从pip切换到uv.md` (high) — Nick Janetakis：Docker 项目 pip→uv 实测 10x 提速，pyproject.toml+uv.lock，UV_COMPILE_BYTECODE/UV_PROJECT_ENVIRONMENT 配置；Cubox 无高亮（stub）
  - `加速Python循环的12种方法.md` (high) — Nirmalya Ghosh/Deephub：12 种 for 循环优化，map 970x/set 498x/filterfalse 131x/lru_cache 57x/numpy 28x；Cubox 2 处高亮已标注 [重点/高亮]
  - `五个鲜为人知的Python功能.md` (high) — PyTorch研习社：contextlib.suppress/setrecursionlimit/typing.Literal/__missing__/__subclasshook__ 五个进阶特性；Cubox 1 处高亮已标注 [重点/高亮]
- 新建概念页（concepts/）6 个：
  - `概念_FastAPI项目结构模式.md` — 三层分离（Routers/Schemas/Services）、核心模块职责、安全中间件配置
  - `概念_Python_async_await并发.md` — 协程定义、并发vs并行、FastAPI 中 def/async def 选择规则与底层机制
  - `概念_uv包管理器.md` — uv 核心特性、常用命令、Docker 实践要点
  - `概念_Python循环优化技巧.md` — 12 种方法速览表、关键原理归纳（函数调用开销/数据结构/C扩展/缓存/字符串）
  - `概念_Python函数式工具.md` — map/lru_cache/filterfalse/Generator 工具详解与设计哲学
  - `概念_Python进阶特性.md` — suppress/setrecursionlimit/Literal/__missing__/__subclasshook__ 五大特性汇总
- 新建实体页（entities/）2 个：
  - `实体_FastAPI.md` — Python 高性能 Web 框架，Starlette+Pydantic，原生 async/await，性能与 Go 不相上下
  - `实体_uv.md` — Astral 开发 Rust 编写 Python 包管理器，pip 替代品，10x 速度提升
- index.md 已更新（Sources 追加 5 条，Concepts 新增 Skill/python 专区 6 条，Entities 追加 2 条）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均超 500 字符，内容充实）

## 2026-06-29 verify | Phase 4 AI-Agent 集群验收
- 死链：严重 0 个，笔误类 2 个（概念_FlattenedRAG_StructuredRAG / 概念_DataOps），forward-ref 23 个
- 抽查 5 篇：全部 PASS（MCP遇上代码执行 / Anthropic多智能体研究系统构建 / 从第一性原理深度拆解_Claude_Agent_Skill_宝玉 / AI智能体8种Memory策略与技术实现 / 万字长文深入浅出教你优雅开发复杂AI_Agent）
- fail.md：0 条记录，格式正确
- 结论：**PASS**，详见 `wiki/verify-phase4.md`

## 2026-06-29 ingest | Phase 4 Batch 9：AI-Agent 综合 + AI-BI（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `AI_Agent与AI_Workflow的区别和深度解析.md` (high) — 今何夕/乾以墨：系统对比 Agent 自主决策 vs Workflow 预定义流程，四类 Agent 分类，Workflow 五步生命周期；Cubox 无高亮（stub）
  - `Agent系统开发经验.md` (high) — 周至（阿里云）：三种复杂性幻觉、三层复杂度（可运行/可复现/可进化）、LLM 放大效应数学模型、Level 0-4 认知演化、六种设计模式；Cubox 无高亮（stub）
  - `人工智能体AI_Agent开发与应用全面调研.md` (high) — 张长旺/旺知识（2023）：大脑/感知/行动三框架，8 大开源框架综述（AutoGPT/LangChain/AutoGen/MetaGPT/ChatDev 等），应用场景与挑战；Cubox 无高亮（stub）
  - `聊聊AI应用架构演进.md` (high) — 江丹阳（阿里云）：以《AI Engineering》为蓝本，七步演进路线（基础→RAG→Guardrails→路由→网关→缓存→Agent），推理性能 TTFT/TPOT/Prefill-Decode 分离；Cubox 无高亮（stub）
  - `企业落地NL2SQL_AI-ready_data与小模型.md` (high) — 矩阵起源（InfoQ）：AI-ready data 第一性原则，M-Schema+约束池，BM25→SIC 两级 Schema Linking，Qwen2.5-Coder 3B/7B LoRA，结构幻觉率 7.9%→1.3%；Cubox 无高亮（stub）
- 新建概念页（concepts/）8 个：
  - `概念_AI_Workflow与Agent对比.md` — 核心区别对比表、Workflow 工作生命周期、选型原则
  - `概念_AI_Agent四种类型.md` — 反应型/目标导向型/学习型/协作型，各类适用场景
  - `概念_Agent系统化工程.md` — 三层复杂度模型、系统化方法论、Level 0-4 认知路径
  - `概念_LLM不确定性放大.md` — 指数级放大数学模型（p^n），三类放大维度，工程应对策略
  - `概念_AI应用架构演进.md` — 七步演进路线图、各层关键技术、TTFT/TPOT/Prefill-Decode 分离
  - `概念_AI-ready_data.md` — NL2SQL 落地第一性问题：五类组成要素，无 AI-ready data 的三大失灵根因
  - `概念_M-Schema.md` — 增强 Schema 表示格式：vs 传统 Schema 对比，约束池自动注入，推理时字段映射
  - `概念_Schema_Linking.md` — BM25 粗排 + SIC 精排两级方案，工程要点，幻觉率 7.9%→1.3%
- 新建实体页（entities/）7 个：
  - `实体_AutoGPT.md` — 2023 年早期 Agent 代表，典型"能跑不可靠"案例
  - `实体_AutoGen.md` — 微软多 Agent 对话框架，支持 HITL
  - `实体_MetaGPT.md` — 软件公司角色多 Agent 框架，vs ChatDev 对比
  - `实体_ChatDev.md` — 清华/面壁虚拟软件公司，七种角色协作
  - `实体_LangSmith.md` — LangChain 可观测性平台，Agent 可复现性关键工具，局限性说明
  - `实体_Qwen2.5-Coder.md` — 阿里代码专用模型，NL2SQL LoRA 精调基座，EX +6.4%
  - `实体_矩阵起源.md` — MatrixOne HTAP + Matrix Intelligence，AI-ready data 基础设施
- index.md 已更新（Sources 追加 5 条，Concepts 新增 Batch 9 专区 8 条，Entities 追加 7 条）
- 全部内容基于全文，未使用模型自身知识补全

## 2026-06-29 ingest | Phase 4 Batch 8：AI-Agent/prompt-engineering + AI-BI（4篇，基于全文）

- 本批次 4 篇文章（第 5 篇 OpenAI_LLM应用最佳实践 已在 index.md 存在，跳过），全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`
- 新建来源页（sources/）4 个：
  - `用系统架构思维告别意大利面条式系统提示词.md` (high) — 灵变（阿里云）：以 Dia 浏览器系统提示词为案例，提出四层架构（核心定义/交互接口/内部处理/全局约束）取代扁平规则堆砌；Cubox 无高亮（stub）
  - `腾讯OlaChat_LLM智能数据分析平台实践.md` (high) — 谭云志（腾讯 PCG）：OlaChat 算法侧，FlattenedRAG/StructuredRAG 元数据检索 + Text2SQL 微调+Agent 方案；Cubox 有 2 处高亮已标注
  - `腾讯ABI工程架构探索与实践.md` (high) — 霍琦（腾讯 PCG）：OlaChat 工程架构侧，原子 Agent + DAG 编排 + 统一协议 + Text2DSL 中间层方案；Cubox 无高亮（stub）
  - `腾讯欧拉数据自治系统.md` (high) — 虎兴龙（腾讯）：欧拉数据治理平台，生产即治理耗散结构理念 + 资产工场/tMetric/数据发现三产品 + Headless BI；Cubox 无高亮（stub）
- 新建概念页（concepts/）5 个：
  - `概念_系统提示词四层架构.md` — 核心定义/交互接口/内部处理/全局约束四层，角色是最高仲裁者，输入输出分离，模块化维护
  - `概念_生产即治理.md` — 耗散结构理念：数据生产过程内置规范，对抗熵增，对比事后治理
  - `概念_FlattenedRAG与StructuredRAG.md` — 元数据检索两种方案：打平法（组合爆炸风险）vs 分层检索法（长尾场景更优）
  - `概念_HeadlessBI指标中台.md` — 前后端分离指标服务：统一指标库+API，三种物化加速策略选型
  - `概念_Text2DSL中间层方案.md` — NL→SQL→DSL→前端指令，引入中间层解决直接转换困难，关键是无损转换
  - `概念_DataOps数据工程化.md` — DevOps 应用于数据开发，四类代码化要素，Python+SQL 结合
- 新建实体页（entities/）2 个：
  - `实体_腾讯OlaChat.md` — 腾讯 PCG 智能数据分析平台，多任务对话+DAG编排+Text2SQL
  - `实体_腾讯欧拉平台.md` — 腾讯数据治理平台，三大子产品，生产即治理
- index.md 已更新（Sources 追加 4 条，Concepts 新增 AI-BI 专区共 5+1 条，Entities 追加 2 条）
- 跳过：`OpenAI_LLM应用最佳实践`（已存在于 index.md）
- 全部内容基于全文，未使用模型自身知识补全



- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `AI智能体8种Memory策略与技术实现.md` (high) — Datawhale 秋山墨客：8 种记忆策略原理+模拟代码（全量/滑动窗口/相关性过滤/摘要/向量DB/知识图谱/分层/类OS）；Cubox 无高亮（stub）
  - `Agent记忆模块前沿研究简述.md` (high) — 机器之心：LLM 记忆分类体系+翁荔框架+五类记忆形式+ChatGPT/Claude/Gemini实现+MemGPT/MemOS/MIRIX/G-Memory/M3-Agent前沿系统+五大挑战趋势；Cubox 无高亮（stub）
  - `OpenAI_构建AI智能体实用指南.md` (high) — 宝玉译 OpenAI 官方指南：三大基石（模型/工具/指令）/编排三模式（单一/主管/去中心化）/分层安全护栏/HITL升级触发器；Cubox 1处摘要高亮已标注
  - `阿里云服务领域Agent构建方法论.md` (high) — 阿里云飞樰：广义/狭义Agent定义之争+吴恩达光谱观/四大落地挑战/提示词调优方法/Workflow vs LLM自主规划选型原则/三代Workflow演化/Multi-Agent架构/领域数据集成三方法/调优路径图；Cubox 无高亮（stub）
  - `程序员的提示工程实战手册.md` (high) — 宝玉译 @addyosmani：10种技巧速查表/7条基础原则/调试/重构/功能实现三场景好坏提示对比示例/7种常见反模式及修复方法；Cubox 1处摘要高亮已标注
- 新建概念页（concepts/）3 个：
  - `概念_AI_Agent记忆策略.md` — 8 种策略速览表 + 翁荔五类记忆框架 + 前沿系统列表
  - `概念_Agent调优路径.md` — 阿里云实战四级调优路径：提示词→Workflow→Multi-Agent→模型训练，选型原则表
  - `概念_编程提示工程实战.md` — 10 种技巧+7 条原则+三场景策略+常见反模式汇总
- 新建实体页（entities/）1 个：
  - `实体_MemGPT.md` — Letta AI，OS 分页机制启发，专用记忆 LLM 架构，函数链多步检索
- index.md 已更新（Sources 追加 5 条，Concepts 新增 AI-Agent/memory 和 AI-Agent/prompt-engineering 专区共 3 条，Entities 追加 1 条）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均超 500 字符，内容充实）



- 本批次 4 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）4 个：
  - `DeepResearch的概念、核心挑战与进化路径.md` (high) — ully AI工程化：解读华为/利物浦/牛津综述（arxiv:2506.18096），DR Agent 定义/四大挑战/未来方向；Cubox 无高亮（stub）
  - `Tongyi DeepResearch的技术报告探秘.md` (high) — 罗智凌（浙大）/魔搭：三阶段训练流程/IterResearch 范式/WebFrontier 数据合成/六大研发问题；Cubox 1 处高亮已标注 [重点/高亮]
  - `一篇95页最新80种Deep Research系统全面综述.md` (high) — 浙大 PaperAgent：80+ 系统 4 维分类法，单体/流水线/多智能体/混合四种架构；Cubox 无高亮（stub）
  - `通义 DeepResearch：开源 AI 智能体的新纪元.md` (high) — 通义官方博客：完整技术全貌，Agentic CPT+SFT+RL，IterResearch+Research-Synthesis 框架；Cubox 2 处高亮已标注
- 新建概念页（concepts/）5 个：
  - `概念_Deep-Research-Agent定义与分类.md` — DR Agent 精确定义、与 RAG/Tool Use 的边界、规划策略三模式（Planning-Only/Intent-to-Planning/Unified）、4 维分类法
  - `概念_Deep-Research四大挑战.md` — 信息窄门/幻觉不可靠/线性效率瓶颈/评测错位，及对应未来方向
  - `概念_Deep-Research实现架构四类.md` — 单体/流水线/多智能体/混合架构对比表，代表系统与选型建议
  - `概念_IterResearch范式.md` — 精简工作空间+核心报告迭代重构，与 ReAct 对比，Research-Synthesis 并行框架，训练数据支撑
  - `概念_WebFrontier数据合成.md` — 种子-扩展-评估三步流程，知识图谱随机游走+原子操作难度建模，学术数据合成路线，优势与局限
- 新建实体页（entities/）1 个：
  - `实体_通义DeepResearch.md` — 阿里通义实验室，30B MoE，HLE 32.9，IterResearch+ReAct 双模式，高德/法睿落地
- index.md 已更新（Sources 追加 4 条，Concepts 新增 AI-Agent/deep-research 专区 5 条，Entities 追加 1 条）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（4 篇全文均有实质内容）



- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `六位一线AI工程师总结_大模型应用一年心得.md` (high) — 量子位：六位工程师一年实战心得，Prompt/RAG/微调/Agent/评估全链路，实习生测试/LLM裁判/古德哈特定律；Cubox 无高亮（stub）
  - `私域知识工程实战_让AI一次性写出高质量代码.md` (high) — 阿里云修染：三板斧解决 AI 编程信息不对称，代码解构 Prompt + 开发专家 Prompt + 文档自动维护 Prompt；Cubox 无高亮（stub）
  - `Claude_Agent_Skills_从第一性原理深入剖析.md` (high) — PaperAgent：Skills 元工具架构速览，SKILL.md 结构、Frontmatter 字段、四种技能模式；Cubox 无高亮（stub）
  - `Agentic_Design_Patterns_中文翻译版.md` (high) — Antonio Gulli 著作 GitHub 中文翻译项目：21种模式目录结构，CC BY-NC 4.0；Cubox 无高亮（stub）
  - `从第一性原理深度拆解_Claude_Agent_Skill_宝玉.md` (high) — Han Lee/宝玉译：源码级解构 Skills 双消息注入机制、isMeta 标志、contextModifier、渐进式披露、完整执行生命周期；Cubox 1 处高亮已标注
- 新建概念页（concepts/）4 个：
  - `概念_私域知识工程.md` — 三板斧：入职培训/知识驱动编程/自动维护，AI 编程信息不对称的根本解法
  - `概念_LLM应用评估体系.md` — 断言式单元测试/LLM裁判最佳实践/实习生测试/古德哈特定律/幻觉双层应对
  - `概念_Agent_Skills元工具架构.md` — Skill = 提示词模板+上下文注入+执行上下文修改，双消息 isMeta 机制，渐进式披露，四种模式
  - `概念_Agentic设计模式分类.md` — 21种 Agent 设计模式四大类全景（核心/高级/集成/生产）
- 新建实体页（entities/）2 个：
  - `实体_Antonio_Gulli.md` — 《Agentic Design Patterns》作者，Springer 出版，版税捐赠救助儿童会
  - `实体_Han_Lee.md` — AI 工程师，Claude Agent Skills 源码级深度解析文章作者，宝玉中译
- index.md 已更新（Sources 追加 6 条，Concepts 追加 4 条，Entities 追加 2 条）

## 2026-06-29 ingest | Phase 4 Batch 4：AI-Agent/coding（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `Agent工程能力思考记录.md` (high) — 大淘宝：LLM 时代核心业务资产重定义、多 Agent 协作机制（任务分配/协作/冲突解决）、MCP 工程补充（权限/接入/长列表优化）
  - `Anthropic再发Agent神文_像人类工程师一样思考解决长程任务难题.md` (high) — Anthropic：双 Agent 架构（初始化 Agent + 编码 Agent），功能列表/增量进展/端到端测试三支柱；Cubox 1 处高亮已标注
  - `万字长文深入浅出教你优雅开发复杂AI_Agent.md` (high) — 腾讯：Agent 三级进化/MCP vs A2A 协议全景/CoT+ReAct+Plan-and-Execute 框架/Eino+tRPC-A2A-Go Golang 生产实践；Cubox 无高亮（stub）
  - `从Copilot到通用Agent_阿里在AI_Coding上的应用和挑战.md` (high) — 阿里代码平台负责人：两年 Copilot 演进瓶颈、IDE Agent + Aone Agent 双产品架构、通用 Agent 工程/模型/战略挑战；Cubox 无高亮（stub）
  - `从代码生成到自主决策_Coding驱动的自我编程Agent.md` (high) — 阿里云：Coding 驱动（Py4j 泛化调用/FIM 格式）+ 仿脑区五功能区架构 + Segment 上下文工程 + 三层记忆体系；Cubox 无高亮（stub）
- 新建概念页（concepts/）6 个：
  - `概念_Agent开发范式三级进化.md` — Level 1 LLM/Level 2 AI Agent/Level 3 Multi-Agent，Human in the Loop
  - `概念_A2A协议.md` — Google 2025 发布，Agent Card/任务管理/消息交换，与 MCP 分层互补，ANP 先驱
  - `概念_长程Agent双Agent架构.md` — Anthropic 双 Agent 架构，三支柱环境管理，故障模式对照表
  - `概念_Coding驱动Agent.md` — LLM 生成 Python 代码控制 Agent，Py4j 泛化调用，FIM 格式
  - `概念_Agent仿脑区功能分区架构.md` — 五功能区（感知/认知/运动/表达/自我评估），TaskExecutor 多轮循环
  - `概念_Agent三层记忆体系.md` — 感知记忆（标签页）/短期记忆（Session+ES）/长期记忆（知识点+用户画像+经验图谱）
- 新建实体页（entities/）2 个：
  - `实体_Aone_Agent.md` — 阿里通用 Agent，类 Devin，Leader + 子 Agent 容器架构
  - `实体_Eino框架.md` — CloudWego Golang LLM 框架，泛型/有向图/Callbacks/Checkpoint HITL
- index.md 已更新（Sources 追加 5 条，Concepts 追加 6 条，Entities 追加 2 条）

## 2026-06-29 ingest | Phase 4 Batch 3：AI-Agent/context-engineering（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `Context_Engineering_LangChain_Manus_NotebookLM.md` (high) — LangChain × Manus 专家对话 NotebookLM 提炼：4条反直觉原则，战略边界/可逆压缩/工具分层卸载/简化优先
  - `Manus创始人手把手拆解上下文工程.md` (high) — Peak Ji 亲写 Manus 官方博客：六大上下文工程原则，KV缓存/工具掩码/文件系统记忆/注意力复述/错误保留/Few-Shot多样性
  - `AI应用实战_搞定复杂指令和工具膨胀.md` (high) — 阿里云雨清：联调造数场景单Agent→多Agent演进，意图识别+工具引擎+逆向推导，工具过滤100+→5个
  - `浅谈上下文工程_Claude_Code_Manus_Kiro.md` (high) — 阿里云单从：三产品实践对比，提示工程→上下文工程→环境工程演进路线，Claude Code三层记忆架构
  - `也许当前最好的上下文工程讲解_LangChain联合Manus.md` (high) — Lance Martin × Peak Ji 对话实录：压缩/总结两模式详解，隔离两种模式，三层行动空间，Q&A实战洞见
- 新建概念页（concepts/）5 个：
  - `概念_上下文工程.md` — 定义/七组成/四类操作/与提示工程区别/演进路线
  - `概念_Context_Rot.md` — 上下文腐化现象、预腐化阈值128K-200K、触发流程
  - `概念_分层行动空间.md` — Manus三层架构：函数调用/沙盒工具集/软件包API
  - `概念_上下文隔离两种模式.md` — 通信模式 vs 共享上下文模式，Go语言哲学类比
  - `概念_Spec_Driven_Development.md` — 规范驱动开发，EARS格式，Kiro三文件实现
- 新建实体页（entities/）2 个：
  - `实体_Peak_Ji_季逸超.md` — Manus联创，MIT TR35 2025，上下文工程六大原则提出者
  - `实体_Manus.md` — 通用AI Agent，上下文工程实践标杆，架构特点与演进历史
- index.md 已更新（Sources 追加 5 条，Concepts 追加 5 条，Entities 追加 2 条）

## 2026-06-29 ingest | Phase 4 Batch 2：AI-Agent/tools 其他（4篇，基于全文）

- 本批次 4 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）4 个：
  - `HumanInTheLoop用MCP实现.md` (high) — 彭世昕等（阿里云）：send_inquiry+MCP Notification 实现服务端 HITL，含 Proxy 代理和 YOLO 模式；Cubox 2 处高亮，已标注 [重点/高亮]
  - `如何让Agent规划调用工具.md` (high) — 峙岳（蚂蚁集团）：「思考和规划」工具强制结构化规划，τ-bench 航空客服提升 54%；Cubox 无高亮（stub）
  - `Qwen3混合部署与MCP.md` (high) — 翎薇（阿里云）：Qwen3-0.6b 本地做工具选择节省 token，Qwen3-235b-a22b 生成结果；Cubox 无高亮（stub）
  - `Anthropic多智能体研究系统构建.md` (high) — Anthropic 工程团队：orchestrator-worker 研究系统，多智能体比单智能体提升 90.2%，8条提示词原则；Cubox 无高亮（stub）
- 新建概念页（concepts/）6 个：
  - `概念_HITL_MCP.md` — send_inquiry 挂起等待人类答复，MCP Notification 传凭条，HTTP 接口收答复，多端协同
  - `概念_MCP_Proxy.md` — 代理模式在 tool/call 前植入确认逻辑，现有 MCP Server 零改动
  - `概念_Agent思考工具.md` — think/plan/action 工具强制结构化规划，优于纯 Prompt，τ-bench 数据
  - `概念_MCP混合部署.md` — 小模型做工具选择节省 token，大模型负责生成保证质量
  - `概念_orchestrator-worker模式.md` — 主智能体规划分解，子智能体并行执行，含 Anthropic 效果数据
  - `概念_多智能体协调.md` — 协调挑战、提示词 8 原则、评测策略、生产可靠性
- 新建实体页（entities/）2 个：
  - `实体_OpenLM平台.md` — 阿里巴巴智能引擎团队大模型研发平台，HITL MCP 落地环境
  - `实体_Anthropic_Research系统.md` — Claude Research 多智能体研究系统，Opus 4 + Sonnet 4 架构
- index.md 已更新（Sources 追加 4 条，Concepts 追加 6 条，Entities 追加 2 条）

## 2026-06-29 ingest | Phase 4 Batch 1：AI-Agent/tools MCP系列（5篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `别再误会MCP了辟谣指南.md` (high) — 苗刀（阿里云）：SDK 源码法证 CHS 三组件，Host 是 AI 智能唯一承载者；Cubox 4 处高亮，已全部标注 [重点/高亮]
  - `MCP加数据库.md` (high) — ConardLi（Datawhale）：MCP+MongoDB Text-to-SQL 实战，RAG 四大局限与 MCP 演进；Cubox 无高亮（stub）
  - `MCP遇上代码执行.md` (high) — Adam Jones/Conor Kelly（Anthropic）：CodeAgent 模式 Token 节省 98.7%，隐私保护与 Skills 沉淀；Cubox 1 处高亮，已标注 [重点/高亮]
  - `MCP五大原语与Web化.md` (high) — David Soria Parra（MCP 联合创建者）：五大原语详解与 Web 化方向；Cubox 无高亮（stub）
  - `基于MCP的AI_Agent应用开发实践.md` (high) — 金鑫（字节跳动）：Agent TARS MCP 实践，前后端分离类比与 Roadmap；Cubox 1 处高亮，已标注 [重点/高亮]
- 新建概念页（concepts/）7 个：
  - `概念_MCP协议.md` — MCP 定义、CHS 架构、五大原语、传输方式、与 Function Call 关系全景
  - `概念_MCP_CHS架构.md` — Client-Host-Server 三组件精确界定，SDK 源码法证，CherryStudio 案例解剖
  - `概念_MCP五大原语.md` — Tool/Prompt/Resource/Sampling/Roots 五类原语详解与三原语交互模型
  - `概念_MCP传输方式.md` — Stdio/SSE/Streamable HTTP 对比、Web 化配套技术与选型建议
  - `概念_MCP与Function_Call对比.md` — 协议 vs 模型特性、静态 vs 动态、Function Call 三大痛点与 MCP 解法
  - `概念_MCP代码执行模式.md` — CodeAgent 模式：文件树按需加载、Token 减少 98.7%、隐私保护、Skills 沉淀
  - `概念_MCP数据库集成.md` — Text-to-SQL 模式、RAG 四大局限、MongoDB 实战配置、适用场景
- 新建实体页（entities/）5 个：
  - `实体_Agent_TARS.md` — 字节跳动开源多模态 Agent，内置 FC + 用户自定义 MCP 双轨设计
  - `实体_David_Soria_Parra.md` — Anthropic MCP 联合创建者，五大原语与 Web 化主导者
  - `实体_MongoDB.md` — 文档型 NoSQL 数据库，mcp-mongo-server MCP 接入
  - `实体_CherryStudio.md` — 开源 MCP Host，MCPService.ts（Client）+ ApiService.ts（Host）架构典型案例
  - `实体_Cline.md` — VS Code AI 编码扩展，原生 MCP Client，npx 配置接入任意 MCP Server
- index.md Sources/Concepts/Entities 三节均已更新，新增 Phase 4 Batch 1 条目
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-29 verify | Phase 3 LLM 集群验收
- 死链：严重 0 个，forward-ref 46 个（均为概念/实体前向引用，可接受）
- 抽查 5 篇：全部 PASS（共核实 19 条 bullet，无编造）
- fail.md：0 条记录，格式正确
- 结论：**PASS**，详见 `wiki/verify-phase3.md`

> 操作日志，每次 ingest / query / lint 后追加记录。

## 2026-06-29 ingest | Batch 10：LLM 综合/推荐/数字人（3 篇，基于全文）

- 本批次 3 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）3 个：
  - `蚂蚁集团大模型推荐算法与应用.md` (high) — 胡斌斌（蚂蚁NextEvo）：三条路径将LLM融入推荐：KG知识生产/DLLM2Rec教师蒸馏/种子用户池；Cubox 无高亮（stub）
  - `从GPT-2到gpt-oss_OpenAI开放模型进化之路.md` (high) — Sebastian Raschka：gpt-oss 7项架构进化、与Qwen3宽vs深对比、MXFP4量化；Cubox 6 处高亮，已全部标注 [重点/高亮]
  - `淘宝直播数字人_LLM文案生成技术.md` (high) — 淘天AIGC团队：口语化改写(DPO 97%)、多源信息多步→单步蒸馏(耗时降75%)、OCR图文一致、文案测评体系；Cubox 无高亮（stub）
- 新建概念页（concepts/）4 个：
  - `概念_大模型推荐系统.md` — 曝光/流行度偏差动机，三条融合路径框架
  - `概念_LLM知识图谱生产.md` — 三元组生成流程、Utility精排RAG、可靠性保障、评价指标
  - `概念_gpt-oss架构特征.md` — 7项进化对比表、宽vs深权衡、专家设计、注意力Sinks、MXFP4
  - `概念_数字人文案生成.md` — 四大模块（口语化改写/多步蒸馏/素材图文一致/测评体系）完整框架
- 新建实体页（entities/）5 个：
  - `实体_蚂蚁集团NextEvo.md` — AI创新研发部门，支付宝推荐场景
  - `实体_DLLM2Rec.md` — 两级蒸馏框架规格与效果
  - `实体_gpt-oss.md` — 架构规格/量化/硬件要求/特性
  - `实体_Sebastian_Raschka.md` — 博主简介/著作/GitHub
  - `实体_淘天AIGC团队.md` — 团队简介/主要技术成果
- index.md Sources/Concepts/Entities 三节均已更新，新增 Batch 10 条目
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（3 篇全文均超 500 字符，内容充实）

## 2026-06-29 ingest | Batch 9：LLM 面试/综述/创业/RL（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `LLM面试50题_MIT_CSAIL.md` (high) — MIT CSAIL 工程师 Hao Hoang 整理 50 个 LLM 面试题，覆盖架构/训练/推理/数学/系统五大主题；Cubox 仅有 URL 无高亮
  - `大模型算法岗面试百问百答.md` (high) — Codering/江大白：RAG 体系/LLaMA 架构/SFT 方法/幻觉复读机全套面试知识点；Cubox 仅有简短摘要无高亮
  - `北大LLMs数据管理全流程综述.md` (high) — 北大综述 arXiv:2312.01700：预训练（规模/质量5要素/组合/系统）+ SFT（数据规模/质量4维度/任务组合）全流程；Cubox 全文即来源无高亮
  - `Jina_AI创业复盘.md` (high) — 创始人肖涵六年复盘：两次 Pivot/AI 团队 Scaling Law 困惑/被 Elastic 收购；Cubox 5 处高亮，已全部标注 [重点/高亮]
  - `GPT5通用验证器_Universal_Verifier.md` (high) — 通用验证器技术全景：RLVR 局限→LLM-as-Judge（RaR/Rubicon/Writing-Zero）→内部自信度（VeriFree/INTUITOR）→OaK 终局；Cubox 3 处高亮，已标注
- 新建概念页（concepts/）4 个：
  - `概念_LLM面试知识体系.md` — 五大模块面试清单，链接各核心概念
  - `概念_LLM数据管理预训练SFT.md` — 预训练+SFT 两阶段数据管理完整框架
  - `概念_通用验证器.md` — 突破 RLVR 的两大路线与 OaK 终局，定义与机制
  - `概念_AI创业Scaling_Law.md` — AI 团队规模与产出效率悖论（medium），来自 Jina AI 复盘
- 新建实体页（entities/）2 个：
  - `实体_Jina_AI.md` — 公司历程/产品演进/竞争格局/核心洞见
  - `实体_RLVR技术.md` — 定义/优势/局限/后继方向
- index.md Sources/Concepts/Entities 三节均已更新，新增 Batch 9 条目
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均超 500 字符，内容充实）



- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `大模型幻觉陷阱_AGI之路04期.md` (high) — 腾讯科技《AGI之路》第四期：李维/胡泳/陈天昊三维解构幻觉本质；Cubox 3 处高亮，已标重点
  - `Discrete_Tokenization多模态综述.md` (high) — PaperWeekly 转载：首个多模态 LLM 离散化综述，8 类 VQ 方法与跨模态应用全景；Cubox 1 句高亮标注
  - `Transformer大模型3D可视化_NanoGPT.md` (high) — 新智元：Brendan Bycroft bbycroft.net/llm 3D 可视化，逐层拆解 GPT-3/NanoGPT；Cubox 无高亮
  - `LLM两年发展万字综述_2023-2025.md` (high) — 阿里云开发者凤聆：2023-2025 LLM 三大支柱演进（效率/推理/智能体）；Cubox 仅有简短笔记
  - `Andrej_Karpathy_LLM教学笔记.md` (high) — 腾讯技术工程 huaxing：Karpathy 7 小时视频学习笔记，预训练/后训练/RL 全链路；Cubox 简短笔记
- 新建概念页（concepts/）6 个：
  - `概念_幻觉的社会传播影响` — 后真相/专家之死/衔尾蛇/对齐税与责任归属
  - `概念_温度参数与幻觉创造力权衡` — 温度控制输出分布，高温增创意增幻觉，低温保准确
  - `概念_Discrete_Tokenization` — 8 类 VQ 方法、码本坍塌与多模态应用全景
  - `概念_BPE分词算法` — 迭代合并高频字节对，GPT 系列标准分词
  - `概念_预训练数据处理管线` — URL 采集→过滤→去重→PII 移除 9 步标准流程
  - `概念_LLM三大演进支柱_效率推理智能体` — 2023-2025 LLM 演进的三大正交支柱框架
- 新建实体页（entities/）4 个：
  - `实体_李维_出门问问` — 出门问问大模型团队前工程副总裁，幻觉技术解析
  - `实体_Brendan_Bycroft` — bbycroft.net/llm LLM 3D 可视化作者
  - `实体_Minimax_m1` — Minimax 456B 开源 MoE 模型，Lightning Attention + CISPO
  - `实体_PaperWeekly` — AI/ML 论文解读媒体平台
- index.md Sources/Concepts/Entities 三节均已更新，新增 Batch 8 条目

## 2026-06-29 ingest | Batch 7：LLM/training + hallucination（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `LoRA微调实战_Qwen2.5全流程.md` (high) — 程序员老奥：CPU 笔记本 LoRA 微调 Qwen2.5-0.5B 完整代码，意图识别准确率 96.47%；Cubox 无高亮
  - `三大Scaling_Law_预训练后训练推理.md` (high) — AINLPer：预训练/后训练/推理阶段三大 Scaling Law；Cubox 2 处高亮，已标重点
  - `大规模神经网络优化_超参实践与规模律.md` (high) — 郑奘巍（NUS）：GPT→LLaMA2 超参演进 + Kaplan/Chinchilla 规模律推导与拾遗；Cubox 无高亮
  - `翁荔_LLM外在幻觉_原因检测抵抗.md` (high) — 翁荔 Blog：外在幻觉定义/产幻原因/FActScore/SAFE/CoVe/FLAME；Cubox 2 处高亮，已标重点
  - `LLM_32种消除幻觉技术综述.md` (high) — 夕小瑶：32 种幻觉消除技术两大分类框架（提示工程 + 模型开发）；Cubox 无高亮
- 新建概念页（concepts/）6 个：
  - `概念_LoRA低秩适应微调` — LoRA 低秩分解原理、r/alpha/dropout 超参、QLoRA 变体
  - `概念_Scaling_Law三大规律` — 预训练/后训练/推理三大规律定义与关系
  - `概念_LLM外在幻觉与上下文内幻觉` — 翁荔框架：两种幻觉类型 + 预训练/微调根因
  - `概念_幻觉检测方法` — FActScore/SAFE/SelfCheckGPT/TruthfulQA 检测体系
  - `概念_LLM幻觉消除技术分类` — 32 种技术分类框架（提示工程 vs 模型开发）
  - `概念_抗幻觉方法` — RARR/FAVA/Self-RAG/CoVe/FLAME/WebGPT 抵抗方法体系
- 新建实体页（entities/）2 个：
  - `实体_翁荔_Lilian_Weng` — OpenAI 科学家，Agent 公式 + 幻觉 Blog
  - `实体_PEFT库` — HuggingFace LoRA/QLoRA 微调库
- index.md Sources/Concepts/Entities 三节均已更新，新增 LLM/training + hallucination 批次7专区

## 2026-06-29 ingest | Batch 6：LLM/training/post-train + pre-train（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `后训练认知_SFT_vs_RL_记忆与遗忘机制.md` (high) — 普林斯顿陈丹琦团队：RL 抗遗忘优于 SFT，根源是 on-policy 数据；Cubox 1 处高亮，已标重点
  - `HuggingFace手把手训练大模型实战指南.md` (high) — SmolLM3 端到端训练：Why→What→How + 消融/架构/数据/基础设施；Cubox 3 处高亮，已标重点
  - `SFT数据挑选方法_质量多样性必要性.md` (high) — SFT 数据三维度：质量/多样性/必要性，MoDS/DEITA/CaR；Cubox 无高亮
  - `375篇文献_推理大模型后训练技术综述.md` (high) — 375篇文献后训练三分类：微调/RL/测试时扩展；Cubox 无高亮
  - `LLM后训练技术全景解读.md` (high) — 全景解读后训练：PEFT/LoRA系列/Prompt Tuning/PPO/DPO/GRPO/CoT/验证器/挑战；Cubox 无高亮
- 新建概念页（concepts/）9 个：
  - `概念_on-policy与off-policy数据` — on-policy/off-policy 定义及在后训练遗忘中的作用
  - `概念_灾难性遗忘` — 后训练遗忘表现/根本原因/缓解方法
  - `概念_alignment_tax` — 对齐税定义，非不可避免
  - `概念_Forward_KL与Reverse_KL` — mode-covering vs mode-seeking，对遗忘的真实影响
  - `概念_IFD指令跟随难度` — IFD 计算公式、四种情形解读、使用流程
  - `概念_SFT数据三维度` — 质量/多样性/必要性三维度 + MoDS/DEITA/CaR 对比表
  - `概念_K-Center-Greedy算法` — 最大化数据多样性的贪婪采样算法原理与应用
  - `概念_多阶段训练策略` — 退火阶段高质量数据、Qwen3三阶段、SmolLM3实践
  - `概念_过程奖励与结果奖励` — PRM/ORM 对比表，典型应用场景
  - `概念_Reward_Hacking` — 奖励误导定义、典型例子、多目标对抗训练应对方案
- 新建实体页（entities/）4 个：
  - `实体_SmolLM3` — HuggingFace 3B 模型，GQA/RNoPE/嵌入共享架构
  - `实体_DEITA` — SFT 数据筛选方法实体
  - `实体_MoDS` — 三维度 SFT 数据筛选方法实体
  - `实体_陈丹琦团队` — 普林斯顿 NLP 组，后训练遗忘研究
- index.md Sources/Concepts/Entities 三节均已更新，新增 LLM/training/post-train 批次6专区

## 2026-06-29 ingest | Batch 5：LLM/reasoning + training/RL（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `DeepSeek-R1工作原理.md` (high) — 沙丘智库解读 R1 论文：GRPO+四阶段训练管道+蒸馏；Cubox 3 处高亮，已标重点
  - `DeepSeek-R1复现浪潮.md` (high) — 新智元：TinyZero/SimpleRL/Open R1 三大复现；Cubox 无高亮
  - `R1复现认知与误区.md` (high) — 一线视角：四大关键+四大误区；Cubox 1 处高亮（planning 才是关键），已标重点
  - `从CoT到Agent综述_上交.md` (high) — 上交张倬胜综述：CoT三路径+Agent三能力+六挑战；Cubox 2 处高亮，已标重点
  - `强化学习入门指南_RLHF到GRPO.md` (high) — Unsloth：RLHF→PPO→GRPO→RLVR原理+实战；Cubox 1 处高亮，已标重点
- 更新概念页（concepts/）2 个：
  - `概念_GRPO强化学习` — 追加 DeepSeek-R1 GRPO 细节 + PPO vs GRPO 对比表
  - `概念_思维链CoT高级方法` — 追加上交综述的三条路径（Prompt/结构/应用）+ Agent三能力关系
- 新建概念页（concepts/）6 个：
  - `概念_PPO近端策略优化` — 三组件架构、clip 机制、与 GRPO 对比
  - `概念_RLHF基于人类反馈的强化学习` — 人类偏好→奖励模型→PPO，RLVR 演进
  - `概念_奖励函数与验证器` — 验证器/奖励函数区别，GSM8K 典型设计
  - `概念_DeepSeek-R1训练管道` — 四阶段管道、奖励系统、失败尝试（PRM/MCTS）
  - `概念_推理模型顿悟时刻` — RL 涌现反思行为，正确解读与常见误区
  - `概念_Agent感知记忆推理三能力` — 感知CoT/记忆CoT/推理CoT 赋能 Agent
- 新建实体页（entities/）5 个：
  - `实体_DeepSeek-R1` — 推理模型基本信息、评测数据、蒸馏版本
  - `实体_TinyZero` — UC伯克利 $30 复现，CountDown 任务涌现
  - `实体_SimpleRL` — 港科大 8K MATH 数据 7B 模型复现，第44步顿悟
  - `实体_Open_R1` — HuggingFace 官方完全开源复刻三步骤
  - `实体_Unsloth` — 开源微调框架，GRPO 训练工具
- index.md Sources/Concepts/Entities 三节均已更新



- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `推测解码Speculative_Decoding综述.md` (high) — Draft-then-Verify 无损推理加速综述；Cubox 1 处高亮（定义原文），已标重点
  - `大模型显存占用单卡分析.md` (high) — 混合精度/KV Cache/LoRA/QLoRA 四场景估算公式；Cubox 为 stub（无高亮内容）
  - `语义缓存_constraint_cache.md` (high) — constraint-cache 语义规范化缓存键；Cubox highlights 含 GitHub 链接
  - `思维链CoT高级提示技术.md` (high) — CoT/CoT-SC/Decoding CoT/ToT+MCTS；Cubox 2 处高亮（temperature/top_p 参数、Decoding CoT 定义），已标重点
  - `自适应快慢思考推理模型.md` (high) — Qwen3/AdaCoT/AdaThinking 三方案对比；Cubox 1 处高亮（Selective Loss Masking 原理），已标重点
- 新建概念页（concepts/）6 个：
  - `概念_推测解码` — Draft-then-Verify 范式、Independent/Self Drafting、验证策略
  - `概念_混合精度训练` — BF16/FP32 混合训练流程与 16 bytes/参数估算
  - `概念_LoRA与QLoRA显存` — LoRA 2Φ、QLoRA 0.5Φ 显存估算原理与对比
  - `概念_语义缓存` — 确定性规范化缓存键原理与适用场景
  - `概念_思维链CoT高级方法` — CoT/CoT-SC/Decoding CoT/ToT+MCTS 及成本权衡
  - `概念_自适应快慢思考` — 三方案：Qwen3 SFT、AdaCoT Pareto-PPO、AdaThinking 约束优化
- 新建实体页（entities/）2 个：
  - `实体_Medusa` — 多 FFN Head Self-Drafting 推测解码框架
  - `实体_Qwen3` — 阿里混合思考模型，SFT + RL 方案，Thinking Budget 涌现能力
- index.md Sources/Concepts/Entities 三节均已更新

## 2026-06-29 ingest | Batch 3：LLM/arch/VLM + attention + inference（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`，Cubox highlights 参考对应文件
- 新建来源页（sources/）5 个：
  - `Florence-2_微软视觉基础模型.md` (high) — 微软 Azure AI Florence-2：FLD-5B + Seq2Seq 统一视觉任务；Cubox 3 处高亮（FLD-5B 规模/Seq2Seq 设计/零样本能力），已标重点
  - `从LLaVA到Qwen3-VL_多模态架构演进.md` (high) — MLLM 三位一体架构、AnyRes vs DeepStack 两条路线全景；Cubox 为 stub（无高亮但有摘要），已从摘要提取要点标注
  - `MiniMax_vs_Kimi_注意力路线之争.md` (high) — MiniMax M2 回归 Full Attention vs Kimi Linear KDA+MLA；Cubox 3 处高亮（工程复杂性/评测局限/基建不完善），已标重点
  - `DeepSeek_MLA矩阵吸收原理.md` (high) — MLA 矩阵吸收图解：三处广播优化；Cubox 为 stub（无高亮）
  - `KV_Cache原理图解.md` (high) — KV Cache 自回归推理原理、显存估算、GPT-2 实现；Cubox 为 stub（无高亮）
- 新建概念页（concepts/）6 个：
  - `概念_MLLM三位一体架构` — 视觉编码器 + 连接器 + LLM 三组件，两条演进路线
  - `概念_视觉基础模型统一范式` — Prompt 驱动 Seq2Seq，多任务统一，数据是核心
  - `概念_AnyRes高分辨率处理` — 全局+局部双路、Higher AnyRes 双线性插值
  - `概念_DeepStack深度视觉融合` — ViT 多中间层注入 LLM 浅层，原地加法实现
  - `概念_线性注意力与混合注意力` — Linear Attention O(N)、3:1 混合比例、行业现状
  - `概念_MLA低秩KV压缩` — 低秩压缩 + 矩阵吸收 + 与 MQA/MHA 对比
- 更新概念页（concepts/）1 个：
  - `概念_KV_Cache` — 追加适用条件、显存公式示例、优化方向分类表、新关联
- 新建实体页（entities/）8 个：
  - `实体_Florence-2` — 微软通用视觉基础模型规格/架构/性能
  - `实体_FLD-5B数据集` — 三类标注/三阶段构建/图像来源
  - `实体_LLaVA` — 系列版本演进表/大道至简哲学
  - `实体_Qwen3-VL` — DeepStack + MoE + MRoPE-Interleave + 与 2.5-VL 代码对比
  - `实体_MiniMax_M2` — 回归 Full Attention 三大理由/策略定位
  - `实体_Kimi_Linear` — 48B MoE/KDA+MLA 3:1/性能数据/vLLM 集成
  - `实体_Kimi_Delta_Attention` — channel-wise gate/三任务100%验证/vLLM收录
  - `实体_DeepSeek_V2` — MLA 首发/矩阵吸收/行业影响
- 已更新 `wiki/index.md`（Sources +6、Concepts 新分组 LLM/arch/VLM +4 及 attention/inference +2、Entities +9）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均超 500 字符，内容充实）

## 2026-06-29 ingest | Batch 2：MoE + 现代 LLM 架构（5 篇，基于全文）

- 本批次 5 篇文章，全文均来自 `tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/`
- Cubox highlights 均为 stub（无有效 Annotations，仅含标题/链接），无法标注重点引文
- 新建来源页（sources/）5 个：
  - `腾讯混元TurboS技术报告.md` (high) — 560B Hybrid Transformer-Mamba MoE，自适应长短 CoT，论文 arxiv:2505.15431
  - `大模型面试面经_简单透彻理解MoE.md` (high) — MoE 结构/Router/优缺点/PyTorch 示例
  - `手把手教你实现稀疏MoE语言模型.md` (high) — 从零实现稀疏 MoE LM：Top-k/噪声 Top-k/SparseMoE/完整训练循环
  - `从DeepSeek-V3到Kimi_K2_八种现代LLM架构大比较.md` (high) — Sebastian Raschka 8 种 2025 LLM 架构对比
  - `2025年七大顶流大模型架构.md` (high) — 7 大旗舰开源 LLM 架构创新点综述
- 新建概念页（concepts/）11 个：
  - `概念_MoE混合专家` — MoE 整体架构、优势、挑战、现代模型参数对比表
  - `概念_MoE_Router` — Top-k 门控、噪声 Top-k、共享专家
  - `概念_MoE负载均衡` — 噪声门控/辅助损失/专家容量/组奖励调整
  - `概念_混合Mamba架构` — AMF/MF 交错模块、1.8x 推理加速
  - `概念_自适应长短CoT` — 两阶段训练：SFT 数据构建 + GRPO 难度自适应奖励
  - `概念_GRPO强化学习` — 两阶段 GRPO：推理 GRPO + 通用 GRPO
  - `概念_MLA多头潜在注意力` — K/V 压缩潜在空间，KV Cache 最小，建模性能优于 MHA
  - `概念_滑动窗口注意力` — 局部注意力，Gemma 3 全局:局部=1:5，窗口 1024
  - `概念_QK_Norm` — Q/K 在 RoPE 前各加 RMSNorm，与 Post-Norm 组合稳定训练
  - `概念_NoPE无位置嵌入` — 不使用位置编码，SmolLM3 长度泛化更好
  - `概念_Muon优化器` — 替代 AdamW，Kimi K2 首次 1T 参数规模使用，训练曲线极平滑
- 新建实体页（entities/）4 个：
  - `实体_腾讯混元TurboS` — 混元 TurboS 规格/架构/性能
  - `实体_DeepSeek-V3` — DeepSeek V3/R1 MLA+MoE 架构
  - `实体_Kimi_K2` — 1T 参数开源 MoE，Muon 优化器
  - `实体_Gemma3` — 滑动窗口注意力+双层 Norm+Gemma 3n 移动端
- 已更新 `wiki/index.md`（Sources +5、Concepts 新分组 LLM/arch/MoE +11、Entities +4）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均超 500 字符，内容充实）


## 2026-06-29 ingest | Batch 1：LLM/arch/Mamba 系列（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，Cubox 文件均为 stub（无 Annotations 高亮，仅含标题/URL）
- 新建来源页（sources/）5 个：
  - A_Visual_Guide_to_Mamba_and_SSM.md (high) — 50+ 可视化图解 Mamba/SSM：数学基础/离散化/HiPPO/选择扫描/硬件感知
  - Mamba_Explained_Kola_Ayonrinde.md (high) — Mamba 直觉讲解：效率/有效性权衡、选择机制、State Swapping 范式
  - 一文读懂Mamba_知乎.md (high) — 中文论文解析：选择机制动机、作者背景（全文因 Cubox 截断，核心部分完整）
  - Transformer被挑战_Mamba解析与PyTorch复现.md (high) — 架构解析 + 完整 PyTorch 复现代码（S6/MambaBlock/RMSNorm）
  - Mamba2_SSD_大一统.md (high) — Mamba2 SSD 框架：SSM 与 Attention 等价、半可分离矩阵、8× 推理加速
- 新建概念页（concepts/）11 个：
  - 概念_状态空间模型SSM、概念_SSM三种表示、概念_SSM离散化、概念_HiPPO矩阵
  - 概念_线性时不变LTI、概念_Mamba选择机制、概念_Mamba硬件感知算法
  - 概念_MambaBlock架构、概念_状态空间对偶SSD、概念_半可分离矩阵
  - 概念_State_Swapping (medium)
- 新建实体页（entities/）5 个：
  - 实体_Mamba、实体_Mamba2、实体_S4、实体_Albert_Gu、实体_Tri_Dao
- 已更新 wiki/index.md（Sources +5、Concepts LLM/arch/Mamba 新分组 +11、Entities +5）
- 全部内容基于全文，未使用模型自身知识补全
- Cubox highlights 均为 stub，无实质高亮内容；A Visual Guide 有 2 条关键词标注，已在 source 页标注
- 跳过：无（5 篇全文均超 500 字符，内容实质充实）

## 2026-06-29 verify | Phase 2 验收（RAG 集群）
- 结论：**PASS（小修已完成）**，详见 `wiki/verify-phase2.md`
- 死链扫描：0 真实死链
- 重复删除：北大RAG综述_AIGC检索增强.md（重复，已删）
- frontmatter 补齐：15 个早期 source 页补标准 YAML frontmatter
## 2026-06-29 ingest | Phase2 收尾批次：腾讯QO/北大RAG综述/OpenAI最佳实践（3 篇）
- 本批次 3 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，Cubox 文件均为 stub 无 Annotations 高亮
- 文章 1「腾讯 Query 改写不是唯一方案」：**已在前批次完整处理**（source: 腾讯查询优化四大类综述.md + 4 概念页），跳过（非失败），本次仅补录 index
- 文章 2「最新RAG综述来了！北京大学发布AIGC的检索增强技术综述」：
  - 新建来源页：RAG综述_北大AIGC2024.md (high) — 四大基础范式+五类提升方法+评估+局限
  - 新建概念页 4 个：RAG四大基础范式、RAG五类提升方法、自适应检索、迭代RAG
  - 更新概念页 3 个：RAG基础流程（追加通用架构+来源）、知识整合（追加四范式呼应+来源）、Query_Translation（追加来源+关联四大类）
- 文章 3「Prompt Engineering, Finetune, RAG？：OpenAI LLM 应用最佳实践」：**source+主概念已在前批次处理**（source: OpenAI_LLM应用最佳实践.md + 概念_LLM应用优化两轴.md），本次补建：
  - 新建概念页 1 个：Fine-tuning
  - 更新概念页 2 个：Prompt工程方法（追加 OpenAI 视角+来源）、RAG评估框架RAGAS（追加 OpenAI 四指标+来源）
  - 更新实体页 1 个：RAGAS（追加来源）
- 已更新 wiki/index.md（Sources 追加 3 条、Concepts 追加 10 条新分组）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：文章 1（已处理，非失败）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 新建来源页（sources/）5 个：
  - RAG检索_Retrieval入门到精通.md (high) — Re-Rank/CRAG/Self-RAG 检索优化（Cubox 无高亮）
  - RAG系统设计_语义搜索与KG驱动选型.md (high) — 语义搜索本质/系统设计/KG-RAG（Cubox 无高亮）
  - TableRAG_文本表格异构问答.md (high) — 华为云文本+表格混合推理框架（Cubox 无高亮）
  - 跨模态知识联邦与统一语义推理RAG.md (high) — 枫清科技融合知识库+统一知识图谱（Cubox 2 处高亮：融合知识库定义/逻辑概念，已标重点）
  - RAGAS评估RAG系统.md (high) — RAGAS 框架核心指标与实战（Cubox 无高亮）
- 概念页（concepts/）新建 9 个：Semantic_Search本质、Multi-Vector检索、对比损失与三元组损失、距离函数选择、Lazy_Graph_RAG(medium)、迭代式表格推理、融合知识库、统一知识图谱、RAG评估框架RAGAS
- 概念页（concepts/）更新 7 个：CRAG（追加工作原理细节+论文+来源+实现参考）、Self-RAG（追加论文+来源+实现参考）、重排序Rerank（追加三种基本做法+来源）、知识图谱RAG（追加KG成本/Lazy Graph RAG/跨模态统一图谱+来源）、GraphRAG（追加来源+关联）、表格序列化（追加来源+关联）、Text2SQL（追加来源+关联）、父页面检索（追加来源+关联）
- 实体页（entities/）新建 2 个：TableRAG、RAGAS
- 已更新 wiki/index.md（Sources/Concepts-RAG/Entities）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-29 ingest | 批次7 阿里/美团/优图 RAG 工业实践（3 新篇 + 2 遗留确认，基于全文）
- 遗留 2 篇（文章1/2）经核对已在 2026-06-26 批次完整处理（source/concept/index 齐全），本批次无需重复，跳过
  - RAG_12痛点与解决方案.md（已存在）、提升RAG问答质量的技术路线.md（已存在）
- 新建来源页（sources/）3 个：
  - 阿里RAG技术演进.md (high) — 阿里云服务 RAG 四大命题（Cubox 无高亮）
  - 美团搜索查询改写实践.md (high) — 美团查询改写全栈技术（Cubox 2 处高亮：查询改写定义/应用方式，已标重点）
  - 优图RAG技术详解.md (high) — 腾讯优图 RAG 全栈（Cubox 1 处高亮：STS/IR 损失，已标重点）
- 概念页（concepts/）新建 14 个：知识图谱RAG、RAR相关性过滤、RAG_Diagnoser、迭代式检索、SMT查询改写、强化学习NMT改写、向量化召回改写、协同训练、分层知识蒸馏、Embedding训练管线、Text2SQL、GraphRAG、知识树结构、S2Dual社区检测
- 概念页（concepts/）更新 6 个：查询重写（追加美团/阿里实践+关联）、混合检索（追加阿里来源）、Agentic_RAG（追加来源+关联GraphRAG/迭代检索）、重排序Rerank（追加LLM Reranker分层蒸馏+优图来源）、SimCSE（追加美团来源）、Sentence-BERT（追加美团来源）、RAPTOR索引（追加优图来源+关联GraphRAG）
- 实体页（entities/）新建 4 个：美团搜索、优图实验室、MAC-SQL、通义千问(medium)
- 已更新 wiki/index.md（Sources/Concepts-RAG/Entities）
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：文章1、2（已处理，非失败）；无失败篇目写入 fail.md

## 2026-06-26 ingest | RAG 痛点/基线/查询改写/挑战赛/技术路线（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - RAG_12痛点与解决方案.md (high) — 12 个 RAG 痛点及解决方案（Cubox 无高亮）
  - 斯坦福RAG新基线_DOS_RAG.md (high) — DOS RAG 按原文顺序排列检索结果（Cubox 1 处高亮：DOS RAG 流程，已标重点）
  - DMQR-RAG_多样查询改写.md (high) — ICLR2025 多样化多查询改写框架（Cubox 1 处高亮：四种改写策略，已标重点）
  - RAG挑战赛冠军方案.md (high) — 企业年报 RAG 冠军方案全流程解析（Cubox 无高亮）
  - 提升RAG问答质量的技术路线.md (high) — RAG 技术路线总览（Cubox 1 处高亮：RAPTOR，已标重点）
- 概念页（concepts/）新建 11 个：DOS_RAG、DMQR-RAG、LLM重排序、父页面检索、表格序列化、多查询路由、结构化输出、Prompt_Compression(medium)、CRAG(medium)、Self-RAG(medium)、Adaptive-RAG(medium)
- 概念页（concepts/）更新 10 个：重排序Rerank（追加来源+实体）、RAPTOR索引（追加来源+关联DOS_RAG）、检索后处理（追加来源+关联）、Query_Translation（追加来源+关联DMQR-RAG）、RAG_Fusion（追加来源+关联）、HyDE（追加来源）、RAG_Routing（追加来源+关联）、Multi-representation_Indexing（追加来源）、Query_Construction（追加来源）、ColBERT（追加来源）、混合检索（追加来源）、Long-text_Reorder（追加来源+关联）
- 实体页（entities/）新建 2 个：Docling、Cohere_Rerank(medium)
- 实体页（entities/）更新 4 个：LlamaIndex（追加来源+关联）、LangChain（追加来源）、Faiss（追加来源）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-26 ingest | RAG/Embedding 专题（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - MRL_俄罗斯套娃表示学习.md (high) — OpenAI text-embedding-3 背后的 MRL 技术（Cubox 1 处高亮：MRL 定义，已标重点）
  - Matryoshka嵌入模型概述_HuggingFace.md (high) — HuggingFace MRL 训练/推理/实验（Cubox 无高亮）
  - 从BM25到Multi-Vector_6种Embedding演进路线.md (high) — 6 种嵌入方案对比选型（Cubox 无高亮）
  - 一文详尽之Embedding.md (high) — Embedding 全景综述 One-Hot 到 SimCSE（Cubox 2 处高亮：句向量+大模型展望，已标重点）
  - 为什么用Qwen3_embedding和rerank.md (high) — Qwen3 Embedding/Rerank 原理（Cubox 无高亮）
- 概念页（concepts/）新建 12 个：Matryoshka表示学习、Sparse_Embedding、Dense_Embedding、Quantized_Embedding、Binary_Embedding、词向量、BERT各向异性、Sentence-BERT、SimCSE、Instruct_Embedding、重排序Rerank
- 概念页（concepts/）更新 3 个：Embedding与向量检索（追加来源和关联）、ColBERT（追加来源）、BM25（追加来源和关联）
- 实体页（entities/）新建 2 个：Qwen3_Embedding、Sentence_Transformers
- 实体页（entities/）更新 1 个：ColBERT（追加来源）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-26 ingest | ColBERT/RAG综述/ES搜索/向量数据库（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，Cubox 文件均为 stub 无 Annotations 高亮
- 来源页（sources/）：
  - ColBERT原理与延迟交互机制.md (high) — ColBERT 多向量/延迟交互/BGEM3 实验（Cubox 无高亮）
  - ColBERTv2残差压缩演进.md (high) — 早期/延迟交互对比、ColBERTv2 残差压缩完整步骤及 BGE-M3 实验（Cubox 无高亮）
  - RAG综述_中科院2025.md (high) — RAG 万字综述：八步流程/高级 RAG/Agentic/Memory（Cubox 无高亮）
  - ES企业AI搜索实践.md (high) — Elasticsearch 向量搜索/混合检索/量化/RAG 实践（Cubox 无高亮）
  - 向量数据库原理与应用全解析.md (high) — 向量化演进、索引方法、度量、主流产品对比（Cubox 无高亮）
- 概念页（concepts/）新建 9 个：ColBERTv2残差压缩、混合检索、近似最近邻搜索、向量索引方法、向量相似度度量、向量量化、Agentic_RAG、Memory_RAG、知识整合
- 概念页（concepts/）更新 5 个：ColBERT（追加延迟交互细节和来源）、BM25（追加来源）、Reciprocal_Rank_Fusion（追加来源和关联）、HyDE（追加来源和关联）、向量数据库（重写为 high，补充完整内容）
- 实体页（entities/）新建 4 个：BGE-M3、Elasticsearch、Faiss、HNSW
- 实体页（entities/）更新 1 个：ColBERT（追加 v2 版本信息和来源）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-29 verify | Phase 1 验收（Infra+CV+DeepLearning）
- 结论：**PASS（小修已完成）**，详见 `wiki/verify-phase1.md`
- 抽查 5 source + 8 concept：真实性整体良好
- 发现并修复：1 处死链（实体_YOLOv2→实体_YOLO）、SAM/ViT/CLIP 混入模型知识（已清理+降 confidence）
- 死链扫描：123 页面仅 1 处死链

## 2026-06-29 ingest | Phase2 批次3 RAG高级优化+Markdown切分（5篇，基于全文）
- 来源：RAG高级优化×4 + RAG文本切分LV3 Markdown
- 新建 source 5 / concept 12 / entity 1
- 更新已有概念页：概念_HyDE（追加来源）
- index.md/log.md 因 agent 中断补全

## 2026-06-29 ingest | 大模型显存计算与优化（基于全文）
- 来源：tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/[LLM]大模型显存计算公式与优化 - 知乎.md（全文）
- 高亮参考：Cubox/[LLM]大模型显存计算公式与优化 - 知乎-2025-05-06.md（Annotations）
- 创建文件：
  - wiki/sources/大模型显存计算与优化.md (confidence: high)
  - wiki/concepts/概念_显存组成与估算.md (confidence: high)
  - wiki/concepts/概念_训练并行策略.md (confidence: high)
  - wiki/concepts/概念_激活值重计算.md (confidence: high)
  - wiki/concepts/概念_Zero显存优化.md (confidence: high)
  - wiki/entities/实体_DeepSpeed.md (confidence: medium — 全文仅简要提及)
  - wiki/entities/实体_Megatron.md (confidence: medium — 全文引用其论文公式)
- 全部内容基于全文，未使用模型自身知识补全

## 2026-06-29 test | 首次 ingest 测试（已回滚）
- 来源：Cubox/[LLM]大模型显存计算公式与优化（知乎 URL 403 不可达）
- 结论：知乎反爬，Cubox 内容不足以支撑 ingest，生成内容依赖模型补全，违反来源可追溯原则
- 操作：删除全部生成页面，知乎移入不可爬列表

## 2026-06-29 ingest | CV 目标检测系列 + SAM（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - 目标检测入门_经典模型.md (high) — 干货|目标检测入门 Part1（Cubox 无高亮）
  - 目标检测入门_评测与训练技巧.md (high) — Part2（Cubox 1 处高亮：多尺度，已标重点）
  - 目标检测入门_基础网络与分类定位权衡.md (high) — Part3（Cubox stub 无高亮，全文充实）
  - 目标检测入门_特征复用与实时性.md (high) — Part4（Cubox stub 无高亮，全文充实）
  - SAM_Segment_Anything模型.md (high) — SAM（Cubox 1 处高亮：架构，已标重点）
- 概念页（concepts/）新建 15 个：两阶段检测、单阶段检测、Anchor机制、RoI_Pooling、检测评测指标、多尺度检测、NMS与Soft_NMS、数据增强_检测(medium)、Backbone设计范式、深度可分离卷积、通道注意力、位置敏感检测、特征金字塔网络、图像分割、Prompt驱动分割、Vision_Transformer、Focal_Loss
- 实体页（entities/）新建 13 个：R-CNN、YOLO、SSD、ResNet、SENet、R-FCN、FPN、MobileNet、COCO数据集、Mask_R-CNN(medium)、SAM、ViT(medium)、CLIP(medium)
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-29 ingest | DPP + SVD + 生成式AI + 优化器 + PyTorch模板（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，Cubox 文件均为 stub 无 Annotations 高亮
- 来源页（sources/）：
  - DPP行列式点过程.md (high) — DPP 多样性采样/L-Ensemble/Cholesky 贪婪算法（Cubox 无高亮）
  - 机器学习中SVD总结.md (high) — EVD/SVD 原理推导应用，面试向（Cubox 无高亮）
  - 浅入浅出_生成式AI.md (high) — 李宏毅生成式AI导论笔记（Cubox 无高亮）
  - 梯度下降优化器可视化解释.md (high) — 5 种优化器对比（Cubox 无高亮）
  - PyTorch训练代码模板.md (high) — 9 步训练模板（Cubox 无高亮）
- 概念页（concepts/）新建 11 个：Cholesky分解与DPP、行列式与多样性采样、特征值分解、奇异值分解SVD、矩阵分解方法(medium)、Transformer架构、大模型训练三阶段、Prompt工程方法、梯度下降优化器、早停EarlyStopping、PyTorch训练循环
- 实体页（entities/）新建 1 个：Adam优化器
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全；矩阵分解方法标 medium（全文仅列举多数未展开）
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-26 ingest | DiT + OCR增强 + PyTorch增强 + Attention复杂度 + Normalization（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - DiT_扩散模型与Transformer.md (high) — DiT 详解（Cubox 无高亮）
  - OCR的有效数据增强.md (high) — OCR 增强实战（Cubox 3 处高亮：工具库、形态学、噪声，已标重点）
  - PyTorch图像增强方法总结.md (high) — 13 个 torchvision 增强（Cubox 无高亮）
  - Attention复杂度解析与改进方向.md (high) — 注意力复杂度与 FlashAttention（Cubox 无高亮）
  - Normalization方法总结_BN_LN_IN_GN.md (high) — BN/LN/IN/GN 对比（Cubox 无高亮）
- 概念页（concepts/）新建 11 个：扩散模型、Latent_Diffusion、Patchify、adaLN_Zero、OCR数据增强、torchvision图像增强、自注意力复杂度、FlashAttention、Normalization方法对比、Batch_Normalization
- 实体页（entities/）新建 3 个：DiT、Albumentations、FlashAttention
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-26 ingest | RAG从入门到精通系列1-5（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - RAG基础_索引检索生成.md (high) — 系列1：Indexing/Retrieval/Generation 基础（Cubox 无高亮）
  - RAG查询翻译_Query_Translation.md (high) — 系列2：Multi-Query/RAG Fusion/Decomposition/Step-back/HyDE（Cubox 无高亮）
  - RAG路由_Routing.md (high) — 系列3：Logical/Semantic Routing（Cubox 无高亮）
  - RAG查询构造_Query_Construction.md (high) — 系列4：自然语言转结构化查询（Cubox 无高亮）
  - RAG索引进阶_Indexing.md (high) — 系列5：Multi-representation/RAPTOR/ColBERT（Cubox 3 处高亮，已标重点）
- 概念页（concepts/）新建 11 个：RAG基础流程、Embedding与向量检索、向量数据库(medium)、Query_Translation、RAG_Fusion、HyDE、RAG_Routing、Query_Construction、Multi-representation_Indexing、RAPTOR索引、ColBERT
- 实体页（entities/）新建 3 个：LangChain(medium)、Qdrant(medium)、ColBERT
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-29 ingest | AI-Native Infra + AI Infra 系统设计 + PyTorch代码段 + RL Infra全景 + 智能体能力金字塔（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - AI-Native的Infra演化路线L0到L5.md (high) — L0-L5 能力成熟度模型（Cubox 无高亮）
  - 入局AI_Infra系统设计与挑战.md (high) — AI Infra vs 传统 Infra 全拆解（Cubox 无高亮）
  - PyTorch常用代码段合集.md (high) — 5 大类代码段 + Tips（Cubox 无高亮）
  - RL_Infra行业全景.md (high) — RL 环境/RLaaS/数据（Cubox 高亮 1 处：Mechanize 复制训练，已标重点）
  - RL环境与智能体能力金字塔.md (high) — 智能体能力金字塔（Cubox 无高亮）
- 概念页（concepts/）新建 17 个：AI-Native_Infra、L0-L5能力成熟度模型、Result-as-a-Service、模型并行、CUDA_Graph、KV_Cache、连续批处理、通信计算重叠、Label_Smoothing(medium)、Mixup训练(medium)、学习率调度、RL环境、RLaaS、复制训练、RLVR、智能体能力金字塔、接地气Groundedness
- 实体页（entities/）新建 5 个：PyTorch、vLLM、Mechanize、Fireworks_AI、Surge_AI；更新 1 个：Megatron（追加来源）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-06-26 ingest | RAG文本切分系列 Level 1-4（5 篇，基于全文）
- 本批次 5 篇文章，全文均来自 tmp/Cubox-批量导出文章-所有收藏-205 收藏-全文/，高亮参考对应 Cubox 文件 Annotations
- 来源页（sources/）：
  - RAG文本切分_字符切分.md (high) — Level 1 字符切分基础 + 五层级框架（Cubox 无高亮）
  - RAG文本切分_递归字符切分.md (high) — Level 2 递归字符分割（Cubox 无高亮）
  - RAG文本切分_token优化.md (high) — Level 2 token 优化（Cubox 无高亮）
  - RAG文本切分_JSON文档切分.md (high) — Level 3 JSON 文档切分（Cubox 无高亮）
  - RAG文本切分_语义切分.md (high) — Level 4 基于向量模型的语义切分（Cubox 高亮 2 处：语义切分原理、梯度方法，已标重点）
- 概念页（concepts/）新建 7 个：文本切分五层级、字符切分、Chunk_Size与Overlap、递归字符切分、Token切分优化、文档结构切分、语义切分
- 实体页（entities/）新建 1 个：LlamaIndex(medium)；更新 1 个：LangChain（追加文本切分能力与来源）
- 已更新 wiki/index.md
- 全部内容基于全文，未使用模型自身知识补全
- 跳过：无（5 篇全文均有实质内容）

## 2026-07-01 lint | Tag 体系清洗与梳理（wiki/sources 与 wiki/entities 全量标准化）
- 依据 AGENTS.md 与 TheSchema.md 确立的正交解耦架构原则（全局统一领域主题 Tag + Frontmatter/目录区分知识类型载体），完成 wiki/sources 与 wiki/entities 下全部文档的 Tag 与元数据标准化治理。
- 修复 sources 目录下 2 篇缺失 Tag 的页面：
  - 别再误会MCP了辟谣指南.md -> AI-Agent/tools
  - 从代码生成到自主决策_Coding驱动的自我编程Agent.md -> AI-Agent/coding
- 结构化重构并补全 entities 目录下 25 篇旧版无 Frontmatter（仅含 blockquote 元数据）实体页：
  - 为所有 25 篇实体规范化构建 YAML Frontmatter（title, type: entity, tags, summary, sources, created, updated, confidence），并完全继承或收敛到标准主题 Tag 分支下（包括 RAG/embedding, RAG/retrieval, RAG/chunking, AI-Agent/tools, DeepLearning, Life 等）。
- 审计确认：当前 wiki/sources（191 篇）与 wiki/entities（137 篇）共 328 篇文档 100% 拥有标准合规的 YAML Frontmatter 与正确的层次化领域 Tag，实现全域检索互通无死角。

## [2026-08-03] ingest | Clippings/DeepSeek Agent开发岗三面，再面一轮就offer啦！！！.md + Clippings/快手data agent一面，我裂开了！！！.md -> wiki/sources/（+ 更新上下文工程、Harness Engineering、Agent 三层记忆体系、Agent 完整轨迹评估）

## [2026-08-03] ingest | Clippings/月之暗面 Agent开发岗，凉凉！！！.md + Clippings/高德地图AI应用开发岗一面，我跪了！！！.md -> wiki/sources/（+ 更新 Agent 三层记忆体系、渐进式披露、RRF、文档结构切分、重排序）

## [2026-08-03] ingest | Clippings/美团AICoding面试，跪了！！！.md + Clippings/读：读代码前先跑的五个 git 命令 - 暗无天日.md -> wiki/sources/（+ 新建 Git 仓库历史诊断；更新 HITL、Agent 完整轨迹评估、Harness Engineering）

## [2026-08-11] ingest | Clippings/emails/dailydoseofds/2026-08-10_Cross-model-KV-cache-transfer-in-LLM-families_19febef2c6003814.md -> raw/articles/2026-08-10_Cross-model-KV-cache-transfer-in-LLM-families_19febef2c6003814.md -> wiki/sources/2026-08-10_Cross-model-KV-cache-transfer-in-LLM-families_19febef2c6003814.md (+ 新建 概念_跨模型KV缓存转换；更新 概念_KV_Cache)

## [2026-09-17] prune/merge | low-frequency entities governance
- Pruned low-value entities: 实体_dufte.md, 实体_rank_bm25.md, 实体_DEITA.md, 实体_MoDS.md
- Migrated concepts: 实体_DiT.md -> 概念_DiT.md, 实体_Kimi_Delta_Attention.md -> 概念_Kimi_Delta_Attention.md
- Merged & deduplicated: 实体_uv.md -> 概念_uv包管理器.md, 实体_gpt-oss.md -> 实体_OpenAI.md
- Enhanced backlinks: 实体_FastAPI, 实体_OpenAI, 实体_Gemini
- Synchronized wiki/index.md and updated link graph

## [2026-09-22] ingest | raw/articles/Laya 开源：比Jev快4倍！421M 参数，33 毫秒完成 System 1 决策.md -> wiki/sources/Laya开源_421M参数33毫秒System1决策.md (+ entities/实体_Laya, entities/实体_Jev, concepts/概念_RLCD校准决策强化学习, concepts/概念_Decision_Model_专用判断模型)
