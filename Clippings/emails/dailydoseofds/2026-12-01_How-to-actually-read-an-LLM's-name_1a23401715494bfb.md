---
title: " How to actually read an LLM's name "
source_key: "dailydoseofds"
email_subject: "How to actually read an LLM's name"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Tue, 01 Dec 2026 23:47:19 +0000"
email_id: "1a23401715494bfb"
article_id: "1a23401715494bfb:2"
published: "2026-12-01"
content_tier: "email_fallback"
dedup_status: "unique"
tags: []
---

#  How to actually read an LLM's name 

- **邮件来源**: dailydoseofds
- **原邮件主题**: How to actually read an LLM's name
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Tue, 01 Dec 2026 23:47:19 +0000
- **邮件 ID**: 1a23401715494bfb
- **文章 ID**: 1a23401715494bfb:2
- **内容层级**: email_fallback
- **去重提示**: [DEDUP: unique]

---

## [**How to actually read an LLM's name**](<https://www.dailydoseofds.com/llmops-crash-course-part-1/>)

If you open the file list for Qwen3.8-27B on Hugging Face, you’ll see a 16.6 GB download alongside a 29 GB one.

Both contain the same 27 billion parameters so how can one file be that much smaller?

The first clue is in the name of the smaller file: `Qwen3.8-27B-UD-Q4_K_M.gguf`

![The filename split into the model name, the weight encoding, and the file format.](https://substackcdn.com/image/fetch/$s_!QDxn!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe524de5c-d5e7-48ed-a426-f25050f44fc1_1500x760.png)   
---  
  
The first part, `Qwen3.8-27B`, tells you which model you’re getting.

  * Qwen is the family.
  * 3.8 is the version.
  * And 27B means roughly 27 billion parameters. Each parameter is a number the model learned during training.
  * The file size depends on both the number of parameters and how precisely each one is stored.

Some filenames include training and release details, as in `Qwen3-4B-Instruct-2507`.

  * The last four digits identify the July 2025 release.
  * `Instruct` means Qwen trained it further to follow requests. If you ask a pretrained `Base` model to rewrite an email, it might continue the text of your request. An instruction-tuned model has had practice producing the rewrite. Note that publishers can leave that label out at times.

Another Qwen model, `Qwen3.8-2.4T-A95B`, has two parameter counts in its name.

It’s a mixture of experts (MoE) model. In each expert layer, a router picks 10 of 512 smaller networks, called experts, to process the current token. One shared expert runs on every token. The next token can go through a different set of experts.

![The model has 2.4 trillion parameters in total and uses about 95 billion for each token.](https://substackcdn.com/image/fetch/$s_!FXUQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe8cde9ae-337e-4d83-9472-3495ad8c418a_1500x760.png)   
---  
  
That’s where the two numbers come from.

  * The full model has 2.4 trillion parameters, so `2.4T` is the number to start with when estimating how much space its weights take.
  * About 95 billion parameters are active for a given token. That’s what `A95B` tells you, and why it’s the more useful number when thinking about the work per token.

Our two original downloads both say `Qwen3.8-27B`. Their sizes differ because of what Unsloth did with the weights after Qwen finished training.

Unsloth uses quantization to make the weights take up less space. If a weight can take one of only 16 values, four bits are enough to record which one. The trade-off is that the closest available value can differ a little from the original.

Some weights tolerate that rounding better than others. For one group of weights, a little more rounding might barely change the model’s next-token predictions. 

For a more sensitive group, the same amount of rounding can make a different token more likely.

Unsloth accounts for this when it builds the file, keeping extra precision where rounding would do more harm. That’s what `UD` (Unsloth Dynamic) does. The choice is already baked into the download.

![Unsloth can spend fewer bits on weights that tolerate rounding and more on sensitive weights.](https://substackcdn.com/image/fetch/$s_!pxhb!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6bf99146-9741-4bc8-92ad-a2de55e3ea11_1500x760.png)   
---  
  
Revisiting the second half of the model name (`Qwen3.8-27B-UD-Q4_K_M.gguf)`:

  * The `Q4` in `Q4_K_M` puts this download in the 4-bit family.
  * If you multiply 27 billion weights by four bits and divide by eight, you get about 13.5 GB. So where did the other 3 GB in our 16.6 GB file come from?
  * Part of the answer is in the `K`. With this encoding, llama.cpp stores weights in small groups called blocks. Each block has its own scale, which tells llama.cpp how to turn a four-bit code back into an approximate weight. The 13.5 GB estimate counts only the codes. But the scales take up space too.
  * The last letter explains another part of the difference. Unsloth offers a small version, `UD-Q4_K_S`, at 15.4 GB and a medium version, `UD-Q4_K_M`, at 16.6 GB.
  * Most weights in both files use four-bit codes, but the medium version uses more bits for some of the weights that are sensitive to rounding, so their stored values stay closer to the ones Qwen trained. That’s what the extra 1.2 GB delivers.

![](https://substackcdn.com/image/fetch/$s_!QD-k!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F20f4d615-eb5b-40cc-9c8b-3868d6a11be8_1500x760.png)   
---  
  
The final `.gguf` tells your software how to read the file. GGUF packages the weights with information a runtime such as llama.cpp needs, including details about the tokenizer. Even a 16-bit model can come in a GGUF file.

If you have 24 GB of available memory, the 29 GB file already exceeds your budget. The 16.6 GB one leaves roughly 7 GB after the weights. Whether that’s enough depends partly on what you want to do with it.

A one-line question and a long code review use the same model weights. The difference is how much of the conversation the model has to keep track of.

As it reads your prompt, its attention layers save KV cache about earlier tokens so they can reuse it when generating the reply. A longer context generally needs a larger cache, and the runtime also needs working memory for its calculations.

![The weights stay the same size while a longer context needs a larger KV cache.](https://substackcdn.com/image/fetch/$s_!Tvaj!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F21761dae-4aa4-4d6a-aa43-dcbbd135bccf_1500x760.png)   
---  
  
If we were choosing between those two Qwen downloads for any long-running task, we’d want to know one more thing, i.e., how quickly would the model generate a reply on our machine?

We do this using [**Magnitude**](<https://github.com/magnitudedev/magnitude>), which is an open-source inference engine that checks the hardware and recommends models you can run locally.

![](https://substackcdn.com/image/fetch/$s_!sJiA!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc5e5d8ab-2c5d-40b5-af0c-81343f09ba30_572x375.png)   
---  
  
Just run:

`npm i -g @magnitudedev/cli  
magnitude setup`

It profiles your machine and ranks the models across:

  * Speed
  * Accuracy
  * Intelligence
  * Memory required

[**Here’s the GitHub repo →**](<https://github.com/magnitudedev/magnitude>)

(don’t forget to star 🌟)

Good day!
