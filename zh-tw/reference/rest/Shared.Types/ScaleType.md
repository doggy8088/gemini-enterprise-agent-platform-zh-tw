---
title: "ScaleType"
original_title: "ScaleType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ScaleType"
lastmod: "2026-06-09T17:57:07+00:00"
---

# ScaleType

應套用至此參數的縮放類型。

| 列舉 ||
|---|---|
| `SCALE_TYPE_UNSPECIFIED` | 預設不會套用任何縮放。 |
| `UNIT_LINEAR_SCALE` | 將可行空間線性縮放至 (0, 1)。 |
| `UNIT_LOG_SCALE` | 將可行空間以對數方式縮放至 (0, 1)。整個可行空間必須嚴格為正值。 |
| `UNIT_REVERSE_LOG_SCALE` | 將可行空間以「反向」對數方式縮放至 (0, 1)。結果是，接近可行空間頂端的值會比接近底部的值分散得更開。整個可行空間必須嚴格為正值。 |