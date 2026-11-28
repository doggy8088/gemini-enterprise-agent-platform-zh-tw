---
title: "最佳化代理程式"
original_title: "Optimize agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/optimize-agent"
lastmod: "2026-11-20T00:25:30+00:00"
---

*Quality Flywheel*（品質飛輪）是一個由評估、分析與最佳化組成的持續循環。您評估代理程式的效能，分析結果以找出失敗的叢集，再進行最佳化來處理這些特定問題。每一次迭代都能提升代理程式的品質。

Agent Development Kit（ADK）提供可擴充的框架，用於自動化代理程式最佳化。使用 ADK 內建的 `adk optimize` 指令即可自動化代理程式最佳化。這個指令會套用 [GEPA algorithm](https://github.com/gepa-ai/gepa)，透過對照您的測試套件進行評估，迭代地精煉根系統指令。

這個框架具備可擴充性：您可以實作自訂的最佳化策略，或開發能與您自己的評估管線整合的自訂取樣器。

如需瞭解如何開始使用 ADK 最佳化代理程式的詳細資訊，請參閱 ADK 文件中的 [Optimize agents](https://adk.dev/optimize/)。
