---
title: "PersonGeneration"
original_title: "PersonGeneration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration"
lastmod: "2026-06-09T17:56:54+00:00"
---

# PersonGeneration

用於控制圖片中人物生成的列舉。

| 列舉 ||
|---|---|
| `PERSON_GENERATION_UNSPECIFIED` | 預設行為未指定。模型會自行決定是否生成人物圖片。 |
| `ALLOW_ALL` | 允許模型生成人物圖片，包括成人與兒童。 |
| `ALLOW_ADULT` | 允許模型生成成人圖片，但不生成兒童圖片。 |
| `ALLOW_NONE` | 禁止模型生成人物圖片。 |
