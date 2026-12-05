---
title: "Web Grounding for Enterprise"
original_title: "Web Grounding for Enterprise"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise"
lastmod: "2026-12-04T21:39:39+00:00"
---

<br />

本頁說明 Web Grounding for Enterprise 的合規控管，以及如何使用
Web Grounding for Enterprise API 生成以網路為基礎接地的
回應。索引內容是 Google 搜尋可用內容的子集，
適合金融、醫療保健與公共部門等高度受監管
產業的客戶。

如果您不需要額外的合規控管，請使用[使用 Google 搜尋進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search)，
因為它能存取更廣泛且更新更即時的網頁索引。

## 總覽

Web Grounding for Enterprise 使用網頁索引來生成接地
回應。這項服務不會記錄客戶資料，並支援 VPC 服務
控管。如需更多資訊，請參閱[生成式 AI 的安全控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。由於不會保存任何客戶
資料，因此客戶自行管理的加密金鑰（CMEK）與
存取透明度（AxT）不適用。

> [!IMPORTANT]
> **重要事項：** 如果您在回應中收到 Search 建議，該回應即為*接地結果*，須遵守[服務專屬條款](https://cloud.google.com/terms/service-terms)「服務條款」章節中的 Grounding with Search 條款。如需使用 Google Search 建議的更多資訊，請參閱[使用
> Search 建議](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise#use-google-search-suggestions)。


**重要事項：** 如果您在回應中收到 Web Grounding for Enterprise 建議，該回應即為「Grounded Result」，其定義為 Google Cloud 網頁索引，須遵守[服務
條款](https://docs.cloud.google.com/terms/service-terms)中服務專屬條款第 20k 小節的 Web Grounding for Enterprise 條款。如需使用 Web Grounding for Enterprise 建議，請參閱[使用 Google Search 建議](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#use-google-search-suggestions)。

<br />

## 索引新鮮度與策展

Web Grounding for Enterprise 的網頁索引是自動選取的，以符合
醫療保健、金融與公共部門等垂直產業客戶的預期
需求。雖然具體的更新排程可能有所不同，但變動快速的內容每 6 小時更新一次，整個索引則每 24 小時更新一次。

## 選擇產品

選擇合適的接地工具，取決於貴組織在合規控管與資訊新鮮度方面的具體
需求。

- **使用 Google 搜尋進行接地**：這是建議
  尋求最高品質與最新接地回應的客戶選用的選項。
  新鮮度指的是用於生成回應的網路資訊有多新近。
  對於必須存取網路上最新、最完整資訊的使用案例而言，這一點至關重要。依據[服務專屬條款](https://cloud.google.com/terms/service-terms)，使用 Google 搜尋進行接地會儲存可靠性記錄最多 3 天。
  Google 不會使用使用 Google 搜尋進行接地所處理的客戶資料進行訓練。

- **Web Grounding for Enterprise**：這項解決方案是專為
  有嚴格合規要求的企業客戶設計的，其中包括
  「不記錄客戶資料」。對於需要額外合規控管的高度受監管產業組織而言，Web Grounding for Enterprise 是首選。Web Grounding for Enterprise 不會儲存客戶資料。

## 支援的模型

本節列出支援 Web Grounding for Enterprise 的模型。

#### 點按展開支援的模型

- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

Gemini 3 Pro 與 Gemini 3 Pro Image 每天最多可執行 5,000
次搜尋查詢。

## 使用 API

本節提供使用 Gemini Enterprise Agent Platform 上 Generative AI API [Gemini 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)
的範例請求，以 Gemini 建立接地回應。如要使用 API，
您必須設定下列欄位：

- **`Contents.parts.text`**：使用者想傳送至 API 的文字查詢。
- **`tools.enterpriseWebSearch`**：提供此工具時，Gemini 即可使用 Web Grounding for Enterprise。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import (
        EnterpriseWebSearch,
        GenerateContentConfig,
        HttpOptions,
        Tool,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="When is the next total solar eclipse in the United States?",
        config=GenerateContentConfig(
            tools=[
                # Use Enterprise Web Search Tool
                Tool(enterprise_web_search=EnterpriseWebSearch())
            ],
        ),
    )

    print(response.text)
    # Example response:
    # 'The next total solar eclipse in the United States will occur on ...'

### REST

請將下列變數換成實際值：

<br />

- <var class="edit" scope="PROJECT_NUMBER" translate="no">PROJECT_NUMBER</var>：您的專案編號。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。如要使用 [`global` 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#use_the_global_endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 `global`。
- <var class="edit" scope="PROMPT" translate="no">PROMPT</var>：您的提示詞。

```bash
  curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -H "x-server-timeout: 60" https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent -d '
  {
    "contents": [{
      "role": "user",
      "parts": [{
        "text": PROMPT
      }]
    }],
    "tools": [{
      "enterpriseWebSearch": {
      }
    }]
  }
  '
```

<br />

## 使用 Google Search 建議

當您使用 Web Grounding for Enterprise 並在回應中收到
Search 建議時，您必須在正式環境與您的應用程式中顯示這些
Search 建議。

具體而言，您必須顯示接地回應中繼資料中包含的搜尋查詢。回應包含：

- **`"content"`**：LLM 生成的回應。
- **`"webSearchQueries"`**：用於 Search 建議的查詢。

舉例來說，在下列程式碼片段中，Gemini 回應了一個
以搜尋接地的提示詞，該提示詞詢問某種
熱帶植物。

```json
"predictions": [
  {
    "content": "Monstera is a type of vine that thrives in bright indirect light...",
    "groundingMetadata": {
      "webSearchQueries": ["What's a monstera?"],
    }
  }
]
```

您可以採用這個輸出，並使用 Search
建議來顯示。

### Search 建議的要求

以下是建議的相關要求：

| **要求** | **說明** |
|---|---|
| 應做 | - 在遵守[顯示要求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt#display-requirements)的前提下，Search 建議須完全依照提供內容顯示，不得做任何變更。 - 當您與 Search 建議互動時，會直接前往搜尋結果頁面（SRP）。 |
| 不應做 | - 在使用者點按與顯示 SRP 之間加入任何畫面或額外步驟。 - 在 Search 建議或相關接地 LLM 回應旁邊顯示任何其他搜尋結果或建議。 |

#### 顯示要求

以下是顯示要求：

- 完全依照提供內容顯示 Search 建議，不要對顏色、字型或外觀做任何修改。請確保 Search 建議依照下列範例圖渲染，例如淺色與深色模式：

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/entrypoints-preview.png)

- 每當顯示接地回應時，其對應的 Search 建議也應保持可見。
- 在品牌方面，您必須嚴格遵守 Google 在[歡迎來到我們的品牌資源中心](https://about.google/brand-resource-center/)中，針對第三方使用 Google 品牌特徵的準則。
- 當您使用 Web Grounding for Enterprise 時，會顯示 Search 建議小工具。包含建議小工具的欄位寬度，必須與 LLM 接地回應的寬度相同。

#### 點按時的行為

當使用者點按小工具時，會直接前往
該小工具所顯示搜尋字詞的搜尋結果頁面（SRP）。
SRP 可以在您的應用程式內瀏覽器中開啟，也可以在
獨立的瀏覽器應用程式中開啟。重要的是，不要以任何方式縮小、移除或
遮擋 SRP 的顯示。下列動畫範例圖說明了
點按前往 SRP 的互動方式。

![app/desktop example](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/weather-chicago-3.gif)

### 實作 Search 建議的程式碼

當您使用 API 將回應接地至搜尋時，模型回應會在 `renderedContent` 欄位中提供
符合規範的 HTML 與 CSS 樣式，供您實作以在您的
應用程式中顯示 Search 建議。

> [!NOTE]
> **注意：** API 回應中提供的 HTML 與 CSS 會自動配合您的裝置設定，依照您透過 `@media(prefers-color-scheme)` 表示的偏好，以淺色或深色模式顯示。

## 後續步驟

- 如需進一步瞭解如何將 Gemini 模型接地至您的資料，請參閱[使用 Gemini Enterprise Agent Platform 上的 Agent Search 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt)。
- 如需進一步瞭解負責任 AI 的最佳做法與 Gemini Enterprise Agent Platform 的安全篩選器，請參閱[負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
