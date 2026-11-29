---
type: "source"
tags:
  - "AI-Agent/coding"
  - "AI-Agent/multi-agent"
  - "Skill/python"
summary: "Daily Dose of DS 演示如何利用智能体测试智能体（Testing Agents using Agents）：基于 CrewAI（构建 Travel Planner 被测智能体）、LangWatch Scenario（框架无关的仿真评测管线）与 PyTest（`uv run pytest`），通过被测 Agent、User Simulator Agent 与 Judge Agent 三角色多轮交互仿真，精准暴露被测 Agent 未主动追问隐式约束（如目的地距离 <4 小时）的逻辑漏洞。"
sources:
  - "raw/articles/2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md"
updated: "2026-11-29"
---

# How to test Agents using Agents

## 来源信息
- **标题**：How to test Agents using Agents
- **来源**：Daily Dose of DS (`avi@dailydoseofds.com`)
- **原邮件主题**：How to test Agents using Agents（文章序号 `1a21f0be136fb132:1`）
- **发布日期**：2026-11-27
- **内容层级**：`email_fallback`
- **关联课程与文档链接**：
  - [Daily Dose of DS - LLMOps Crash Course Part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/)
  - [LangWatch Scenario Documentation](https://scenario.langwatch.ai/)

---

## 核心要点

### 1. 为什么需要“用 Agent 测试 Agent”（Agent-Based Simulation Testing）
- **传统软件测试的失效**：传统单元测试依赖于固定的输入（Fixed inputs）和精确匹配的预期输出（Exact outputs）。但大模型智能体（Agents）使用自然语言进行多轮交流，不存在唯一“标准正确”的字符串回复（No single "correct" response）。
- **仿真测试核心范式**：通过引入其他智能体分别扮演**模拟用户（Simulating Users）**和**评估裁判（Judges）**，在动态多轮交互中完成对目标智能体的端到端行为测试（参见 [[concepts/概念_Agent完整轨迹评估|Agent 完整轨迹评估]] 与 [[concepts/概念_LLM应用评估体系|LLM 应用评估体系]]）。
- **开源技术栈组成**：
  1. **CrewAI**：用于被测智能体的编排与构建（Agent orchestration）；
  2. **LangWatch Scenario**：框架无关（Library-agnostic）、基于仿真的开源 Agent 测试与评测管线框架（[scenario.langwatch.ai](https://scenario.langwatch.ai/)）；
  3. **PyTest**：作为底层的标准测试运行器（Test runner）。

![](https://substackcdn.com/image/fetch/$s_!Tw5X!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff93849be-1746-4083-bb52-b6c875791a0d_1264x1108.gif)
> 图 1：使用 LangWatch Scenario 进行“以 Agent 测 Agent”的三角色交互仿真流程

---

### 2. 三角色仿真测试架构（Three-Agent Testing Pipeline）
整个自动化评测流水线由三个核心步骤与三类智能体角色构成：
1. **定义三个智能体（Define three Agents）**：
   - **被测智能体（The Agent you want to test）**：待检验业务逻辑与交互质量的目标系统（如本文示例中的 `Travel Agent`）；
   - **用户模拟器智能体（User Simulator Agent）**：模仿真实人类用户（Acts like a real user）发起提问并与被测 Agent 进行多轮对话；
   - **裁判智能体（Judge Agent）**：基于自然语言指定的评估准则（Criteria specified in natural language）对整段对话交互进行评判（参见 [[concepts/概念_LLM_as_a_Judge校准|LLM-as-a-Judge 校准]]）。
2. **多轮交互仿真（Interaction）**：让被测智能体与 User Simulator Agent 自主开展对话交互。
3. **准则评判（Evaluation）**：对话结束后，由 Judge Agent 依据预设准则对完整交互记录进行裁决。

---

### 3. 四步代码实现闭环（CrewAI + LangWatch Scenario + PyTest）

#### 第一步：定义被测业务智能体（Define Planner Crew）
使用 **CrewAI** 构建一个旅行规划智能体（**Travel Planner Agent**），接收用户查询并返回：
- 旅行目的地建议（Travel suggestions）；
- 简要行程安排（A brief itinerary）；
- 预估预算（An estimated budget）。

![](https://substackcdn.com/image/fetch/$s_!hnjI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd66330f0-f244-4d5b-b5ef-371d6b35117d_680x639.png)
> 图 2：使用 CrewAI 定义 Travel Planner Agent 及其输出职责

#### 第二步：配置 Scenario 测试适配器（Configure Crew for testing）
由于 LangWatch Scenario 是与具体 Agent 框架解耦（Library-agnostic）的测试库，需将被测 Agent 封装为标准适配器类：
- 继承自 Scenario 提供的 **`AgentAdapter`** 基类；
- 实现 **`call()`** 方法：接收对话输入（Input）并返回智能体的输出（Output）。

![](https://substackcdn.com/image/fetch/$s_!NIod!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Feee1a697-5abd-44d2-8c64-650a561a4d55_680x464.png)
> 图 3：继承 `AgentAdapter` 并实现 `call()` 方法以接入 LangWatch Scenario 测试管线

#### 第三步：编写仿真测试用例（Define test via `scenario.run`）
在测试脚本中调用 **`scenario.run`** 方法编排并驱动仿真对话与自动评估：
- **`name` 参数**：指定该测试用例的名称；
- **`description` 参数**：描述该测试场景的背景与目标；
- **`agents` 参数**：传入参与仿真的三个智能体实例：
  1. `Travel Agent`（被测智能体）；
  2. `User Simulator Agent`（模拟真实用户）；
  3. `Judge Agent`（按自然语言准则评估对话的裁判）。

![](https://substackcdn.com/image/fetch/$s_!0aNc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd45bd3ed-1345-47f7-8aed-e2eecd1d6bba_680x595.png)
> 图 4：使用 `scenario.run` 配置测试名称、场景描述以及 Travel / User Simulator / Judge 三个智能体

#### 第四步：运行 PyTest 与隐性交互缺陷定位
使用 [[concepts/概念_uv包管理器|uv]] 执行 PyTest 测试脚本：
```bash
uv run pytest -s test_travel_agent.py
```
- **失败判定与根因发现**：如测试运行结果所示，**Judge Agent 将该次运行判定为失败（Failed run）**——原因是裁判准则中明确要求确认“推荐目的地距离是否在 **4 小时车程以内（<4 hrs away）**”，但由于模拟用户在初始提问中未提供出发地位置，且被测 Travel Agent 也未主动追问，导致无法判断目的地距离是否满足 `<4 hrs away` 的硬性标准。
- **闭环修复路径**：仿真测试精准暴露了被测 Agent 在需求澄清上的缺口（Gap）。开发者随后即可通过修改被测 Agent 的系统提示词（Prompting the Agent），强制要求其**在用户未指明位置时主动反问出发地（Ask for the location if the user did not specify it）**，从而形成“仿真测试 -> 暴露多轮交互盲区 -> 提示词/逻辑修复”的工程闭环。

![](https://substackcdn.com/image/fetch/$s_!uPNI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F90083405-8782-488e-8bed-1752d17a9167_1666x592.png)
> 图 5：`uv run pytest -s test_travel_agent.py` 执行输出——Judge Agent 因无法验证目的地距离 `<4 hrs away` 判定测试失败，暴露被测 Agent 未主动追问用户出发地的缺陷

---

## 关联概念与实体

- **关联概念**：
  - [[concepts/概念_Agent完整轨迹评估|概念_Agent完整轨迹评估]]
  - [[concepts/概念_LLM应用评估体系|概念_LLM应用评估体系]]
  - [[concepts/概念_LLM_as_a_Judge校准|概念_LLM_as_a_Judge校准]]
  - [[concepts/概念_多智能体协调|概念_多智能体协调]]
  - [[concepts/概念_uv包管理器|概念_uv包管理器]]

> 📎 **物理文献**：[[raw/articles/2026-11-27_How-to-test-Agents-using-Agents_1a21f0be136fb132.md]]
