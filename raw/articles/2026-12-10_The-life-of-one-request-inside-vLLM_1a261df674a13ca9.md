---
title: " The life of one request inside vLLM "
source_key: "dailydoseofds"
email_subject: "The Life of One Request Inside vLLM"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Thu, 10 Dec 2026 21:32:40 +0000"
email_id: "1a261df674a13ca9"
article_id: "1a261df674a13ca9:2"
published: "2026-12-10"
content_tier: "email_fallback"
dedup_status: "unique"
tags: []
---

#  The life of one request inside vLLM 

- **邮件来源**: dailydoseofds
- **原邮件主题**: The Life of One Request Inside vLLM
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Thu, 10 Dec 2026 21:32:40 +0000
- **邮件 ID**: 1a261df674a13ca9
- **文章 ID**: 1a261df674a13ca9:2
- **内容层级**: email_fallback
- **去重提示**: [DEDUP: unique]

---

## [**The life of one request inside vLLM**](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)

vLLM can process a new prompt while other requests are generating answers. It combines work from several requests into one batch for the GPU.

The graphic follows a request asking, “Why is the sky blue?” Two other requests are already running, one counting to five and another generating a joke.

The API server receives requests and returns text. The engine core decides what runs next, and the GPU worker runs the model.

![The life of one request inside vLLM](https://substackcdn.com/image/fetch/$s_!y1GD!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F97853a52-2f9b-4820-a94f-47a0945b4d14_948x947.webp)   
---  
  
The API server first formats the conversation the way the model expects, including message roles such as user and assistant. This formatting comes from the model’s chat template.

The tokenizer converts that formatted text into token IDs, the numbers the model uses as input. Tokens can represent whole words, word fragments or punctuation.

The API server then passes the tokens and generation settings to the engine core. These parts run separately and use ZeroMQ, a library for sending messages to each other.

![The API server prepares the request](https://substackcdn.com/image/fetch/$s_!kXaw!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb7852ee1-52f7-42b3-ae64-c6e756d5c5c4_2752x1536.jpeg)   
---  
  
The request waits until the scheduler can assign it GPU work and enough KV cache space. Receiving an HTTP request doesn’t mean prompt processing has started.

The scheduler limits how many tokens the GPU processes across a batch in one step. This per-step budget is separate from the maximum answer length.

A long prompt can be processed in smaller chunks alongside requests already generating answers. This is chunked prefill, and it lets the prompt advance across several GPU steps.

![Prompt chunks can share a batch with decoding](https://substackcdn.com/image/fetch/$s_!cz6a!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F325d602c-1ca9-4c52-bce1-e218c8939db3_2752x1536.jpeg)   
---  
  
The GPU worker runs the selected batch using model weights already loaded for serving. It doesn’t load another copy of the model for each request.

Processing the prompt is called prefill. It fills the KV cache with keys and values, information the model uses to refer back to earlier tokens.

After the final prompt token is processed, the model scores possible next tokens. The sampler uses those scores and the request’s generation settings to select the first output token.

![Prefill produces the first output token](https://substackcdn.com/image/fetch/$s_!Lchu!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F675d36f1-aac2-447f-ba5c-fd7484bc4342_2752x1536.jpeg)   
---  
  
Later steps process the most recently generated token and reuse the cached information for earlier tokens. This repeated generation work is called decoding.

Earlier keys and values don’t need to be recomputed, but the model still reads relevant cache entries. Longer contexts can therefore increase memory use and work per step.

Each request keeps its own conversation context. Sharing a GPU batch doesn’t make the sky explanation use the counting request’s conversation.

![Decode reuses each request's cached context](https://substackcdn.com/image/fetch/$s_!ulfS!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1878d12c-4f36-4fd6-a6dd-712ee5c9b96a_2752x1536.jpeg)   
---  
  
After each step, vLLM checks which requests need more work. A request can finish when it reaches an end-of-sequence token, its output limit or another configured stopping condition.

When the counting request finishes, a waiting request can join a later batch while the sky explanation and joke continue.

This is continuous batching. vLLM updates the work between steps instead of keeping a fixed group together until every answer has finished.

![The batch changes as requests finish](https://substackcdn.com/image/fetch/$s_!zDAs!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa98ac895-ccc7-4bc6-87e3-590e3dd5148a_2752x1536.jpeg)   
---  
  
Generated token IDs return to the API server. Its detokenizer converts those numbers back into text for the correct request.

A token may be only part of a word. A streamed chunk can also contain several tokens, so the client shouldn’t assume one event means one generated token.

The API server sends available text using server-sent events, which let it deliver pieces of the response over the same open HTTP connection.

![Token output becomes a streamed response](https://substackcdn.com/image/fetch/$s_!9scg!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F353696b3-b47b-4e9b-aab9-1bb9e68b53c8_2752x1536.jpeg)   
---  
  
The batch token budget also affects response speed. More prompt work in each step can finish prompts sooner, but can make individual GPU steps longer.

That tradeoff matters when a long prompt arrives during an answer that’s already streaming. A large prompt chunk can delay the next output for that answer.

You must measure time until the first output and gaps between later outputs separately. A request can start answering quickly yet still produce an uneven stream.

![Batch tuning changes two kinds of waiting](https://substackcdn.com/image/fetch/$s_!81Ue!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8850f8ab-7e03-44ec-94b9-1eede95ab1c1_2752x1536.jpeg)   
---  
  
Cache space can limit progress even when work fits within the token budget. Running requests need that space to preserve the context used for generation.

When space runs short, vLLM can pause a request and put it back in the queue. This pause is called preemption. Its cache allocation is released so other requests can continue.

In V1, the paused request can later rebuild missing cache information by processing its saved tokens. The client keeps the text already received, but may see a pause before new text arrives.

![Cache pressure can pause an active response](https://substackcdn.com/image/fetch/$s_!4PWI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F31962106-1d08-4d63-83d0-7c1ad80cfb2d_2752x1536.jpeg)   
---  
  
For a slow first output, check how long the request waited and how long prompt processing took. That separates queueing delays from expensive prompts.

For gaps during streaming, check whether GPU steps became slower or requests were preempted. Also compare client timings, since network or proxy buffering can hold back ready text.

vLLM exposes queue time, prompt-processing time, waiting-request counts and output delays through `/metrics`. These measurements help identify which part of the request needs attention.

![Measure where a request spends its time](https://substackcdn.com/image/fetch/$s_!1FVZ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe88601cf-572e-47fc-8570-3db32fbb26f3_2752x1536.jpeg)   
---  
  
The load test should mix short and long prompts with realistic answer lengths. Longer answers remain active for more steps and keep cache space occupied.

Increase traffic while tracking throughput and delays, including the slowest requests. A queue that keeps growing means requests are arriving faster than the server can handle them.

The configuration you should deploy sustains the expected traffic while keeping both first-output delays and streaming pauses within the application’s targets.

[![Test the traffic mix the service must sustain](https://substackcdn.com/image/fetch/$s_!KNZI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F58c8a597-7ccc-4328-bae0-6ac21737cd5f_2752x1536.jpeg)](<https://substackcdn.com/image/fetch/$s_!KNZI!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F58c8a597-7ccc-4328-bae0-6ac21737cd5f_2752x1536.jpeg>)  
---  
  
👉 Over to you: What else would you like to learn about vLLM?
