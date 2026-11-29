---
title: "PyTorch 高效訓練"
original_title: "PyTorch efficient training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/pytorch-efficient-training"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform Neural Architecture Search 對於如何設計訓練器沒有任何要求。因此，您可以選擇任何訓練框架來建構訓練器。

對於使用大量資料的 PyTorch 訓練，最佳做法是使用分散式訓練範式，並從 Cloud Storage 讀取資料。請參閱這篇部落格文章
[Efficient PyTorch training with Agent Platform Neural Architecture Search](https://cloud.google.com/blog/products/ai-machine-learning/efficient-pytorch-training-with-vertex-ai)，了解提升訓練效能的方法。使用 Cloud Storage 上的資料，搭配 `WebDataset` 並選擇 `DistributedDataParallel` 或 `FullyShardedDataParallel` 分散式訓練策略，整體效能可提升 6 倍。使用 Cloud Storage 上資料的訓練效能，與使用本機磁碟上資料的訓練效能相近。

預先建置的
[MNasNet 分類範例](https://github.com/google/vertex-ai-nas/blob/main/pytorch/classification/cloud_search_main.py)
已將這些方法納入其訓練管線。
