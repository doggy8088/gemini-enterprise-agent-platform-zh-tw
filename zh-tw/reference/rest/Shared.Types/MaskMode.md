---
title: "MaskMode"
original_title: "MaskMode"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MaskMode"
lastmod: "2026-07-22T17:38:06+00:00"
---

若未提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage.FIELDS.mask_image`，則為產品圖片產生遮罩的模式。遮罩是一張圖片，用來指定要穿著的服裝區域。

| 列舉 ||
|---|---|
| `MASK_MODE_DEFAULT` | 若未指定，服務會使用預設的遮罩產生模式。 |
| `MASK_MODE_USER_PROVIDED` | 使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage.FIELDS.mask_image` 中提供的遮罩。不會執行遮罩產生。 |
| `MASK_MODE_DETECTION_BOX` | 根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage.FIELDS.image` 中偵測到的邊界框產生遮罩。 |
| `MASK_MODE_CLOTHING_AREA` | 透過分割 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage.FIELDS.image` 中的服裝區域來產生遮罩。 |
| `MASK_MODE_PARSED_PERSON` | 透過分割 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage.FIELDS.image` 中的人物與服裝來產生遮罩。 |