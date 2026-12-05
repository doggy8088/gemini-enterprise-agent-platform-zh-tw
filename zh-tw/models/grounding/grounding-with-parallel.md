---
title: "使用 Parallel 進行接地"
original_title: "Grounding with Parallel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel"
lastmod: "2026-12-04T21:38:04+00:00"
---

[Parallel Web Systems](https://Parallel.ai) 提供搜尋 API，可存取
針對大型語言模型接地用途最佳化的公開網路資料。本頁說明如何使用 Parallel 來接地 Gemini 回應。

在 Gemini Enterprise Agent Platform 上使用 Parallel 進行接地是一項獨立產品（Separate Offering，如您的 Google Cloud 協議中所定義），可將 Gemini 模型連結至 [Parallel Web Systems 的搜尋 API](https://Parallel.ai) 所提供的公開網路資料。這項服務讓 Gemini 能存取數十億個網頁的即時資訊，確保回應更新、更符合事實。

> [!NOTE]
> **注意：** 對網路發布者而言，在 Gemini Enterprise Agent Platform 上使用 Parallel 進行接地時，不會使用已禁止 ShapBot 的網頁進行接地。網路發布者可以[透過 robots.txt 檔案管理退出選項](https://docs.parallel.ai/resources/crawler)。

## 使用案例

使用 Parallel 進行接地適用於下列使用案例：

- 使用網路資料進行資訊補全或豐富化。
- 需要針對較複雜問題進行更深入網路搜尋的多跳代理程式。
- 建構整合網路搜尋資料的 API。
- 讓終端使用者提問並使用最新網路資訊建立複雜報告的員工專用助理。
- 讓使用者做出明智購買決策的消費者應用程式，例如零售與旅遊。
- 自主執行自動化工作的自動化代理程式，例如新聞分析與 KYC 檢查。
- 從網路取得最新情境的垂直領域代理程式（銷售代理程式、程式設計代理程式、財務代理程式）。

**範例**

*2025 年拉斯維加斯 F1 大獎賽由誰奪冠？*

| 未接地 | 已接地 |
|---|---|
| 2025 年拉斯維加斯大獎賽尚未舉行。這場賽事預定於 2025 年 11 月 20 日至 22 日的週末舉行。因此，冠軍尚不得而知。 | 2025 年拉斯維加斯 F1 大獎賽的冠軍是 Red Bull Racing 的 Max Verstappen。這場賽事於 2025 年 11 月 22 日舉行。**來源：** domain1.com、domain2.com、... |

## 支援的模型

本節列出支援使用 Parallel 網頁搜尋進行接地的模型。

#### 點按展開支援的模型

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 開始之前

如要使用 Parallel Web Search 進行接地，您必須先設定存取方式。您有
兩個選項：

- 直接在 [Google Cloud Marketplace](https://console.cloud.google.com/marketplace/product/parallel-web-systems-public/parallel-web-systems) 上訂閱 Grounding with Parallel Web Search，在您現有的雲端環境中順暢整合。另外也提供適用於敏感工作負載的 [Zero Data
  Retention 產品](https://console.cloud.google.com/marketplace/product/parallel-web-systems-public/parallel-web-systems-zdr)。如要使用 ZDR，您必須訂閱 ZDR 產品，*並*在 API 請求中設定對應的 `enable_zero_data_retention` 旗標。

- 使用現有的 Parallel API 金鑰。

### 在 Google Cloud Marketplace 上訂閱（建議）

透過 Google Cloud Marketplace 整合，可讓您直接在 Google Cloud 內管理 Grounding with
Parallel Web Search 服務。開始使用前，請在
Google Cloud Marketplace 上訂閱 Grounding with Parallel Web Search 服務、接受服務條款，並查看定價。

> [!NOTE]
> **注意：** 當您在 Google Cloud Marketplace 上訂閱 Grounding with Parallel Web Search 時，Google Cloud 必須將特定資料（例如由原始使用者提示詞衍生並改寫的查詢）傳送至 Parallel Web Search 進行處理。您使用 Parallel Web Search 服務時，須遵守 Parallel Web Search 的 Google Cloud Marketplace 使用條款。

### 自備 API 金鑰

如果您偏好分別管理 Parallel 的帳單與 API 存取，可以
提供您自己的 API 金鑰。如要使用此方法，您需要從
[Parallel 開發者平台](https://platform.parallel.ai)取得 API 金鑰。此 API 金鑰會
直接用於您向 Gemini 發出的 REST API 請求中。

> [!NOTE]
> **注意：** 當您自備 API 金鑰時，Google Cloud 必須將特定資料（例如由原始使用者提示詞衍生並改寫的查詢）傳送至 Parallel Web Search 進行處理。您使用 Parallel Web Search 服務時，須遵守 Parallel 的[使用條款](https://parallel.ai/customer-terms)與[可接受使用政策](https://parallel.ai/acceptable-use-policy)。

## 使用 Parallel 接地 Gemini 回應

您可以使用 Google Cloud 控制台中的
Agent Studio、Google Gen AI SDK 或 REST API，向 Gemini 請求接地回應。為獲得最佳效能，除非您確實需要非預設值，否則建議對選用參數使用預設設定。

如果您在 Google Cloud Marketplace 上訂閱了 Grounding with Parallel Web Search
，請確認訂閱所用的帳單帳戶在您的
Google Cloud 專案中處於啟用狀態。

執行範例之前，請先完成[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#before-you-begin)，
包括[在 Google Cloud Marketplace 上訂閱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#subscribe-on-marketplace)或
提供 Parallel API 金鑰。

### 控制台

如要透過 Gemini Enterprise Agent Platform 上的
Agent Studio 使用 Parallel Web Search 接地 Gemini 回應，請依照下列步驟操作：

1. 在 Google Cloud 控制台中前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 在側邊面板的 **Model settings** 下，於 **Grounding** 區段中，
   開啟 **Partners** 切換開關（**Search results from grounding partners**）。

3. 選取 **Parallel Web Search** 作為接地合作夥伴，然後點按
   **Apply**。如要使用 Parallel Web Search，您必須先
   [在 Google Cloud Marketplace 上訂閱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#subscribe-on-marketplace)。

4. 在文字方塊中輸入您的提示詞並提交。

您的提示詞回應現在會使用 Grounding with Parallel Web Search。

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

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#supported-models) ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：您的 Parallel Web Search API 金鑰。如果您已在 Google Cloud Marketplace 上訂閱，請省略此參數；如果兩者都提供，則以 API 金鑰為優先。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從接地來源中排除的網域清單。若有指定，來自這些網域的來源將被排除。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入接地來源的網域清單。若有指定，來自這些網域的來源將被納入。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="MAX_CHARS_PER_RESULT" translate="no">MAX_CHARS_PER_RESULT</var>：選用：每筆搜尋結果摘錄中要包含的字元數上限。若未指定，預設為 `30000`。允許範圍為 `[1000, 100000]`。
- <var class="edit" scope="MAX_CHARS_TOTAL" translate="no">MAX_CHARS_TOTAL</var>：選用：所有搜尋結果摘錄的總字元數上限。若未指定，預設為 `100000`。允許範圍為 `[1000, 1000000]`。
- <var class="edit" scope="MAX_RESULTS" translate="no">MAX_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `10`。允許範圍為 `[1, 20]`。
- <var class="edit" scope="MODE" translate="no">MODE</var>：選用：請求要使用的模式，可為 `basic` 或 `advanced`。預設為 `basic`。如果您希望以較高延遲換取更徹底的搜尋結果，可考慮使用 `advanced` 模式。
- <var class="edit" scope="SEARCH_LOCATION" translate="no">SEARCH_LOCATION</var>：選用：用於地理目標搜尋結果的 [ISO 3166-1 alpha-2 國家/地區代碼](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)。範例：`"us"`。

<br />

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="MODEL_ID",
    contents="TEXT",
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                parallel_ai_search=types.ToolParallelAiSearch(
                    # Optional. Omit api_key if you subscribed to Grounding with
                    # Parallel Web Search on Google Cloud Marketplace.
                    api_key="API_KEY",
                    # Optional. Set to True to use Zero Data Retention (ZDR) for
                    # sensitive workloads. Requires a separate ZDR Marketplace
                    # subscription; defaults to the standard subscription.
                    enable_zero_data_retention=True,
                    # Optional. Customize the search. Click a placeholder to
                    # enter a value, or remove the line to accept the default.
                    custom_configs={
                        "mode": "MODE",
                        "location": "SEARCH_LOCATION",
                        "max_results": MAX_RESULTS,
                        "source_policy": {
                            "exclude_domains": ["EXCLUDE_DOMAINS"],
                            "include_domains": ["INCLUDE_DOMAINS"],
                        },
                        "excerpts": {
                            "max_chars_per_result": MAX_CHARS_PER_RESULT,
                            "max_chars_total": MAX_CHARS_TOTAL,
                        },
                    },
                )
            )
        ],
    ),
)

print(response.text)
# Example response:
# Max Verstappen won the 2025 Las Vegas F1 Grand Prix ...

# The grounding metadata contains the web sources used to ground the response.
print(response.candidates[0].grounding_metadata.grounding_chunks)
```

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步瞭解，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#supported-models) ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：您的 Parallel Web Search API 金鑰。如果您已在 Google Cloud Marketplace 上訂閱，請省略此參數；如果兩者都提供，則以 API 金鑰為優先。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從接地來源中排除的網域清單。若有指定，來自這些網域的來源將被排除。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入接地來源的網域清單。若有指定，來自這些網域的來源將被納入。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="MAX_CHARS_PER_RESULT" translate="no">MAX_CHARS_PER_RESULT</var>：選用：每筆搜尋結果摘錄中要包含的字元數上限。若未指定，預設為 `30000`。允許範圍為 `[1000, 100000]`。
- <var class="edit" scope="MAX_CHARS_TOTAL" translate="no">MAX_CHARS_TOTAL</var>：選用：所有搜尋結果摘錄的總字元數上限。若未指定，預設為 `100000`。允許範圍為 `[1000, 1000000]`。
- <var class="edit" scope="MAX_RESULTS" translate="no">MAX_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `10`。允許範圍為 `[1, 20]`。
- <var class="edit" scope="MODE" translate="no">MODE</var>：選用：請求要使用的模式，可為 `basic` 或 `advanced`。預設為 `basic`。如果您希望以較高延遲換取更徹底的搜尋結果，可考慮使用 `advanced` 模式。
- <var class="edit" scope="SEARCH_LOCATION" translate="no">SEARCH_LOCATION</var>：選用：用於地理目標搜尋結果的 [ISO 3166-1 alpha-2 國家/地區代碼](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)。範例：`"us"`。

<br />

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.Tool;
import com.google.genai.types.ToolParallelAiSearch;
import java.util.List;
import java.util.Map;

public class ParallelGroundingSample {
  public static void main(String[] args) {
    try (Client client = Client.builder().build()) {

      GenerateContentConfig config =
          GenerateContentConfig.builder()
              .tools(
                  Tool.builder()
                      .parallelAiSearch(
                          ToolParallelAiSearch.builder()
                              // Optional. Omit apiKey if you subscribed to
                              // Grounding with Parallel Web Search on Google
                              // Cloud Marketplace.
                              .apiKey("API_KEY")
                              // Optional. Set to true to use Zero Data
                              // Retention (ZDR) for sensitive workloads.
                              // Requires a separate ZDR Marketplace
                              // subscription; defaults to the standard
                              // subscription.
                              .enableZeroDataRetention(true)
                              // Optional. Customize the search. Click a
                              // placeholder to enter a value, or remove the
                              // entry to accept the default.
                              .customConfigs(
                                  Map.of(
                                      "mode", "MODE",
                                      "location", "SEARCH_LOCATION",
                                      "max_results", MAX_RESULTS,
                                      "source_policy",
                                      Map.of(
                                          "exclude_domains",
                                          List.of("EXCLUDE_DOMAINS"),
                                          "include_domains",
                                          List.of("INCLUDE_DOMAINS")),
                                      "excerpts",
                                      Map.of(
                                          "max_chars_per_result",
                                          MAX_CHARS_PER_RESULT,
                                          "max_chars_total",
                                          MAX_CHARS_TOTAL)))
                              .build())
                      .build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(
              "MODEL_ID", "TEXT", config);

      System.out.println(response.text());
    }
  }
}
```

### Node.js

#### 安裝

```
npm install @google/genai
```


如需進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#supported-models) ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：您的 Parallel Web Search API 金鑰。如果您已在 Google Cloud Marketplace 上訂閱，請省略此參數；如果兩者都提供，則以 API 金鑰為優先。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從接地來源中排除的網域清單。若有指定，來自這些網域的來源將被排除。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入接地來源的網域清單。若有指定，來自這些網域的來源將被納入。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="MAX_CHARS_PER_RESULT" translate="no">MAX_CHARS_PER_RESULT</var>：選用：每筆搜尋結果摘錄中要包含的字元數上限。若未指定，預設為 `30000`。允許範圍為 `[1000, 100000]`。
- <var class="edit" scope="MAX_CHARS_TOTAL" translate="no">MAX_CHARS_TOTAL</var>：選用：所有搜尋結果摘錄的總字元數上限。若未指定，預設為 `100000`。允許範圍為 `[1000, 1000000]`。
- <var class="edit" scope="MAX_RESULTS" translate="no">MAX_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `10`。允許範圍為 `[1, 20]`。
- <var class="edit" scope="MODE" translate="no">MODE</var>：選用：請求要使用的模式，可為 `basic` 或 `advanced`。預設為 `basic`。如果您希望以較高延遲換取更徹底的搜尋結果，可考慮使用 `advanced` 模式。
- <var class="edit" scope="SEARCH_LOCATION" translate="no">SEARCH_LOCATION</var>：選用：用於地理目標搜尋結果的 [ISO 3166-1 alpha-2 國家/地區代碼](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)。範例：`"us"`。

<br />

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
  model: 'MODEL_ID',
  contents: 'TEXT',
  config: {
    tools: [
      {
        parallelAiSearch: {
          // Optional. Omit apiKey if you subscribed to Grounding with Parallel
          // Web Search on Google Cloud Marketplace.
          apiKey: 'API_KEY',
          // Optional. Set to true to use Zero Data Retention (ZDR) for
          // sensitive workloads. Requires a separate ZDR Marketplace
          // subscription; defaults to the standard subscription.
          enableZeroDataRetention: true,
          // Optional. Customize the search. Click a placeholder to enter a
          // value, or remove the line to accept the default.
          customConfigs: {
            mode: 'MODE',
            location: 'SEARCH_LOCATION',
            max_results: MAX_RESULTS,
            source_policy: {
              exclude_domains: ['EXCLUDE_DOMAINS'],
              include_domains: ['INCLUDE_DOMAINS'],
            },
            excerpts: {
              max_chars_per_result: MAX_CHARS_PER_RESULT,
              max_chars_total: MAX_CHARS_TOTAL,
            },
          },
        },
      },
    ],
  },
});

console.log(response.text);
```

### REST


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。如要使用 global 端點，請從端點名稱中排除位置，並將資源的位置設定為 \`global\`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt#supported-models) ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：您的 Parallel Web Search API 金鑰。如果您已在 Google Cloud Marketplace 上訂閱，請省略此參數；如果兩者都提供，則以 API 金鑰為優先。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從接地來源中排除的網域清單。若有指定，來自這些網域的來源將被排除。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入接地來源的網域清單。若有指定，來自這些網域的來源將被納入。可接受的值為網域（www.example.com）或以句點開頭的網域副檔名（.gov、.edu、.co.uk）。您最多可指定 200 個網域。
- <var class="edit" scope="MAX_CHARS_PER_RESULT" translate="no">MAX_CHARS_PER_RESULT</var>：選用：每筆搜尋結果摘錄中要包含的字元數上限。若未指定，預設為 `30000`。允許範圍為 `[1000, 100000]`。
- <var class="edit" scope="MAX_CHARS_TOTAL" translate="no">MAX_CHARS_TOTAL</var>：選用：所有搜尋結果摘錄的總字元數上限。若未指定，預設為 `100000`。允許範圍為 `[1000, 1000000]`。
- <var class="edit" scope="MAX_RESULTS" translate="no">MAX_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `10`。允許範圍為 `[1, 20]`。
- <var class="edit" scope="MODE" translate="no">MODE</var>：選用：請求要使用的模式，可為 `basic` 或 `advanced`。預設為 `basic`。如果您希望以較高延遲換取更徹底的搜尋結果，可考慮使用 `advanced` 模式。
- <var class="edit" scope="SEARCH_LOCATION" translate="no">SEARCH_LOCATION</var>：選用：用於地理目標搜尋結果的 [ISO 3166-1 alpha-2 國家/地區代碼](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)。範例：`"us"`。
- <var class="edit" scope="ENABLE_ZERO_DATA_RETENTION" translate="no">ENABLE_ZERO_DATA_RETENTION</var>：選用：切換至 [Parallel Web Search 的 ZDR 版本](https://console.cloud.google.com/marketplace/product/parallel-web-systems-public/parallel-web-systems-zdr)，在敏感工作負載上啟用 Zero Data Retention。設為 `true` 即可在您的請求中使用 ZDR 產品。您*必須*訂閱 ZDR 專屬產品，這些請求才能成功。若未指定，預設為[標準版本](https://console.cloud.google.com/marketplace/product/parallel-web-systems-public/parallel-web-systems)。ZDR 版本僅透過 Google Cloud Marketplace 提供。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "TEXT"
    }]
  }],
  "tools": [{
    "parallelAiSearch": {
        "api_key": "API_KEY",
        "enable_zero_data_retention": ENABLE_ZERO_DATA_RETENTION,
        "customConfigs": {
            "mode": "MODE",
            "location": "SEARCH_LOCATION",
            "max_results": MAX_RESULTS,
            "source_policy": {
                "exclude_domains": ["EXCLUDE_DOMAINS"],
                "include_domains": ["INCLUDE_DOMAINS"]
            },
            "excerpts": {
                "max_chars_per_result": MAX_CHARS_PER_RESULT,
                "max_chars_total": MAX_CHARS_TOTAL
            }
        }
    }
}],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 使用者帳戶，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 使用者帳戶。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The most recent Super Bowl was Super Bowl LIX (59), which was played in 2025. The winner of Super Bowl LIX was the **Philadelphia Eagles**, who defeated the Kansas City Chiefs with a score of 40-22."
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "webSearchQueries": [
          "who won the last super bowl"
        ],
        "groundingChunks": [
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LIX",
              "domain": "domain.com"
            }
          },
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LIX Results",
              "domain": "domain.com"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "endIndex": 77,
              "text": "The most recent Super Bowl was Super Bowl LIX (59), which was played in 2025."
            },
            "groundingChunkIndices": [
              0,
              1
            ]
          },
          {
            "segment": {
              "startIndex": 78,
              "endIndex": 198,
              "text": "The winner of Super Bowl LIX was the **Philadelphia Eagles**, who defeated the Kansas City Chiefs with a score of 40-22."
            },
            "groundingChunkIndices": [
              0
            ]
          },
        ]
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 33,
    "candidatesTokenCount": 106,
    "totalTokenCount": 284,
    "billablePromptUsage": {
      "textCount": 142
    },
    "trafficType": "ON_DEMAND",
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 33
      }
    ],
    "candidatesTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 106
      }
    ],
    "toolUsePromptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 39
      }
    ],
    "toolUsePromptTokenCount": 39,
    "thoughtsTokenCount": 106
  },
  "modelVersion": "MODEL_VERSION",
  "createTime": "CREATE_TIME",
  "responseId": "RESPONSE_ID"
}
```

## 配額

預設配額為每分鐘 200 個提示詞。如要請求提高
速率限制，請將您的使用案例與需求提供給適當的聯絡對象：

- **如果您在
  Google Cloud Marketplace 上訂閱了 Grounding with Parallel Web Search：** 請聯絡您的 Google 帳戶團隊。

- **如果您自備 API 金鑰：** 請聯絡
  [support@parallel.ai](mailto:support@parallel.ai) 與您的 Google 帳戶
  團隊。

## 計費

使用 Grounding with Parallel Web Search 會產生下列費用：

- **Gemini token 用量：** 您可能會因下列項目被收費：

  - 提示詞 token
  - 思考 token
  - 輸出 token

  如需更多資訊，請參閱
  [定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。
- **Gemini 使用您的資料進行接地：** 如需更多資訊，請參閱
  [定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

- **使用 Parallel Web Search API 的定價：**

  - 如果您在 Google Cloud Marketplace 上訂閱了 Grounding with Parallel Web Search，請參閱 Google Cloud Marketplace 上的
    [Parallel 定價](https://console.cloud.google.com/marketplace/product/parallel-web-systems-public/parallel-web-systems)
    章節瞭解更多資訊。

  - 如果您自備 API 金鑰，請參閱
    [Parallel 網站](https://parallel.ai/pricing)瞭解更多資訊。
