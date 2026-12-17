---
title: " How constrained decoding works "
source_key: "dailydoseofds"
email_subject: "How Constrained Decoding Works"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Mon, 07 Dec 2026 22:59:59 +0000"
email_id: "1a252bc45c676f4d"
article_id: "1a252bc45c676f4d:2"
published: "2026-12-07"
content_tier: "email_fallback"
dedup_status: "unique"
tags: []
---

#  How constrained decoding works 

- **邮件来源**: dailydoseofds
- **原邮件主题**: How Constrained Decoding Works
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Mon, 07 Dec 2026 22:59:59 +0000
- **邮件 ID**: 1a252bc45c676f4d
- **文章 ID**: 1a252bc45c676f4d:2
- **内容层级**: email_fallback
- **去重提示**: [DEDUP: unique]

---

## [**How constrained decoding works**](<https://www.dailydoseofds.com/llmops-crash-course-part-4/>)

An LLM generates text by assigning probabilities to the tokens that could come next and selecting one of them.

For applications that consume structured output, that selection also needs to follow a specific format. An API might require particular fields, accept only certain values, or expect a number where the model could otherwise produce a string.

Constrained decoding applies those requirements during token selection. The application supplies a schema, and the inference engine uses it to determine which tokens are permitted at each step.

The model continues to score tokens normally. The constraint engine filters those scores before sampling.

![](https://substackcdn.com/image/fetch/$s_!7pr7!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe969104c-4cfd-4329-a148-f4af3fbae069_2048x2048.jpeg) Regular decoding can still sample maybe, while constrained decoding keeps only open and closed and rescales them to 0.58 and 0.42.  
---  
  
In the example above, the model assigns probabilities to several possible values for a ticket’s status. The schema allows only `open` and `closed`.

With regular sampling, a candidate such as `maybe` can still be selected because the model assigned it a nonzero probability.

With constrained decoding, the engine removes that candidate from the sampling distribution. The remaining probabilities are rescaled to add up to one, and sampling happens among the permitted choices.

![](https://embed.filekitcdn.com/e/k7YHPN24SoxyM8nGKZnDxa/6pmsmyptxhtDUgpAmugGmq/email)   
---  
  
The implementation usually operates on logits, the model’s scores before they become probabilities. A token mask sets forbidden logits to negative infinity. Softmax then converts those scores into probabilities, assigning zero probability to the forbidden tokens.

Either permitted value can still be sampled. The constraint determines which choices are legal; their probabilities determine how likely each choice is.

#### Why the mask changes at every step

The permitted tokens also depend on how much of the response has already been generated.

For the prefix `{"status":`, the next part must provide a value. Once that value is complete, a closing brace can become legal. Applying the same mask throughout the response would block tokens that are needed later.

The constraint engine handles this by tracking the output’s position within a grammar, a representation of the structure the schema permits.

After each sampled token, it updates that position and produces the mask for the next step. This continues until the structure is complete.

Tokenisation makes this more involved than checking individual words. A value such as `"closed"` may span several tokens, while another token may contain punctuation alongside text. The engine must account for how the model’s actual vocabulary can continue the partial response.

![](https://substackcdn.com/image/fetch/$s_!ZxaC!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7278ee9f-0269-4f50-8d17-96e66c289725_2048x2048.jpeg) Each accepted token moves the grammar state, which changes the tokens allowed next.  
---  
  
#### Where the enforcement runs

For an application developer, the first implementation decision is where this enforcement runs.

A serving engine such as vLLM exposes structured-output options for schemas and grammars. The application passes its output requirements with the request, and the serving engine applies them during decoding.

A validator running after generation has a different role. It checks the returned payload, but it cannot influence which tokens the model already generated.

#### What the server can reuse

Inside the server, some constraint-processing work can be reused.

XGrammar, for example, compiles a grammar using the model’s tokenizer information. Requests using the same grammar can share that compiled representation. Each active request still needs its own matcher because its generated prefix, and therefore its permitted continuations, can differ.

Keeping the compiler alive across requests also preserves its compilation cache. Rebuilding it for every request adds preparation work that the server could have reused.

![](https://substackcdn.com/image/fetch/$s_!Udz9!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F88a29d21-5e73-4acb-9fe0-b8f033e73eb1_2048x2048.jpeg) Two requests share one compiled grammar, but each keeps its own prefix, matcher and next mask.  
---  
  
Mask generation itself can overlap model inference. Once the previous token has been accepted, the CPU can calculate the next mask while the GPU computes the next-token scores. Sampling waits until both are ready.

This is worth separating in a load test. A repeated schema exercises the compilation cache, while an unseen schema requires preparation. Token-generation latency then shows the cost of applying constraints throughout the response.

![](https://substackcdn.com/image/fetch/$s_!uZny!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fff408456-1523-415b-9c74-24acdbd6e2f2_2048x2048.jpeg) Mask generation adds latency when it runs after the GPU step and can overlap with it when both start from the accepted token.  
---  
  
* * *

The output still needs application-level validation.

A response containing `"status":"closed"` can satisfy the schema even when the actual ticket is open. Constrained decoding restricts the output’s structure and permitted values; it does not establish which value is supported by the input.

The schema should also allow missing or uncertain information when the task requires it. Otherwise, the model may have to choose a permitted value despite insufficient evidence.

Finally, a response interrupted by a token limit may contain only a valid prefix. The application needs to check completion and handle refusals before treating the payload as a usable result.

If you serve an LLM behind an API, the output schema is one of many production decisions you have to get right. Our 14-part LLMOps course covers the others, including decoding strategies in Part 4 and serving with vLLM in Part 14:

  * [**Read Part 1 on fundamentals of LLMOps here →**](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)
  * [**Read Part 2 on understanding the core building blocks of LLMs →**](<https://www.dailydoseofds.com/llmops-crash-course-part-2/>)
  * [**Read Part 3 on the key components of LLMs, focusing on the attention mechanism, architectures like transformers and mixture-of-experts, and the fundamentals of pretraining and fine-tuning →**](<https://www.dailydoseofds.com/llmops-crash-course-part-3/>)
  * [**Read Part 4 on decoding strategies, generation parameters, best practices, and the broader lifecycle of LLM-based applications →**](<https://www.dailydoseofds.com/llmops-crash-course-part-4/>)
  * [**Read Part 5 on context + prompt engineering from a system perspective, in-context learning, types of prompts, and different prompting techniques →**](<https://www.dailydoseofds.com/llmops-crash-course-part-5/>)
  * [**Read Part 6 on prompt versioning, defensive prompting, and techniques like verbalized sampling, role prompting, and more →**](<https://www.dailydoseofds.com/llmops-crash-course-part-6/>)
  * [**Read Part 7 on context engineering, covering context types, context construction principles, and retrieval-centric techniques for building high-signal inputs →**](<https://www.dailydoseofds.com/llmops-crash-course-part-7/>)
  * [**Read Part 8 on memory, dynamic, and temporal context in LLM systems, covering short and long-term memory, dynamic context injection, and common failure modes in agentic applications →**](<https://www.dailydoseofds.com/llmops-crash-course-part-8/>)
  * [**Read Part 9 on evaluation methods and approaches for LLM-based applications, primarily focusing on building a strong understanding of the fundamental concepts →**](<https://www.dailydoseofds.com/llmops-crash-course-part-9/>)
  * [**Read Part 10 on evaluation benchmarks in LLM applications, with task-specific methodologies, and the core tooling for evaluation of LLM apps →**](<https://www.dailydoseofds.com/llmops-crash-course-part-10/>)
  * [**Read Part 11 on evaluation of multi-turn systems, tool use evaluations, tracing, and red teaming →**](<https://www.dailydoseofds.com/llmops-crash-course-part-11/>)
  * [**Read Part 12 on LLM fine-tuning, parameter-efficient methods like LoRA and QLoRA, and alignment techniques such as RLHF, DPO, and GRPO →**](<https://www.dailydoseofds.com/llmops-crash-course-part-12/>)
  * [**Read Part 13 on LLM inference optimization, KV caching, PagedAttention, FlashAttention, speculative decoding, and model parallelism →**](<https://www.dailydoseofds.com/llmops-crash-course-part-13/>)
  * [**Read Part 14 on the fundamentals of LLM serving, including API-based access, inference with vLLM, and practical decisions →**](<https://www.dailydoseofds.com/llmops-crash-course-part-14/>)

👉 Over to you: Do you enforce output schemas during decoding in your stack, or validate after generation and retry?
