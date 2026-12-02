---
type: concept
tags:
- AI-Agent/skill
- AI-Agent/coding
summary: LLM Wiki 是由 Andrej Karpathy 提出的一种全新知识管理范式，旨在颠覆传统 RAG “临时抱佛脚”模式，强调在知识摄入（Ingest）阶段即完成信息的结构化与编译。
aliases:
- LLM Wiki
- LLM Wiki 范式
- 概念_LLM_Wiki范式
sources:
- wiki/sources/Claude Code与Obsidian飞书知识库搭建实践.md
- wiki/sources/Karpathy推文引发的LLM_Wiki知识库搭建实践.md
- wiki/sources/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践.md
- wiki/sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍.md
- "wiki/sources/Agent时代，RAG怎么选？这份指南一次讲清！.md"
updated: '2026-12-02'
---

# 概念：LLM Wiki 范式

## 定义

**LLM Wiki** 是由 [[entities/实体_Andrej_Karpathy|Andrej Karpathy]] 提出的一种全新知识管理范式，旨在颠覆传统 RAG（检索增强生成）“临时抱佛脚”的模式，强调**在知识摄入（Ingest）阶段即完成信息的结构化与编译**。

## 与传统 RAG 的深度对比

| 维度 | 传统 RAG | LLM Wiki |
|------|----------|----------|
| **核心思维** | “我有一堆文档，AI 现场帮我搜” | “AI 平时帮我编译好知识库，我随时用” |
| **处理时机** | **查询时（Query-time）** 临时检索与拼接 | **摄入时（Ingestion-time）** 预先结构化与关联 |
| **知识复利** | **无积累**：每次查询从零开始，搜完即散 | **高复利（Compounding）**：新知识在图谱中交叉引用与补充 |
| **存储形态** | 向量数据库（高维度，人类不可读） | 纯 Markdown（零基建依赖，[[entities/实体_Obsidian|Obsidian]] 可读与图谱可视化） |
| **冲突处理** | 检索到矛盾碎片易引发幻觉或逻辑断裂 | 在 Ingest 阶段主动发现、标注矛盾与维护一致性 |

## 三层经典架构（Karpathy 比喻）

1. **底层原始资料（Raw Sources）**：由笔记、剪藏、PDF 构成的只读层，保持绝对原貌（只读不改）。
2. **中间层维基（Wiki Layer - 编译产物）**：AI 提取要点、编写词条、建立概念间双向引用的结构化网络（由 LLM 维护）。
3. **顶层规则配置（Schema Layer - 构建配置）**：如 `CLAUDE.md`、`AGENTS.md` 与 [[concepts/概念_系统提示词四层架构|系统提示词四层架构]]，指导 AI 理解知识体系结构、格式与处理 SOP。

> **核心名言**：**"Obsidian 是 IDE，LLM 是程序员，Wiki 是代码库。"** AI 不是搜索引擎，而是知识库管理员。

## 四大核心闭环操作

1. **[[concepts/概念_Ingest入库闭环|Ingest（摄入）]]**：往 `raw/` 放入新文档，LLM 阅读全文、提炼要点、生成摘要、联动实体与概念，检查矛盾并同步索引与日志。
2. **Query（查询）**：阅读已编译 Wiki 输出解答，优质探究结果可回填为 Wiki 新页面。
3. **Index（索引）**：`index.md` 提供内容导向总目录，`log.md` 提供追加式流水。
4. **Lint（健康检查）**：定期体检矛盾、孤立节点、过时内容与占位符页面。

## 80 年知识管理思想谱系

- **1945 年**：[[entities/实体_Vannevar_Bush|Vannevar Bush]] 提出 [[concepts/概念_Memex_个人机电知识扩展系统|Memex]] 构想，开创“关联性路径”与个人知识设备视角。
- **1950 年代**：[[entities/实体_Niklas_Luhmann|Niklas Luhmann]] 打造 [[concepts/概念_卡片盒笔记法|卡片盒笔记法 (Zettelkasten)]]，通过 9 万张索引卡建立“对话伙伴”。
- **2026 年**：[[entities/实体_Andrej_Karpathy|Andrej Karpathy]] 引入 LLM 自动化维护，使知识库的记账与维基编织成本接近于零。

## 工程化演进：企业级 Coding Agent 落地（LiveX Wiki 实践）

淘宝直播互动团队将 LLM Wiki 范式引入复杂跨仓跨端业务研发，构建了面向 Coding Agent 的 **LiveX Wiki**，将个人知识编译扩展为受控团队工程体系：

- **“业务域—业务场景—共享知识”三层建模**：借鉴 OKF（Open Knowledge Format）轻量表达思想，以 Markdown 记录业务解释、YAML frontmatter 声明身份与依赖，以业务场景作为路由、核验与维护的最小单元。
- **回源核验与防漂移**：消费阶段采用“层次索引 + Agentic Search”，沿核心接口链最终回到源码与运行平台核验当前事实，明确“读到知识”与“核实实现”是两个不同的完成条件。
- **Git 受控演进**：通过仓库级 `AGENTS.md` 与 `MAINTENANCE.md` 固化规则，建立基于源码 diff 的知识自更新、定期全量自审查与独立候选分支评审发布门禁。
- **量化实证**：在两批基于历史真实需求的端到端生码测评中，较无知识库基线平均相对提升约 39.15%，较既有 RAG 向量知识库平均提升约 30.1%。

## 官方示范工程化：`knowledge-wiki` 与四阶段多 Agent 编译（Anthropic, 2026-11）

[[entities/实体_Anthropic|Anthropic]] 在 `claude-quickstarts` 开源的 [[entities/实体_knowledge-wiki|knowledge-wiki]]（运行于 Claude Managed Agents）将该范式进一步系统化为“写时编译”的 **Agent Knowledge 格式**：
- **四大事实固定机制**：按实体建页（YAML 归并别名）、双向链接（wikilinks）、`[source | as-of]` 来源与时间邮戳、`valid_to` 历史封存（不删旧值）与 `CONFLICT` 冲突明牌（不强行合并）。
- **四阶段编排流水线**：由 Lead Agent（`wiki-builder`，Sonnet 5.5）统筹，按顺序执行 Extract（25 并行 `wiki-extractor`）→ Resolve（1 个 `wiki-resolver`）→ Analyze（25 并行 `wiki-analyzer` 交叉核验，占总成本约 71.8%）→ Organize（1 个单线程 `wiki-organizer` 独占收口）。
- **基准与回本经济账**：在 Squarespace 并购 SEC 语料（2.8 MB）上，建库实跑花费 **$16.02**（基准均值约 **$19**），问答期 Claude Haiku 5.5 查 Wiki 得分 **91.9 ± 0.7**（单次 **$0.0056**），逼近 Sonnet 5.5 搜原文（**92.8 ± 0.5**，**$0.086**），单次成本暴降约 **15 倍**，约 **240 问**回本。
- **省 Token 排版与防呆闸机**：要求 `_index.md` 与长实体页前 60 行置入摘要以适配按行读取开销；问答阶段强制 `read_only` 只读挂载以防现场猜测污染知识库；同时明确四条工程红线（不适用于高频变动文档、Memory Store 单文件 100 KB 上限、最忙共享页约 5% 并发覆写丢行率、以及 Managed Agents 暂不支持 ZDR/HIPAA）。

## 来源与参考

- [[Karpathy推文引发的LLM_Wiki知识库搭建实践]]
- [[Claude Code与Obsidian飞书知识库搭建实践]]
- [[sources/基于 LLM Wiki、OKF 与 Git 的Agent知识库：淘宝直播互动团队的AI Coding实践]]
- [[sources/传统 RAG 要变天了？Anthropic 开源新范式：小模型答题逼近大模型，成本暴降 15 倍]]
- [[concepts/概念_RAG与LLM_Wiki对比]]