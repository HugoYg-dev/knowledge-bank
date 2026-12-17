---
title: " How HNSW works, clearly explained "
source_key: "dailydoseofds"
email_subject: "How HNSW Works, Clearly Explained"
email_sender: "Daily Dose of DS <avi@dailydoseofds.com>"
email_date: "Wed, 09 Dec 2026 23:47:08 +0000"
email_id: "1a25d342948c502c"
article_id: "1a25d342948c502c:2"
published: "2026-12-09"
content_tier: "email_fallback"
dedup_status: "unique"
tags: []
---

#  How HNSW works, clearly explained 

- **邮件来源**: dailydoseofds
- **原邮件主题**: How HNSW Works, Clearly Explained
- **发送人**: Daily Dose of DS <avi@dailydoseofds.com>
- **日期**: Wed, 09 Dec 2026 23:47:08 +0000
- **邮件 ID**: 1a25d342948c502c
- **文章 ID**: 1a25d342948c502c:2
- **内容层级**: email_fallback
- **去重提示**: [DEDUP: unique]

---

## [**How HNSW works, clearly explained**](<https://www.dailydoseofds.com/building-rag-systems-course-part-18-with-implementation/>)

Vector search doesn’t have to compare a query with every stored vector.

HNSW organizes vectors into a layered graph so the search can reach a promising region without a full scan. 

That saves distance calculations, but it also means the search can miss vectors that an exact scan would have returned.

The graphic below explains the full process.

![](https://substackcdn.com/image/fetch/$s_!CDUx!,w_1456,c_limit,f_auto,q_auto:good,fl_lossy/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffa531ac5-2888-4c1a-a805-e69242d859ab_704x640.gif) The query enters at the top layer, hops to closer neighbors, drops a layer when none are closer, and returns the top 3 from layer 0.  
---  
  
The bottom layer contains every vector. Higher layers contain progressively smaller subsets, with connections that help the search move across larger regions of the graph.

![A layered graph narrows the search](https://substackcdn.com/image/fetch/$s_!zokE!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fac726a6d-cf4a-4980-b213-8e4b116aca29_2752x1536.jpeg)   
---  
  
An embedding model first converts the query into a vector compatible with the indexed data. Search begins at the graph’s entry point in the highest layer.

The algorithm compares the query with the current node’s connected neighbors. If a neighbor is closer, the search moves there and repeats.

When none of those neighbors improves the distance, it drops to the next layer, starting from the same vector. That vector has connections in the lower layer that may lead to a better match.

![Move closer, then drop a layer](https://substackcdn.com/image/fetch/$s_!m9yP!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fead71518-5bfc-4ed8-887b-4b0e9e6d28c6_2752x1536.jpeg)   
---  
  
This continues until layer 0. Here, the search explores several promising candidates instead of following only one chain of increasingly closer nodes.

The final results are the closest vectors found during that exploration.

The number of results requested, `k`, and the breadth of the search, `ef_search`, control different things.

![Explore candidates before returning matches](https://substackcdn.com/image/fetch/$s_!f2Gu!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fda0c6114-2bba-4108-a6de-776e5a3f752e_2752x1536.jpeg)   
---  
  
  * Increasing `k` implies you need more returned matches.
  * Increasing `ef_search` lets the search retain a larger candidate list as it explores, generally improving recall at the cost of higher latency.

Ideally, choose that search budget against an exact-search reference. For a sample of real queries, both searches should use the same vectors, distance function, and eligible documents.

If HNSW finds eight of the exact search’s ten nearest vectors, recall@10 for that query is 80%.

That measures what your approximate index missed, rather than whether the embedding model ranked the most useful documents closest to the query.

![Search breadth and result count](https://substackcdn.com/image/fetch/$s_!qLlA!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Faa92bde7-db2e-4970-bbd8-8b82fe4d8a27_2752x1536.jpeg)   
---  
  
Repeat this at several `ef_search` values and measure recall alongside p95 and p99 latency under the expected query load.

A search setting that looks fast for one request can consume enough CPU to cause queueing when many requests arrive together.

The way you built the graph is also important.

  * `M` controls the connection budget
  * `ef_construction` controls how broadly the index searches for neighbors when inserting a vector.

A larger `M` allows more connections, which can improve search quality but increases graph storage. A larger `ef_construction` spends more work choosing those connections, increasing build time and insertion cost.

![Test the search budget under load](https://substackcdn.com/image/fetch/$s_!ATlB!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5b4f32f6-2b86-448a-af5b-d6bec19bec7d_2752x1536.jpeg)   
---  
  
These are different costs. Increasing `ef_construction` doesn’t automatically increase the stored connection budget the way increasing `M` does, although construction still needs working memory.

Before committing to either setting, you must budget for the vectors, graph connections, and engine overhead together.

One million 768-dimensional float32 vectors require approximately 3.1 GB just for their raw values. On top of this, the graph links, identifiers, metadata indexes, and working memory add to that.

![HNSW memory budget](https://substackcdn.com/image/fetch/$s_!T6mw!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4deb2866-8261-466f-8e89-36926d89f501_2752x1536.jpeg)   
---  
  
Quantization can reduce the vector portion of that budget. For instance, storing one byte per dimension instead of four cuts raw vector storage by roughly four times; one bit per dimension gives a theoretical 32-fold reduction.

Those ratios don’t apply to the whole index. Graph connections and other structures remain, and keeping full-precision vectors for reranking adds storage of its own.

![Compression only shrinks part of the budget](https://substackcdn.com/image/fetch/$s_!Imbd!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fcb016764-c9b6-41cb-87ea-194bbd590417_2752x1536.jpeg)   
---  
  
Compression also changes the distance comparisons used to select candidates. 

You must measure recall again after quantization, including the complete reranking path. Reranking can improve the order of retrieved candidates, but it can’t recover a document that never reached the shortlist.

If the working set still doesn’t fit the deployment budget, a different index design may be appropriate, like:

  * DiskANN, which is designed to search an SSD-resident index.
  * IVF-PQ, which groups vectors and stores compressed codes, then searches selected groups rather than traversing an HNSW graph.

Memory planning also needs to include index construction and replacement. A background rebuild may temporarily require the old index and the replacement to coexist while the application keeps serving queries.

![Candidate quality and deployment capacity](https://substackcdn.com/image/fetch/$s_!htFc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbbc64c50-327d-4638-9e1e-26cb604ae30f_2752x1536.jpeg)   
---  
  
The next complication is filtering, because production queries often search within one customer’s documents or a particular category.

If an engine searches across the whole collection and then removes candidates that fail the filter, it may return fewer than `k` matches. There can be plenty of eligible documents in the database, but too few among the candidates the search examined.

Restricting traversal to matching nodes introduces a different problem. A useful path through the graph may pass through nodes that fail the filter, so excluding those nodes can make eligible neighbors harder to reach.

![Filtering can remove most candidates](https://substackcdn.com/image/fetch/$s_!QUcW!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F494fc400-5462-40be-986a-33a36a76cf8f_2752x1536.jpeg)   
---  
  
Engines address this in different ways. Weaviate can traverse through nodes outside its filter allow-list while admitting only eligible nodes into the results. Qdrant builds additional filter-aware connections for indexed metadata fields.

That makes filter setup part of index design. Qdrant recommends creating those metadata indexes before ingesting data so the graph can include the additional connections during construction.

An engine may also choose an exact scan when a filter leaves only a small eligible subset. A large overall collection doesn’t mean every filtered query benefits from graph traversal.

![Filter-aware search has several strategies](https://substackcdn.com/image/fetch/$s_!hCuq!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f86c467-79db-46af-82d3-348d5ef64867_2752x1536.jpeg)   
---  
  
You must measure recall within the filtered documents, using the same filter for the exact reference and HNSW query. An unfiltered benchmark doesn’t establish that a tenant-specific search is accurate or fast.

The graph also changes as documents are deleted or updated.

In hnswlib, for example, `mark_deleted` removes an item from search results without physically removing its node. The library can reuse deleted slots when configured to do so, but deletion and memory reclamation are separate operations.

![Compare eligible, live documents](https://substackcdn.com/image/fetch/$s_!TlSk!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa6e930f5-a146-4449-8053-599af772d298_2752x1536.jpeg)   
---  
  
Accumulated soft deletions can affect traversal, and the cleanup behavior depends on the engine. You can repeat the recall and latency tests after representative update and deletion workloads, rather than validating only a freshly built index.

For deployments that need periodic rebuilding, include the rebuild in the operating plan. That means measuring how long it takes, how much spare capacity it needs, and how the replacement becomes searchable without interrupting live requests.

Sharding introduces another tradeoff. Each shard has its own index, so a query that broadcasts across shards performs several independent searches and merges their candidates.

![Rebuilds and shards add operating work](https://substackcdn.com/image/fetch/$s_!vnuH!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbaa61488-a309-4c51-bd7c-546f30909a79_2752x1536.jpeg)   
---  
  
That can distribute storage and computation, but the request still waits for the required shard responses. A slow shard can delay the merged result even when the other shards finish quickly.

Where routing can identify the relevant tenant or partition, searching only those shards can reduce that work. You need to benchmark the actual routing and merge behavior, including uneven shard sizes and concurrent traffic.

Finally, keep exact search in the comparison throughout. There isn’t a universal collection-size threshold where HNSW becomes the better choice; dimensionality, hardware, filters, and query volume all affect that decision.

![Routing changes how much work runs](https://substackcdn.com/image/fetch/$s_!QeHQ!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6695aea5-a5b9-4133-a68c-7264d793ee3f_2752x1536.jpeg)   
---  
  
If an exact scan already meets the application’s latency and throughput requirements, it may avoid graph build and maintenance costs. If HNSW provides a useful improvement, the evaluation should show how much work it saves and how much recall it gives up.

The configuration we recommend shipping is one that meets the recall and latency targets with realistic filters, concurrency, and data changes. A clean benchmark on a newly built, unfiltered index is only the starting point.

If you are deciding how to run vector search in a RAG system, our 21-part Building RAG Systems course takes you from the first pipeline to production. 

Here’s everything we have covered:

  * [**Part 1: Build the complete RAG workflow, including chunking, embeddings, retrieval, and reranking →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/>)
  * [**Part 2: Evaluate retrieval and generation quality with RAG-specific metrics →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-2-with-implementations/>)
  * [**Part 3: Reduce RAG latency with faster retrieval and generation paths →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-3-with-implementation/>)
  * [**Part 4: Extend RAG beyond text to multiple data types →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-4-with-implementation/>)
  * [**Part 5: Understand CLIP embeddings, multimodal prompting, and tool calling →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-5-with-implementation/>)
  * [**Part 6: Build a multimodal RAG system over real-world data →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-6-with-implementation/>)
  * [**Part 7: Use Graph RAG for relationships that ordinary chunk retrieval misses →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-7-with-implementation/>)
  * [**Part 8: Improve retrieval with ColBERT and ColBERTv2 →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-8-with-implementation/>)
  * [**Part 9: Build vision-driven retrieval with ColPali →** ](<https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-9-with-implementation/>)
  * [**Part 10: Apply the first set of techniques for production RAG systems →** ](<https://www.dailydoseofds.com/16-techniques-to-supercharge-and-build-real-world-rag-systems-part-1/>)
  * [**Part 11: Complete the production RAG techniques and implementation patterns →** ](<https://www.dailydoseofds.com/16-techniques-to-supercharge-and-build-real-world-rag-systems-part-2/>)
  * [**Part 12: Reduce prefill latency by reusing KV caches without a shared prefix →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-12-with-implementation/>)
  * [**Part 13: Preload a corpus before queries arrive and examine the production constraints →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-13-with-implementation/>)
  * [**Part 14: Compress preloaded caches and measure where the approaches break →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-14-with-implementation/>)
  * [**Part 15: Implement Block-Attention, Cartridges, and production preloading →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-15-with-implementation/>)
  * [**Part 16: Build an agentic retrieval loop with BM25 and dense retrieval →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-16-with-implementation/>)
  * [**Part 17: Decide what a retrieval loop should clear, compact, and keep once the window fills →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-17-with-implementation/>)
  * [**Part 18: Decide whether you need a dedicated vector database, including operational costs that benchmarks miss →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-18-with-implementation/>)
  * [**Part 19: Measure how much recall approximate search gives up once ten million vectors no longer fit in memory →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-19-with-implementation/>)
  * [**Part 20: Show why retrieval quality falls after launch while operational metrics stay green →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-20-with-implementation/>)
  * [**Part 21: Verify every answer against its evidence at query time, as a classification problem →** ](<https://www.dailydoseofds.com/building-rag-systems-course-part-21-with-implementation/>)

👉 Over to you: Which technique do you use for vector search, and have you measured its recall against exact search on your own queries?
