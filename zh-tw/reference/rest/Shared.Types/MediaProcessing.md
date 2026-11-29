---
title: "MediaProcessing"
original_title: "MediaProcessing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MediaProcessing"
lastmod: "2026-09-03T16:04:13+00:00"
---

模型為理解輸入媒體而進行處理的方式。

| 列舉 ||
|---|---|
| `MEDIA_PROCESSING_UNSPECIFIED` | 預設為模型專屬的處理方式。 |
| `STATIC` | 以固定速率擷取影格。所有影格都會放入上下文中。 |
| `AGENTIC` | 由模型驅動的動態導覽。建議用於大多數使用情境。 |