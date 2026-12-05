---
title: "MediaProcessing"
original_title: "MediaProcessing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MediaProcessing"
lastmod: "2026-12-02T17:02:43+00:00"
---

模型用來處理輸入媒體以利理解的策略。

| 列舉 ||
|---|---|
| `MEDIA_PROCESSING_UNSPECIFIED` | 預設值。模型會使用其專屬的預設處理策略。 |
| `STATIC` | 以固定速率擷取影格。模型會以固定速率擷取影格，並將所有影格放入上下文中。 |
| `AGENTIC` | 由模型驅動的動態導覽。模型會動態瀏覽媒體。建議用於大多數使用情境。 |