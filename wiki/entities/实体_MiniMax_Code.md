---
type: "entity"
tags: ["AI-Agent/coding"]
summary: "MiniMax 开源的编程智能体系统，首创 PTC 沙盒过滤、Window Freeze 与 Bunny 协调者架构，在保证高任务完成率的同时降低 57% Token 消耗。"
sources: ["wiki/sources/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md"]
updated: "2026-12-17"
---

# 实体：MiniMax Code

## 基本信息

- **开发者**：[[entities/实体_MiniMax|MiniMax]]
- **开源协议**：MIT
- **产品形态**：CLI 终端工具与桌面端应用，支持接入 Zed、JetBrains、Neovim 的 ACP 服务
- **定位**：开源全功能编程智能体外壳（Harness），不绑定特定模型

---

## 核心架构与工程创新

1. **Efficiency 目标函数**：围绕 $\text{Efficiency} = \frac{\text{交付的有效工作}}{\text{付出的稀缺成本}}$ 设计，分为 Token Efficiency、Attention Efficiency 与 Leverage Efficiency 三层。
2. **Token Efficiency 五大精简机制**：
   - **Tool Search（按需加载）**：高频常用工具常驻，外部 MCP 工具仅保留简短目录，运行时动态检索，工具常驻 Token 降低 23 倍；
   - **PTC（程序化工具调用）**：内置 QuickJS 沙盒，模型编写 JavaScript 脚本一次性完成跨文件搜索与条件过滤，就地消化海量原始输出；
   - **Window Freeze（前缀缓存保活）**：字节级冻结系统提示词与工具列表，增量变动统一尾部追加，缓存未命中率降低 95% 以上；
   - **60% 提前历史压缩**：在窗口 60% 即启动后台摘要，重点保留通畅命令与排错教训，完整流水写入本地日志随时可回溯；
   - **网页/桌面轻量观察**：网页端抽取交互骨架并配合批处理脚本，桌面端仅回报控件语义差异（Semantic Diff）。
3. **Attention Efficiency 与 Bunny 主管**：
   - 引入 **Bunny** 主管（Coordinator + Worker 模式），拆解任务并跟盯进度，支持 `/btw` 终端旁路即时问答；
   - 独立维护外置 500-token 规矩账本，任务下发时自动夹带，规避长会话目标漂移；
   - 多智能体协作采用“大带小”（M4 总管 + Flash 工蜂）模式，成本节约 55%~77% 且精度不降。
4. **Leverage Efficiency 与生态**：
   - 开源自研工程技能库 `mcode-stack`；
   - 提出 **Mini Apps** 模式，为人机协同分别提供可视化交互入口与 AI 工具接口。

---

## 关联

- [[wiki/sources/MiniMax Code 今日开源：省 57% token、不绑定模型... 附技术报告解读.md]]（唯一来源）
- [[concepts/概念_Harness_Engineering_宿主编排工程|概念_Harness_Engineering_宿主编排工程]]
- [[concepts/概念_上下文工程|概念_上下文工程]]
- [[concepts/概念_PTC_程序化工具调用|概念_PTC_程序化工具调用]]
- [[entities/实体_MiniMax|实体_MiniMax]]
- [[entities/实体_Claude_Code|实体_Claude_Code]]
