---
title: "AI 內容偵測"
original_title: "AI content detection"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

如要辨識來自 Google 與第三方模型的 AI 生成或修改圖片，可以使用 AI Content Detection API。本文件說明此
API 的運作方式、限制，以及如何申請存取權。

## 運作方式

如要使用此 API，請透過 REST API 呼叫，將圖片酬載傳送至 Gemini Enterprise Agent Platform 端點。支援的圖片格式包括：

- JPEG
- PNG
- WebP

### 處理方式

API 會使用機器學習模型處理酬載，分析像素層級的人工痕跡、雜訊模式與頻譜異常。回應會彙整各模型的分析結果。

> [!NOTE]
> **Note:** Support for C2PA metadata detection is not included.

### 資料保留

API 不會儲存或保留處理過的圖片。

## 申請存取權

AI Content Detection API 目前處於 Private Preview 階段。如要申請端點的存取權，請填寫[申請表單](https://docs.google.com/forms/d/e/1FAIpQLScj_8Im1G0A1DsJBfqT7mVN4ZaSKbP58D1PNrx3lnKr4Zt6jg/viewform)。

## 免責聲明與限制

API 提供的是機率性估計，不保證能做出確定的辨識結果。使用本服務須遵守下列條件：

- **統計誤差：** 模型可能產生偽陽性（將真實圖片誤判為 AI 生成）與偽陰性（將 AI 生成圖片誤判為真實圖片）。
- **建議性用途：** API 輸出應作為輔助訊號，不得作為重大決策的唯一依據，例如內容下架或使用者處分。
- **責任：** 本服務以「現況」提供。對於因信賴 API 輸出而產生的損害或爭議，Google 不承擔任何責任。
