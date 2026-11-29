---
title: " 7 LLM generation parameters "
source_key: "dailydoseofds"
email_subject: "​How to test Agents using Agents"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Fri, 27 Nov 2026 22:06:41 +0000"
email_id: "1a21f0be136fb132"
article_id: "1a21f0be136fb132:3"
published: "2026-11-27"
content_tier: "web_canonical"
canonical_url: "https://www.dailydoseofds.com/p/what-is-temperature-in-llms/"
tags: []
---

#  7 LLM generation parameters 

- **邮件来源**: dailydoseofds
- **原邮件主题**: ​How to test Agents using Agents
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Fri, 27 Nov 2026 22:06:41 +0000
- **邮件 ID**: 1a21f0be136fb132
- **文章 ID**: 1a21f0be136fb132:3
- **内容层级**: web_canonical
- **官网长文**: https://www.dailydoseofds.com/p/what-is-temperature-in-llms/

---

[​](<https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/>)[​](<https://www.dailydoseofds.com/p/prompting-vs-rag-vs-fine-tuning/>)A low temperate value produces identical responses from the LLM (shown below):

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f4bda7594-c672-4066-81ec-e90a90c1cc97_1888x1156-3.png)

But a high temperate value produces gibberish.

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f9587829f-23b1-42aa-ba01-4f3e8cd514e2_1888x1156-3.png)

What exactly is `temperature` in LLMs?

Let’s understand this today!

* * *

Traditional classification models use softmax to generate the final prediction from logits over all classes. In LLMs, the output layer spans the entire vocabulary.

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2fe66aabe8-e450-46fe-be20-03d0f70b76a2_3060x1272-1.png)

The difference is that a traditional classification model predicts the class with the highest softmax score, which makes it deterministic.

But LLMs **sample** the prediction from these softmax probabilities:

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2fb8a85e64-921c-4861-9c76-037318f12839_3180x1272-1.png)

Thus, even though “`Token 1`” has the highest probability of being selected (`0.86`), it may not be chosen as the next token since we are sampling.

Temperature introduces the following tweak in the softmax function, which, in turn, influences the sampling process:

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2fe97a4d18-56ea-430e-a2a4-a584ab7d7900_2640x619-png-1.jpg)

1) If the temperature is low, the probabilities look more like a max value instead of a “soft-max” value.

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f54e30662-3e50-43ef-8197-09cadbd29ee3_2036x1072-1.png)

  * This means the sampling process will almost certainly choose the token with the highest probability.
  * This makes the generation process look greedy and (almost) deterministic.

2) If the temperature is high, the probabilities start to look like a uniform distribution:

![](https://storage.ghost.io/c/3f/df/3fdf6ed2-17ac-4b12-a693-8078bd13e748/content/images/2026/01/https-3a-2f-2fsubstack-post-media-s3-amazonaws-com-2fpublic-2fimages-2f175ce847-c7f0-4fdb-baf7-560894b5bd49_2036x1072-1.png)

  * This means the sampling process may select any token.
  * This makes the generation process random and heavily stochastic.

A quick note: In practice, the model can generate different outputs even if `temperature=0`. This is because there are still several other sources of randomness, such as race conditions in multithreaded code.

Here are some best practices for using temperature:

  * Set a low temperature value to generate predictable responses.
  * Set a high temperature value to generate more random and creative responses.
  * An extremely high temperature value rarely has any real utility, as we saw at the top.

And this explains the objective behind temperature in LLMs.[​](<https://www.firecrawl.dev/pricing?ref=dailydoseofds.com>)

👉 Over to you: How do you determine an ideal value of temperature?

Thanks for reading!