---
type: "source"
tags: ["AI-Agent/skill", "AI-Agent/context-engineering"]
summary: "鸭哥探讨如何将 Context Infrastructure 从个人扩展至团队：通过“共享池 + 个人 INDEX + baseline INDEX + Heartbeat 定期扫描 + 引用变更 Review”四部件机制，在不设中央审核与不强求唯一权威版本的前提下，以空间维度的稳定性筛选并沉淀团队共识。"
sources: ["raw/articles/团队中共享 AI skills 的原则与方法.md"]
updated: "2026-12-03"
---

# 团队中共享 AI skills 的原则与方法

## 来源信息
- **标题**：团队中共享 AI skills 的原则与方法
- **作者**：[[entities/实体_鸭哥|鸭哥]]
- **发布时间**：2026-04-23
- **原文链接**：[yage.ai](https://yage.ai/share/team-context-infrastructure-20260423.html)

---

## 核心要点

1. **团队共享 AI Skill 的核心矛盾**：
   - Skill 系统在个人层面之所以有效，在于它承载了个人化的判断、口径理解与分析习惯，从而让 AI 输出超越通用均值（non-consensus）的分析；一旦去掉个性化，skill 便退化为通用文档。
   - 但若将所有人的个性化 skill 直接合并到一个共享目录，同一张表或同一个指标（如活跃用户按 7 天还是 30 天计算）的不同定义会相互冲突，导致 Agent 行为混乱。
   - 传统“基础库 + 个人扩展”或“专人中央审核”及数据工程中的 semantic layer 均受限于同一个隐含假设——**团队知识最终必须收敛成一份唯一权威版本**，在缺乏专职平台团队维护的组织中往往难以为继。

2. **范式转换：放弃唯一权威版本，让共识自然浮现**：
   - 允许团队成员各自维护自己的 skill 集合，允许内容重复甚至相互矛盾；只要大家能看到彼此的 skill，并由 AI 定期跨人比对重合与分叉，真实使用的重合部分自然会沉淀为事实共识。

3. **团队 Context Infrastructure 的四大核心部件**：
   - **共享池与个人 INDEX（存用分离 + [[concepts/概念_渐进式披露|渐进式披露]]）**：所有人将自己的 skill 放入同一共享空间（如 Git 仓库下每人独立子目录），允许矛盾共存；每个人的 Agent 仅加载其个人 `INDEX` 中引用的条目，把 skill 系统的渐进式披露边界从“每次任务按需”扩展到“每个人按需”，确保个人 Agent 行为可控。
   - **baseline INDEX（非强制默认起点）**：为新成员提供团队推荐的默认 skill 集合（类似 `oh-my-zsh` 或 `vim-sensible`），可由负责人或轮值维护，但不强制使用，成员可自由修改本地 `INDEX`。
   - **Heartbeat（AI 定期跨人扫描）**：AI 定期遍历共享池，通过语义检索或字符串匹配识别讨论同一张表、指标或分析模式的 skill 并构建相关性图；发现高度重合与分歧时仅向相关作者发送提示，不做强制合并。由此驱动两种积累动力：个人主动借鉴优化，以及负责人将已形成事实共识的高重合条目升格进 `baseline INDEX`。
   - **跨人引用变更 Review（两档风险分级）**：针对 `INDEX` 中以相对路径直接引用他人文件（而非复制副本）的场景，AI 基于 `git log` / `git diff` 定期检查源文件变更并分两档通知：
     - *低风险*（success criteria 未变，仅补充踩坑或 workaround）：在日报中附带提醒；
     - *高风险*（skill 膨胀拆分、原文件承载范围缩小，以及 `baseline INDEX` 的任何改动）：通过邮件或强通道主动提醒更新 `INDEX` 引用。

4. **Skill 不是代码：优化启发性而非 DRY**：
   - 代码复用（DRY）优化的是机器层面的一致性与维护成本，而 skill 本质是 prompt，多个人微调出不同版本不会产生接口不兼容或技术债，反而保留了跨业务线分析所需的多种视角；因此 skill 间关系应优化的是**人的启发性**。

5. **Context Infra 岗位与“空间维度稳定性”统一原理**：
   - 类似 Platform Engineering 的演化，团队可能需要少量人员负责设定 heartbeat/review 节奏、编写 meta-skill 判断重合与风险、审批合并建议并引导 `baseline INDEX` 演化（核心难点在于组织 adoption 而非技术）。
   - 本质上，本文与前作《Context Infrastructure》遵循同一机制——**以稳定性筛选 axiom**，只是前作采用**时间维度**的稳定性（同一人跨时间反复出现的判断），本文采用**空间维度**的稳定性（不同人独立写出的相同内容）。

---

## 关联概念与实体

- **关联概念**：[[concepts/概念_渐进式披露|渐进式披露（Progressive Disclosure）]]、[[concepts/概念_上下文工程|上下文工程]]
- **关联实体**：[[entities/实体_鸭哥|鸭哥]]

---

> 📎 **物理文献**：[[raw/articles/团队中共享 AI skills 的原则与方法.md]]
