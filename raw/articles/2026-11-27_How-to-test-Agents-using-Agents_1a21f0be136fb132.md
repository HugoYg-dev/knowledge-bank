---
title: " How to test Agents using Agents "
source_key: "dailydoseofds"
email_subject: "​How to test Agents using Agents"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Fri, 27 Nov 2026 22:06:41 +0000"
email_id: "1a21f0be136fb132"
article_id: "1a21f0be136fb132:1"
published: "2026-11-27"
content_tier: "email_fallback"
tags: []
---

#  How to test Agents using Agents 

- **邮件来源**: dailydoseofds
- **原邮件主题**: ​How to test Agents using Agents
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Fri, 27 Nov 2026 22:06:41 +0000
- **邮件 ID**: 1a21f0be136fb132
- **文章 ID**: 1a21f0be136fb132:1
- **内容层级**: email_fallback

---

## [**How to test Agents using Agents**](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)

Traditional testing relies on fixed inputs and exact outputs. But agents speak in language, and there’s no single “correct” response.

That’s why we test Agents using other Agents by simulating Users and Judges.

Today, let’s understand Agent Testing by building a pipeline to test Agents with other Agents using Scenario.

Our open-source tech stack:

  * CrewAI for Agent orchestration.
  * LangWatch Scenario to build the eval pipeline.
  * PyTest as the test runner.

Here’s what the process looks like:

![](https://substackcdn.com/image/fetch/$s_!Tw5X!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff93849be-1746-4083-bb52-b6c875791a0d_1264x1108.gif)   
---  
  
1) Define three Agents:

  * The Agent you want to test.
  * A User Simulator Agent that acts like a real user.
  * A Judge Agent for evaluation.

2) Let your Agent and User Simulator Agent interact with each other.

3) Evaluate the exchange using the Judge Agent based on the specified criteria.

Let’s implement this!

* * *

#### **Define Planner Crew**

For this demonstration, let’s build a Travel Planner Agent using CrewAI.

It will accept a user query and respond with travel suggestions, a brief itinerary, and an estimated budget.

![](https://substackcdn.com/image/fetch/$s_!hnjI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd66330f0-f244-4d5b-b5ef-371d6b35117d_680x639.png)   
---  
  
#### **Configure Crew for testing**

In the Scenario library, your Agent class should:

![](https://substackcdn.com/image/fetch/$s_!NIod!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Feee1a697-5abd-44d2-8c64-650a561a4d55_680x464.png)   
---  
  
  * Inherit from the AgentAdapter class.
  * Define a `call()` method that takes the input and returns the output.

#### **Define test**

Finally, in our test, we simulate a conversation b/w Travel Agent and User Simulator Agent using the `scenario.run` method.

After the exchange, a Judge Agent evaluates it using the specified criteria. LangWatch Scenario orchestrates everything!

![](https://substackcdn.com/image/fetch/$s_!0aNc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd45bd3ed-1345-47f7-8aed-e2eecd1d6bba_680x595.png)   
---  
  
  * We specify a name for this test (the `name` parameter).
  * We specify that this test is about (the `description` parameter).
  * We specify the agents involved.
    * Travel Agent: The Agent we want to test.
    * User Simulator Agent: The Agent that will mimic a real user.
    * Judge Agent: The Agent that will evaluate the conversation based on the criteria specified in natural language.

Finally, we run the test as follows: `uv run pytest -s test_travel_agent.py`

![](https://substackcdn.com/image/fetch/$s_!uPNI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F90083405-8782-488e-8bed-1752d17a9167_1666x592.png)   
---  
  
As depicted above, the Judge Agent declared it a failed run since it cannot be determined if the location is <4 hrs away, but this was specified in the criteria when we declared the Judge Agent.

Testing revealed a gap, and we can fix this by prompting the Agent to ask for the location if the user did not specify it.

And that’s how you can build pipelines for Agent testing.

The LangWatch Scenario open-source framework orchestrates this process. It is a library-agnostic Agent testing framework based on simulations.

[**Here’s the documentation →**](<https://scenario.langwatch.ai/>)

Thanks for reading!
