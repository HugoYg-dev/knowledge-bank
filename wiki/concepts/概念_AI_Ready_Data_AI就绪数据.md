---
type: concept
tags:
- CaseStudy/data-agent
summary: AI-ready data 是指经过系统化整理、使 AI 模型（特别是 NL2SQL 场景）能够可靠使用的数据底座，是 NL2SQL 可靠落地的第一性问题。
sources:
- wiki/sources/企业落地NL2SQL_AI-ready_data与小模型.md
- wiki/sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent.md
- "wiki/sources/谈一谈最近对于Data Agent的学习.md"
updated: '2026-12-02'
aliases:
- AI-ready data
- AI-ready Data
- AI就绪数据
- 概念_AI-ready_data
---

# 概念：AI-ready data

AI-ready data 是指经过系统化整理、使 AI 模型（特别是 NL2SQL 场景）能够可靠使用的数据底座，是 NL2SQL 可靠落地的第一性问题。

## 核心组成

AI-ready data 包含以下关键要素：

1. **元数据**：表/列的完整描述，包括字段类型、主外键关系
2. **业务语义**：字段别名词典、指标口径、实体映射（如 amt/dt/no 在不同库的不同含义）
3. **权限信息**：多租户/行列权限/审计配置
4. **样例 SQL**：历史查询样本，帮助模型对齐业务意图
5. **真实值示例**：字段中的实际枚举值，提升 Schema Linking 准确性

## M-Schema 格式

M-Schema 是 AI-ready data 的具体表示形式，在传统"表/列清单"基础上补充：

- 字段类型（int/varchar/date 等）
- 主键/外键关系
- 中文业务释义
- 真实值示例（如 status 字段的 "active"/"inactive"）

## 为什么重要

没有 AI-ready data，NL2SQL 面临：
- **业务语义缺席**：模型只能猜字段含义，生成错误 SQL
- **治理割裂**：能生成但不能执行（权限/合规限制）
- **幻觉高发**：模型填补语义空白导致结构/语义幻觉

## 自动本体编译（Auto Ontology 实践）

[[entities/实体_NVIDIA|NVIDIA]] 开源的 [[entities/实体_Auto_Ontology|Auto Ontology]] 将 AI-ready data 的构建进一步自动化为“企业本体编译”，要求本体明确回答六个问题：**业务概念是什么意思、存在哪张表、怎么关联、怎么算、来自哪里、能不能信**。其在编译期读取表/列/键/视图与历史查询，结合确定性 SQL/规则步骤与 LLM 推理生成向量索引、值分布画像、外键/桥表候选与术语分组，写入 Postgres + pgvector，并通过只读 MCP/API 暴露给 Agent。

## 关联

- [[企业落地NL2SQL_AI-ready_data与小模型]]
- [[sources/NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent]]
- [[entities/实体_Auto_Ontology|Auto Ontology]]
- [[概念_Text2SQL_自然语言转SQL]]
- [[概念_Schema_Linking_数据库模式联接]]
- [[概念_M_Schema_增强元数据模式]]