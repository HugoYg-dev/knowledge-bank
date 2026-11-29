---
title: " A memory-efficient technique to train large models "
source_key: "dailydoseofds"
email_subject: "​How to test Agents using Agents"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Fri, 27 Nov 2026 22:06:41 +0000"
email_id: "1a21f0be136fb132"
article_id: "1a21f0be136fb132:2"
published: "2026-11-27"
content_tier: "email_fallback"
tags: []
---

#  A memory-efficient technique to train large models 

- **邮件来源**: dailydoseofds
- **原邮件主题**: ​How to test Agents using Agents
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Fri, 27 Nov 2026 22:06:41 +0000
- **邮件 ID**: 1a21f0be136fb132
- **文章 ID**: 1a21f0be136fb132:2
- **内容层级**: email_fallback

---

## [**A memory-efficient technique to train large models**](<https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/>)

Activation checkpointing is one technique that’s common to the training procedure of almost all popular large models, GPTs, LLaMAs, etc.

In a gist, it’s super helpful to reduce the memory overhead of large neural networks.

Let’s understand this in more detail.

_On a side note, while activation checkpointing is one way, we covered 15 techniques to optimize neural network training here:_[_**15 Ways to Optimize Neural Network Training (With Implementation)**_](<https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/>)_._

* * *

#### **How does Activation checkpointing work?**

Activation checkpointing is based on two key observations on how neural networks work:

  1. The activations of a specific layer can be solely computed using the activations of the previous layer. For instance, in the image below, “Layer B” activations can be computed from “Layer A” activations only:

![](https://substackcdn.com/image/fetch/$s_!EcLh!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0e61a643-b5fd-4563-8404-dd25f78c4660_1346x610.png)   
---  
  
  1. Updating the weights of a layer only depends on two things:
     1. The activations of that layer.
     2. 

Activation checkpointing exploits these two observations to optimize memory utilization.

Here’s how it works:

  * Step 1) Divide the network into segments before the forward pass:

![](https://substackcdn.com/image/fetch/$s_!OjBf!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5fe24848-035f-47cb-a2e1-58802ba48c1f_1346x561.png)   
---  
  
  * Step 2) During forward pass, store the activations of the first layer only in each segment. Discard the rest when they have been used to compute the activations of their subsequent layer.

![](https://substackcdn.com/image/fetch/$s_!FwoU!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe8ce3c1c-160e-4f10-b4a9-ea5275c4535f_1346x686.png)   
---  
  
Step 3) Now comes backpropagation. To update the weights of a layer, we need its activations. Thus, we recompute those activations using the first layer in that segment.

For instance, as shown in the image below, to update the weights of the red layers, we recompute their activations using the activations of the cyan layer, which are already available in memory.

![](https://substackcdn.com/image/fetch/$s_!gCjy!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fdfa336fb-ce60-4cab-b6f0-40bcb61d2796_1346x616.png)   
---  
  
This is how Activation checkpointing works.

To summarize, the idea is that we don’t need to store all the intermediate activations in memory.

Instead, storing a few of them and recomputing the rest **only when they are needed** can significantly reduce the memory requirement.

Typically, activation checkpointing can reduce memory usage to `sqrt(M)`, where M is the memory usage without activation checkpointing.

![](https://substackcdn.com/image/fetch/$s_!CH4Y!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1df96ef7-d42e-4ce2-a605-988c4aa910a4_1346x655.png)   
---  
  
Of course, as we compute some activations twice, this does come at the cost of increased run-time, which can typically range between **15-25%**.

So there’s always a tradeoff between memory and run-time.

That said, another advantage is that it allows us to use a larger batch size, which can counter the increased run-time.

To utilize this, import the necessary libraries and functions:

![](https://substackcdn.com/image/fetch/$s_!WCcM!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc8877da5-8440-41c0-91e6-88841b36e8b8_1456x477.png)   
---  
  
Next, define a neural network:

As demonstrated above, in the `forward` method, we use the `checkpoint_sequential` method to use activation checkpointing and divide the network into two segments.

![](https://substackcdn.com/image/fetch/$s_!kVjP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F15ae56e8-f811-4043-8fdb-13b986abcd7d_1456x1107.png)   
---  
  
Next, we can proceed with network training as we usually would.

While activation checkpointing is one way, we covered 15 techniques to optimize neural network training here: [**15 Ways to Optimize Neural Network Training (With Implementation)**](<https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/>).
