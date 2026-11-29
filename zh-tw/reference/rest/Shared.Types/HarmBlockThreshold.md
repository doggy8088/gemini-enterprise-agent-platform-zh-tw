---
title: "HarmBlockThreshold"
original_title: "HarmBlockThreshold"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HarmBlockThreshold"
lastmod: "2026-06-09T17:56:22+00:00"
---

# HarmBlockThreshold

根據有害內容機率封鎖內容的門檻。

| 列舉 ||
|---|---|
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | 未指定有害內容封鎖門檻。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖有害機率為低或以上等級的內容。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖有害機率為中或以上等級的內容。 |
| `BLOCK_ONLY_HIGH` | 僅封鎖有害機率為高的內容。 |
| `BLOCK_NONE` | 不封鎖任何內容，無論其有害機率為何。 |
| `OFF` | 完全關閉安全篩選器。 |