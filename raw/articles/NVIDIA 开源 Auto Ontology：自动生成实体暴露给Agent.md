---
title: "NVIDIA 开源 Auto Ontology：自动生成实体暴露给Agent"
source: "https://mp.weixin.qq.com/s/IWenqgvP2isfRskbANznFQ"
author:
  - "[[AI工程化]]"
published:
created: 2026-11-30
description:
tags:
  - "clippings"
---
winkrun AI工程化 *2026年11月29日 19:55*

NVIDIA 开源了 Auto Ontology。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/rY5icXvTTrJ9VLgO4aibGZNGRclSDXoF1OB0wsG7ic3G8Bbhn8V5Q1UDMgyv670iadmlNfuFPNcEpPAywpagCLNHYqp5hKVUQWJIybzJIJaqOAM/640?wx_fmt=jpeg#imgIndex=0)

它可以从企业元数据自动生成一版本体，再通过 MCP、CLI、API 暴露给 agent。

本体要回答六个问题：业务概念是什么意思、存在哪张表、怎么连、怎么算、来自哪里、能不能信。它在 BIRD-Interact 和 BEAVER 两个 text-to-SQL 交互评测上排第一，该评测测的是模糊输入和脏乱大库上的问答准确率。

问题越模糊、数据源越杂、定义越冲突、模型上下文越装不下整本文档，用户越用业务词提问，本体越有用。相反，如果只有一个建模良好的数据源和一组固定问题，直接写 SQL 就够了。

工作分两段。生成阶段读表、列、键、视图、查询历史，给表和列做向量索引，profile 值，找外键候选和桥表，写列描述，给术语分组，推断链接需要数据确认。不是全交给模型瞎猜，有的步骤是 SQL 和规则，有的才调模型，架构文档里有明确标注。输出放在 Postgres 加 pgvector 里，按 Apache Ossie 的 YAML 导入导出。一次 Wide World Importers 的编译产出 31 个术语。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/rY5icXvTTrJicRE6SVOM13wFYgWIOibKTd18MpwJWxJm7ET1GyF88wj8yx4ueicts5WZ7xtIRU9Y05PXuIwJZeUul2jhEFiaxGwc9cKRT2cJNu7k/640?wx_fmt=png#imgIndex=1)

回答阶段是一个循环，agent 每次只选一个工具。retrieve 按语义和名称搜概念、列、指标和 join 路径；run\_sql 先查存储值或测试草稿，执行前把表名、列名跟 catalog 对照；submit 交最终查询和解释，出错回给模型修。每个答案都带 SQL 和步骤，chat 里能看原始行、下载 CSV、看图表。除了可选的预测功能走 predict，这几个工具本身不调语言模型。达到工具调用上限还没有一个被接受的查询，agent 会直接报告这个问题答不了。

回答前会先走 check\_answerable 判断本体是否覆盖这个问题。比如问广告支出回报率，覆盖度 0.5，没有术语覆盖 ad spend，agent 直接说明数据里没有广告支出，询问换问题或接其他数据源。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/rY5icXvTTrJ98f5bJ8j5UDnfFVBsicab6QpH495swX3X3sUfk7FygS80NFomGrlgJdotLtY9A3jichwo986XjR7u6mDU5R6LnJ9Y5A8dwwGOn0/640?wx_fmt=png#imgIndex=2)

部署由几个服务组成：Next.js 前端和 API 网关在 3000，FastAPI 后端在 3001，ingestion 服务在 3002，MCP server 在 3003，Postgres 加 pgvector 存数据。3001 和 3002 建议放内网，ingestion 接口本身没有鉴权。连接凭证可选放 HashiCorp Vault。

模型分四个角色，默认走 NVIDIA NIM：REASONING 和 NON\_REASONING 用 nemotron-3.5-lightning-30b-a3b，EMBED 用 embed-1b，RERANK 用 rerank-8b。也能换成自托管 NIM 或任意 OpenAI 兼容端点。连接器支持 11 种，包括 PostgreSQL、MySQL、Databricks、Snowflake、ClickHouse、Trino、BigQuery 等，DuckDB 和 SQLite 只能走连接串，许可证 Apache 2.0。

对接 agent 有三种方式。

MCP server 是只读工具，包括 check\_readiness、search\_terms、get\_term、check\_answerable、ask\_question 等，每个用户要先登录，调用带该用户的权限，Cursor 和 Claude Desktop 都能接。

REST API 走 POST /api/chat/completions，用 x-api-key 认证，返回 SSE 流，result 事件带答案和 sql\_code。

另外提供三个 agent skill，分别管安装、建模认证、提问验证。

维护机制上，认证修正和用法会折回本体。每次编译除了语义外键的 join 会重新选择，其余人工编辑都会保留。

简单Docker Compose 加一个 NVIDIA API key 就能跑起来，感兴趣的可以试试。

项目地址：https://github.com/NVIDIA/auto-ontology

关注公众号回复“进群”入群讨论

**微信扫一扫赞赏作者**

精品项目 · 目录

复制 LaTeX 公式