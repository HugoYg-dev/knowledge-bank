---
title: " KV cache-aware load balancing, clearly explained: "
source_key: "dailydoseofds"
email_subject: "KV Cache-Aware Load Balancing"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Wed, 25 Nov 2026 00:59:38 +0000"
email_id: "1a21037236520600"
article_id: "1a21037236520600:2"
published: "2026-11-25"
content_tier: "email_fallback"
tags: []
---

#  KV cache-aware load balancing, clearly explained: 

- **邮件来源**: dailydoseofds
- **原邮件主题**: KV Cache-Aware Load Balancing
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Wed, 25 Nov 2026 00:59:38 +0000
- **邮件 ID**: 1a21037236520600
- **文章 ID**: 1a21037236520600:2
- **内容层级**: email_fallback

---

## [**KV cache-aware load balancing, clearly explained:**](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)

If you prefer to watch, this video explains everything about KV cache-aware load balancing (_watch it at 1.5x speed for the best experience_):

[ ](<https://api.filekitcdn.com/e/k7YHPN24SoxyM8nGKZnDxa/rW8MHXhFsQAEsCRJRMDQZk/player>)



The text below covers the same topic if you prefer to read:

* * *

The least busy replica isn’t always the fastest place to send an LLM request.

Another replica may already have the KV cache for most of the prompt, which can be reused, while the quieter replica would have to compute it again.

So a naive load balancer that only counts requests misses this difference.

![](https://substackcdn.com/image/fetch/$s_!JbKl!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe247c425-3c21-4436-9f35-250ce2f02d61_2528x1696.jpeg)   
---  
  
Agents repeatedly send the same instructions, tool definitions, and conversation history. Prefill processes that input before the model generates its answer.

Prefix caching allows later requests to reuse attention keys and values computed for an identical prefix. That reuse depends on the cached state being available to the worker serving the request.

Suppose two replicas serve the same model. `Replica A` has cached three blocks of a shared prefix. `Replica B` has none.

A new request contains those three blocks plus one new block. `Replica A` can reuse the prefix and process the new block while `Replica B` must process the whole prompt.

![](https://substackcdn.com/image/fetch/$s_!OjIe!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F849c3792-357c-4ecc-b3a2-a868a2597fbd_2528x1696.jpeg)   
---  
  
A KV-aware router considers both cached state and existing workload when choosing a replica.

![](https://substackcdn.com/image/fetch/$s_!kxpu!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F27332fe3-2ded-48af-99b7-72f035649bb1_1400x1200.gif)   
---  
  
It estimates how much of the prompt each worker can reuse and how much work that worker already has. In an event-based design, workers report cache additions and evictions to keep the router’s index updated.

![](https://substackcdn.com/image/fetch/$s_!etgt!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fed19898b-7bbf-45c9-a056-fff84cc45f62_2528x1696.jpeg)   
---  
  
Block hashes can identify matching prefixes. These hashes incorporate the preceding context because a block’s KV state depends on the tokens before it.

For a request beginning with A, B, and C, cached state for that sequence can be reused when D is appended.

Changing A to X breaks the match, even if B and C contain the same text. Their preceding context has changed.

![](https://substackcdn.com/image/fetch/$s_!IUkK!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F000a5848-74b2-47c4-97b9-84e2233c4d70_2528x1696.jpeg)   
---  
  
This gives prompt layout a practical role. Keeping stable instructions and tool definitions before changing request content creates more opportunities for reuse, provided the model and other cache settings are compatible.

Always choosing the largest cache match can overload a worker.

A popular prefix attracts requests to the same replica. Eventually, waiting in its queue may take longer than computing the full prompt on another replica.

![](https://substackcdn.com/image/fetch/$s_!TasP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F671821a4-6e95-4614-a78e-cfeb44dbd3f2_2528x1696.jpeg)   
---  
  
The router has to compare the prefill work saved with the extra waiting introduced.

Consider the illustrative scores in the overview. Replica 1 has one block left to process and a load cost of six, giving seven.

Replica 2 needs to process four blocks and has a load cost of four, giving eight.

![](https://substackcdn.com/image/fetch/$s_!jR5d!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd4fe20b8-8fab-4753-aa61-b263773f473d_2528x1696.jpeg)   
---  
  
Replica 3 also has the prefix cached, but its load cost of fourteen raises its score to fifteen.

Replica 1 wins despite carrying more existing load than Replica 2. Its cache reuse makes up for that difference.

These scores aren’t milliseconds. They illustrate the decision; production routers use their own cost models and weights. NVIDIA Dynamo documents how it combines reusable cache state with projected workload.

![](https://substackcdn.com/image/fetch/$s_!V6T1!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc4effe15-0c49-4d33-bf85-72e96c1c74ef_2528x1696.jpeg)   
---  
  
The router’s cache view also needs maintenance. Workers evict blocks to free memory, restart, and receive new requests between routing decisions.

Implementations handle this differently. The original SGLang v0.4 router maintained an approximate cache view rather than requiring workers to synchronize their cache state.

Its published shared-prefix benchmark reported cache hits increasing from 20% to 75%. Throughput rose from 82,665 to 158,596 tokens per second, roughly 1.9x.

![](https://substackcdn.com/image/fetch/$s_!UkEQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbfec99fa-4f56-4250-b440-e4c315ef1273_2528x1696.jpeg)   
---  
  
That workload contained balanced groups of long shared prefixes. Unrelated prompts offer less reusable work, so the same improvement shouldn’t be assumed for other traffic.

For a deployment test, compare routing policies using the same traffic and hardware.

Measure time to first token, including the slower requests, alongside throughput and prefill work avoided. More cache hits aren’t an improvement if requests spend longer waiting.

![](https://substackcdn.com/image/fetch/$s_!AB2V!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff0b9e32b-4cc3-42da-b3b2-00c792d1801a_2528x1696.jpeg)   
---  
  
Routing also doesn’t move cached tensors by itself. If a deployment transfers KV state between workers, that requires a separate mechanism.

If you want to learn the full LLMOps lifecycle, we have covered every bit of it in the LLMOps course, starting from fundamentals to production:

  * [**Read Part 1 on fundamentals of LLMOps here →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)
  * [**Read Part 2 on understanding the core building blocks of LLMs →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-2>)
  * [**Read Part 3 on the key components of LLMs, focusing on the attention mechanism, architectures like transformers and mixture-of-experts, and the fundamentals of pretraining and fine-tuning →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-3>)
  * [**Read Part 4 on decoding strategies, generation parameters, best practices, and the broader lifecycle of LLM-based applications →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-4>)
  * [**Read Part 5 on context + prompt engineering from a system perspective, in-context learning, types of prompts, and different prompting techniques →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-5>)
  * [**Read Part 6 on prompt versioning, defensive prompting, and techniques like verbalized sampling, role prompting, and more →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-6>)
  * [**Read Part 7 on context engineering, covering context types, context construction principles, and retrieval-centric techniques for building high-signal inputs →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-7>)
  * [**Read Part 8 on memory, dynamic, and temporal context in LLM systems, covering short and long-term memory, dynamic context injection, and common failure modes in agentic applications →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-8>)
  * [**Read Part 9 on evaluation methods and approaches for LLM-based applications, primarily focusing on building a strong understanding of the fundamental concepts →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-9>)
  * [**Read Part 10 on evaluation benchmarks in LLM applications, with task-specific methodologies, and the core tooling for evaluation of LLM apps →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-10>)
  * [**Read Part 11 on evaluation of multi-turn systems, tool use evaluations, tracing, and red teaming →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-11>)
  * [**Read Part 12 on LLM fine-tuning, parameter-efficient methods like LoRA and QLoRA, and alignment techniques such as RLHF, DPO, and GRPO →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-12/>)
  * [**Read Part 13 on LLM inference optimization, KV caching, PagedAttention, FlashAttention, speculative decoding, and model parallelism →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-13/>)
  * [**Read Part 14 on the fundamentals of LLM serving, including API-based access, inference with vLLM, and practical decisions →** ](<https://www.dailydoseofds.com/llmops-crash-course-part-14>)

👉 Over to you: What are some other differences between LLM inference and regular inference?
