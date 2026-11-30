---
title: "Processing"
original_title: "Processing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Processing"
lastmod: "2026-09-03T16:04:13+00:00"
---

模型如何處理輸入媒體以便理解。

| 列舉 ||
|---|---|
| `PROCESSING_UNSPECIFIED` | 預設值。使用模型專屬處理方式（3.5 Pro 以上版本 --\> AGENTIC，較舊模型 --\> STATIC） |
| `STATIC` | 固定速率擷取影格。所有影格都會放入上下文。 |
| `AGENTIC` | 由模型驅動的動態導覽。 |