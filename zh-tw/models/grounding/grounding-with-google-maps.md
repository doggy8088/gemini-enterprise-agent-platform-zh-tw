---
title: "使用 Google Maps 接地"
original_title: "Grounding with Google Maps"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps"
lastmod: "2026-12-04T23:18:44+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 上的 Google Maps 接地，如何透過提供地理空間脈絡，協助強化你的生成式 AI 應用程式。

## 總覽

Gemini Enterprise Agent Platform 上的 Google Maps 接地是一項服務，可將 Gemini 模型連結至 Google Maps 的地理空間資料。Google Maps 可存取數百萬個地點的資訊，包括商家、地標與景點。這些資料讓你可以存取超過 2.5 億個地點的資訊，用來為模型的回應接地，使你的 AI 應用程式與代理程式能提供在地資料與地理空間脈絡。

你也可以同時啟用 Google Maps 接地、Google Search，以及使用你的資料來源接地。

### Google Maps 接地的用途

你可以將 Google Maps 接地用於各種應用程式，例如：

- 能回答附近地點問題的對話助理，例如「哪裡可以喝到最近的義式濃縮咖啡？」
- 個人化描述與社群洞察，例如「可以多告訴我一些步行可達、適合全家人的餐廳嗎？」
- 特定地點周邊區域的摘要，例如電動車充電站或飯店。

這對房地產、旅遊、交通與社群媒體應用程式的使用案例很有幫助。
[試用 Google Maps 接地示範](https://mapsplatform.google.com/demos/grounding-with-google-maps/)

## 支援的模型

本節列出支援 Google Maps 接地的模型。

#### Click to expand supported models

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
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

如需 Gemini 模型的詳細資訊，請參閱 [Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/overview#gemini-models)。

## 使用 Google Maps 接地為模型回應接地

這段程式碼範例示範如何使用 Google Maps 接地，為你的模型回應接地。

搜尋結果可以使用經緯度座標，針對特定地理位置進行自訂。


### Console

若要搭配 Gemini Enterprise Agent Platform 使用 Google Maps 接地，請按照下列步驟操作：

1. 在 Google Cloud 主控台中，前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 在側邊面板的 **Model settings** 下，前往 **Grounding** 區段，並按一下 **Google Search, Google Maps** 的編輯圖示。隨即會出現設定窗格。

3. 開啟 **Google Maps** 切換開關。

4. 按一下 **Apply**。

5. 在欄位中輸入你的提示詞，然後按一下 **Submit**。你的提示詞回應將接地至 Google Maps。

### Python

#### Install

```
pip install --upgrade google-genai
```


如需進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    GoogleMaps,
    HttpOptions,
    Tool,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Where can I get the best espresso near me?",
    config=GenerateContentConfig(
        tools=[
            # Use Google Maps Tool
            Tool(google_maps=GoogleMaps())
        ],
        tool_config=types.ToolConfig(
            retrieval_config = types.RetrievalConfig(
                lat_lng = types.LatLng( # Pass geo coordinates for location-aware grounding
                    latitude=40.7128,
                    longitude=-74.006
                ),
                language_code = "en_US", # Optional: localize Maps results
            ),
        ),
    ),
)

print(response.text)
# Example response:
# 'Here are some of the top-rated places to get espresso near you: ...'
```

### REST


使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。若要使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 global。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：多模態模型的模型 ID。
- <var class="edit" scope="PROMPT" translate="no">PROMPT</var>：要傳送給模型的提示詞。
- <var class="edit" scope="LATITUDE" translate="no">LATITUDE</var>：該位置的緯度。例如，緯度 `37.7749` 代表舊金山。你可以使用 Google Maps 等服務或其他地理編碼工具取得經緯度座標。
- <var class="edit" scope="LONGITUDE" translate="no">LONGITUDE</var>：該位置的經度。例如，經度 `-122.4194` 代表舊金山。
- <var class="edit" scope="GROUNDING_TYPES" translate="no">GROUNDING_TYPES</var>：要啟用的 Google Maps 接地類型。目前支援 `places` 與 `routing`。
  - `places`：搜尋地點資訊，包括商家、著名景點與地理位置。
  - `routing`：尋找路線並沿路線搜尋。

  若未指定，Gemini 4 及後續模型會啟用 `places` 與 `routing`，較早的模型只會啟用 `places`。若有指定，則只會啟用列出的類型。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "PROMPT"
    }]
  }],
  "tools": [{
    "googleMaps": {
      "groundingTypes": {
        "places": {},
        "routing": {}
      }
    }
  }],
  "toolConfig": {
    "retrievalConfig": {
      "latLng": {
        "latitude": LATITUDE,
        "longitude": LONGITUDE
      },
      "languageCode": "en_US"
    }
  },
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動將你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

你應該會收到類似以下的 JSON 回應：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "\"The Italian Place\" in Alexandria, VA, is good for children and offers takeout. It has a rating of 4.2 stars based on 411 reviews."
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "groundingChunks": [
          {
            "maps": {
              "uri": "https://maps.google.com/?cid=9001322937822692826",
              "title": "The Italian Place",
              "placeId": "places/ChIJOTRDf_qwt4kR2kV_WYUf63w"
            }
          },
          {
            "maps": {
              "uri": "https://maps.google.com/?cid=9001322937822692826",
              "title": "Hank's Pasta Bar",
              "placeId": "places/MMVtPzn9FGcevML89",
              "placeAnswerSources": {
                "reviewSnippets": [
                  {
                    "id": "places/ChIJOTRDf_qwt4kR2kV_WYUf63w",
                    "title": "Google Maps Review",
                    "uri": "https://maps.google.com/?cid=9001322937822692826"
                  },
                ]
              }
            }
          },
          ...
        ],
        "groundingSupports": [
          {
            "segment": {
              "endIndex": 79,
              "text": "\"The Italian Place\" in Alexandria, VA, is good for children and offers takeout."
            },
            "groundingChunkIndices": [
              0
            ]
          },
        ],
      }
    }
  ],
  ...
}
```

<br />

## 地點屬性

本節列出用來描述地點的地點屬性，Google Maps 接地會使用這些屬性來產生回應。這些屬性用於決定 Google Maps 接地能回答的問題類型。

### 地點屬性範例

這份清單依字母順序抽樣列出地點的相關屬性，你的模型可以使用這些屬性來產生回應：

- 地址
- 繁忙程度趨勢
- 路邊取貨
- 金融卡
- 距離
- 電動車充電站資訊（接頭類型、充電速度與可用情況）
- 免費停車場
- 油價與可用燃料類型
- 適合兒童
- 現場音樂表演
- 菜單亮點
- 營業時間
- 付款方式（例如*現金*或*信用卡*）
- 寵物友善
- 評論洞察
- 供應啤酒
- 供應素食餐點
- 無障礙輪椅通行
- Wifi

### 使用地點屬性的範例

下列範例在關於不同類型地點的問題中使用了[地點屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps.md.txt#place-properties)。Google Maps 接地會使用這些屬性來理解你的意圖，然後根據 Google Maps 中與地點相關聯的資料提供相關答案。

- **規劃家庭聚餐**：你可能會問：*「The Italian Place」適合兒童嗎？他們有提供外帶嗎？他們的評分是多少？*

  這些問題的答案能幫助你判斷一間餐廳是否適合全家人，以及該餐廳是否提供便利的服務。

  <br />

- **探索菜單亮點與招牌菜**：你可能會問：*「The Italian Place」菜單上最推薦的義大利麵有哪些？他們有素食主菜嗎？評論者對他們的 marinara 醬汁有什麼評價？*

  這些問題的答案會運用**菜單亮點**與**評論洞察**，幫助你探索特定的料理與社群口碑之選。

  <br />

- **為朋友確認無障礙設施**：你可能會問：*我需要一間有無障礙輪椅入口的餐廳。*

  針對這個提示詞的回應，可以幫助你判斷該地點是否符合特定的無障礙需求。

  <br />

- **尋找吃宵夜的地點**：你可能會問：*「Burger Joint」現在有營業嗎？他們有供應晚餐嗎？他們星期五的營業時間是幾點？*

  這些問題的答案能幫助你找到在特定時間供應特定餐點且正在營業的商家。

  <br />

- **為公路旅行規劃電動車充電與飯店設施**：你可能會問：*我住在「Overnight Motel」。他們有現場電動車充電站嗎？支援哪些接頭類型？他們的停車區在星期五晚上有多繁忙？*

  這些問題的答案結合了**電動車充電站資訊**與**繁忙程度趨勢**，幫助你規劃車輛充電，並評估住宿期間的人潮程度。

  <br />

- **比較附近的油價與特殊燃料**：你可能會問：*CA Mountain View 附近哪些加油站有賣柴油或氫燃料？他們目前的價格相比如何？*

  這些問題的答案會運用**油價與可用燃料類型**，幫助你找到特殊燃料與划算的加油站點。

  <br />

- **從評論中綜合工作氛圍**：你可能會問：*顧客評論摘要對「Breakfast Cafe」的噪音程度、座位舒適度與 Wifi 可靠度有什麼評價，適不適合遠端工作？*

  針對這個提示詞的回應會運用**評論洞察**，根據社群共識評估一間咖啡廳是否適合工作或讀書。

  <br />

**Google Maps 接地結果**中的資訊可能與道路或場地的實際狀況不同。

### 瞭解你的回應

Google Maps 來源會在 `groundingMetadata` 中的 `groundingChunks` 傳回。傳回的來源為地點，用於協助產生 **Google Maps 接地結果**。`uri` 欄位可能會連結至支持的評論，或直接連結至 Google Maps 上的地點資訊頁。

這段程式碼範例示範回應中的地點來源：

```json
"groundingChunks": [
  {
    "maps": {
      "uri": "{Link to place sheet or review on Maps}",
      "title": "{Name of Maps Place}",
      "placeId": "{Place ID}"
    }
  }
],
```

## 路線規劃 - 尋找路線

Google Maps 接地支援尋找路線（Find Directions）功能。這項功能讓你的 AI 代理程式能理解實際移動、即時行程估算，以及地點之間的空間關係。透過尋找路線功能，你的模型可以提供效能最佳化的路線與考量即時狀況的準確行程時間。這項整合讓 Google Maps 接地能依行程時間篩選地點、提供精確的點對點路線，並計算特定交通方式的預估通勤時間。

### 功能

尋找路線會計算起點與目的地之間的精確行程距離與所需時間。

尋找路線支援下列項目：

- **交通方式**：開車、步行、騎自行車、大眾運輸與雙輪機動車輛的路線規劃（並非所有國家/地區都提供所有交通方式）

- **多個途經點**：起點與目的地之間最多 13 個中途停靠點

- **即時路況**：考量目前的交通狀況，提供準確的「即時」行程時間，而非靜態平均值

以下是尋找路線支援的問題類型範例：

- **依行程時間判斷鄰近程度**：「從 NYC 1335 6th Ave 的 Hilton Hotel 步行 10 分鐘內，有哪些美式餐廳？」

- **通勤時間估算**：「從 Seattle 的 Pike Place Market 搭乘大眾運輸到 Capitol Hill 需要多久？」

### 啟用尋找路線

在 REST API 與 SDK 中，省略 `grounding_types` 時 Google Maps 接地會啟用什麼，取決於模型：

- Gemini 4 及後續模型：地點與路線規劃，因此尋找路線預設可用。
- 較早的模型：僅地點資料。若要啟用路線功能，你必須在請求設定中明確設定 `grounding_types` 裡的 `routing`。

如果你設定了 `grounding_types`，則只會啟用你列出的接地類型。若要同時使用地點與路線規劃工具，請在 `grounding_types` 中同時指定 `places` 與 `routing`。若只要使用地點資料，請只指定 `places`。

### 瞭解回應

當提示詞觸發尋找路線功能時，模型會產生有結構化中繼資料支持的自然語言答案。這讓你能向使用者顯示精確的行程資訊。

回應酬載中會傳回下列資料：

- **Duration**：在地點之間移動所需的時間，如有要求會考量路況。例如「500 seconds」。

- **Distance**：路線的實際距離。例如「1.9 km」。

- **Polyline**：編碼後的文字字串，可讓你在地圖上以視覺方式呈現特定的路線路徑。

以下提示詞的回應範例：「我要怎麼從我住的 Hilton Hotel（NYC 1335 6th Ave）前往 Carmine's 餐廳？」
> 若要從位於 NYC 1335 6th Ave 的 Hilton Hotel 前往 Carmine's 餐廳，你應該前往位於 200 W 44th St, New York, NY 10036, USA 的 Carmine's - Time Square 分店。
>
> 以下是步行路線：
>
> 1. **從 Hilton Hotel 出發：** 走出位於 1335 6th Ave 的 Hilton Hotel。
>
> 2. **沿著 6th Avenue 向南走：** 沿著 6th Avenue（Avenue of the Americas）向南，朝 W 44th Street 前進。
>
> 3. **右轉進入 W 44th Street：** 右轉進入 W 44th Street。
>
> 4. **Carmine's 就在你的左手邊：** 沿著 W 44th Street 走，Carmine's 就在左手邊的 200 W 44th St。
>
> 這段步行距離約 0.5 英里，大約需要 10-15 分鐘。

以下提示詞的回應範例：「從 Pikes Place Market 搭乘大眾運輸到 Seattle 的 Capitol Hill 需要多久？」
> 若要搭乘大眾運輸從 Seattle 的 Pike Place Market 前往 Capitol Hill，你有幾個選擇：
>
> - **電車（輕軌）：** 從 Pike Place Market 附近的 Westlake 站搭乘電車前往 Capitol Hill，約需 3 分鐘。加上轉乘時間，總行程時間約 9 分鐘，電車每 10 分鐘一班。
>
> - **公車：** 從 Pike St & 4th Ave（Pike Place Market 附近）搭乘直達的 King County Metro 公車前往 Capitol Hill，約需 11 分鐘，每 20 分鐘一班。另外，Line 49 公車約需 16 分鐘。

## 路線規劃 - 沿路線搜尋

沿路線搜尋（Search Along Route）讓你的 AI 代理程式能發現與使用者規劃行程在地理上相關且便利的景點。透過將回應接地於 Google Maps 的路線規劃與空間搜尋引擎，你的模型可以提供將繞路降到最低的推薦，並理解公路旅行或通勤的後勤流程。

### 功能

沿路線搜尋讓你的應用程式能找出直接位於起點與目的地之間所產生路徑沿線的特定商家、設施或景點。僅支援「開車」交通方式。

下列範例說明沿路線搜尋工具可以處理的問題類型。

- **基本路線搜尋**：「找出從 1800 Amphibious Blvd. Mountain View, CA 94045 到 456 Sunny St, Sunnyvale CA 路上的加油站。」（通常，起點與目的地地址是從對話紀錄中推導得出的。）
- **依地點屬性搜尋**：「San Francisco 與 1800 Amphibious Blvd. Mountain View, CA 94045 之間，有沒有評分至少 4 顆星的麵包店？」
- **多段路線搜尋**：「我要從 San Francisco 開車去 San Luis Obispo 再到 Los Angeles，請推薦 San Francisco 與 San Luis Obispo 之間的三個電動車充電站選擇，然後再推薦 San Luis Obispo 與 Los Angeles 之間的三個？」

### 啟用沿路線搜尋

沿路線搜尋需要**地點**與**路線規劃**兩項功能，才能發現位於行程路線沿線的地點。在 REST API 與 SDK 中，當省略 `grounding_types` 時，Gemini 4 及後續模型預設會同時啟用這兩項功能。對於較早的模型，或如果你設定了 `grounding_types`，你必須在 `grounding_types` 中同時納入 `places` 與 `routing`，才能啟用沿路線搜尋。

### 瞭解回應

當提示詞觸發沿路線搜尋工具時，模型會產生有結構化中繼資料支持的自然語言答案，該中繼資料結合了地點與路線規劃資料。這能確保建議的地點確實方便抵達，符合實際的行程路徑。`groundingMetadata` 會包含傳回地點的 `groundingChunks`，以及所搜尋的路線。

**範例提示詞 \[基本路線搜尋\]**：

找出從 1800 Amphibious Blvd. Mountain View, CA 94045 到 456 Sunny St, Sunnyvale CA 路上的加油站。

**範例回應 \[基本路線搜尋\]**：
> 以下是從 1800 Amphibious Blvd. Mountain View, CA 94045 前往 456 Sunny St, Sunnyvale, CA 沿途的加油站：
>
> - **Example Gas station** - 位於 123 Example Rd, Sunnyvale, CA 94045。評分為 3.5 顆星，來自 122 則評論，販售氫燃料、丙烷與汽油，並提供洗車服務。今晚營業至 9:50 PM，並設有洗手間。
> - **Fictional Gas station** - 位於 456 Fictional Ave, Sunnyvale, CA 94045。評分為 3.6 顆星，來自 52 則評論，提供便利商店與洗車服務。這間加油站 24 小時營業，並設有洗手間。
> - **Generic Gas station** - 位於 789 W Generic St, Sunnyvale, CA 94045。評分為 3.6 顆星，來自 35 則評論。這間加油站 24 小時營業，並設有洗手間。

**範例提示詞 \[多段路線搜尋\]**：

我要從 San Francisco 開車去 San Luis Obispo 再到 Los Angeles，請推薦 San Francisco 與 San Luis Obispo 之間的三個電動車充電站選擇，然後再推薦 San Luis Obispo 與 Los Angeles 之間的三個？

**範例回應 \[多段路線搜尋\]**：
> 以下是你從 San Francisco 前往 Los Angeles、途經 San Luis Obispo 的公路旅行電動車充電站選擇。
>
> **San Francisco 與 San Luis Obispo 之間**：
>
> - **Example Charger**：位於 123 Example Blvd, Campbell, CA 95008，這間充電站的評分為 4.5。
> - **Fictional EV Station**：你可以在 456 Fictional Rd, Gilroy, CA 95008 找到這間充電站，評分為 4.4。
> - **Generic Charging Station**：這間充電站位於 789 Generic St, Salinas, CA 95008，評分為 3.5。
>
> **San Luis Obispo 與 Los Angeles 之間**：
>
> - **Example Charger**：位於 123 Example Rd, San Luis Obispo, CA 93123，這間充電站的評分為 4.3。
> - **Fictional EV Station**：你可以在 456 Fictional Ave, Santa Barbara, CA 93123 找到這間充電站，評分為 3.9。
> - **Generic Charging Station**：你可以在 789 Generic St, Glendale, CA 93123 找到這間充電站，評分為 3.0。
>
> 祝你公路旅行愉快！

## 服務使用規定

本節說明 Google Maps 接地的服務使用規定。

### 告知使用者 Google Maps 來源的使用

每份 **Google Maps 接地結果**都會附上 `groundingChunks` 中的來源，支持每份回應。同時也會傳回下列中繼資料：

- 來源 uri
- 標題
- ID

在呈現 Gemini Enterprise Agent Platform 上 Google Maps 接地的結果時，你必須指明相關聯的 Google Maps 來源，並告知使用者下列事項：

- Google Maps 來源必須緊接在這些來源所支持的生成內容之後。這份生成內容也稱為 **Google Maps 接地結果**。
- Google Maps 來源必須能在一次使用者互動內檢視。

### 針對語音優先介面

**來源標示：** Google Maps 來源必須顯示在伴隨 UI 中，該 UI 會逐字呈現任何 AI 語音對話的歷史紀錄。此紀錄必須遵守來源標示規定，並受適用的資料快取與儲存限制約束。

**主動揭露來源：** 必須讓最終使用者在互動當下合理地意識到 Google Maps 在其體驗中所扮演的角色，以及如何找到詳細的來源資訊。

主動揭露來源必須傳達下列要點：

- AI 生成內容可能包含來自 Google Maps 的資訊。

- 詳細來源可在伴隨 UI 中取得。

你必須使用下列**至少一種**方法傳達主動揭露來源。

- **視覺顯示：** 對於在有螢幕的裝置上進行的語音互動，只要使用 Google Maps 接地，就在螢幕上顯示主動揭露。

- **語音播報：** 向使用者朗讀主動揭露。這必須在 Google Maps 接地支持的第一次互動時進行，且至少每 6 個月重複一次。

*揭露範例：「AI generated content may include information from Google Maps. You can find detailed sources in the companion app.」*

**持續揭露：** 說明 Google Maps 內容可能用於 AI 生成內容的資訊，必須讓最終使用者能持續存取（例如在語音設定選單或語音互動揭露中）。

**使用者詢問：** 你的語音助理必須準確回答最終使用者關於內容來源的詢問，包括 AI 生成內容包含來自 Google Maps 資訊的情況。如果來源是 Google Maps，請引導最終使用者前往伴隨 UI 存取具體的來源資訊。

### 以 Google Maps 連結顯示 Google Maps 來源

對於 `groundingChunks` 中的每個來源，必須依照下列規定產生連結預覽：

- 依照 [Google Maps 文字出處標示指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps#google-maps-attribution-guidelines)，將每個來源歸屬至 Google Maps。
- 顯示回應中提供的來源標題。
- 使用回應中的 `uri` 連結至來源。

這些圖片顯示了顯示來源與 Google Maps 連結的最低要求。

![帶有回應並顯示來源的提示詞](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/Sources-Expanded.jpg)

你可以收合來源的檢視。

![帶有回應且來源已收合的提示詞](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/Sources-Collapsed.jpg)

選用：以額外內容強化連結預覽，例如：

- 在 Google Maps 文字出處標示之前插入 [Google Maps favicon](https://www.google.com/favicon.ico)。
- 來自來源 URL 的照片（`og:image`）。

如需我們部分 Google Maps 資料供應商及其授權條款的詳細資訊，請參閱 [Google Maps 與 Google Earth 法律聲明](https://www.google.com/help/legalnotices_maps/)。

### Google Maps 文字出處標示指南

當你在文字中將來源歸屬至 Google Maps 時，請遵循下列指南：

- 不要以任何方式修改 **Google Maps** 文字：
  - 不要更改 **Google Maps** 的大小寫。
  - 不要將 **Google Maps** 換行拆成多行。
  - 不要將 **Google Maps** 在地化為其他語言。
  - 使用 HTML 屬性 `translate="no"`，防止瀏覽器翻譯 **Google Maps**。
- 依照下表所述樣式設定 **Google Maps** 文字的樣式：

| 屬性 | 樣式 |
|---|---|
| 字體系列 | Roboto。載入字體為選用。 |
| 備援字體系列 | 你的產品已使用的任何無襯線內文字體，或使用「Sans-Serif」叫用預設系統字體 |
| 字體樣式 | Normal |
| 字體粗細 | 400 |
| 字體顏色 | 白色、黑色（#1F1F1F）或灰色（#5E5E5E）。與背景保持易於存取的（4.5:1）對比。 |
| 字體大小 | 最小字體大小：12sp 最大字體大小：16sp 如需瞭解 sp，請參閱 [Material Design 網站。](https://m3.material.io/styles/typography/type-scale-tokens#3f4488e7-3b74-45b0-a143-9d6afa4d62dc) 上的 Font size units |
| 字距 | Normal |

#### CSS 範例

下列 CSS 會在白色或淺色背景上，以適當的排版樣式與顏色呈現 **Google Maps**。

```css
@import url('https://fonts.googleapis.com/css2?family=Roboto&display=swap');

.GMP-attribution {
font-family: Roboto, Sans-Serif;
font-style: normal;
font-weight: 400;
font-size: 1rem;
letter-spacing: normal;
white-space: nowrap;
color: #5e5e5e;
}
```

### Place ID 與 review ID

Google Maps 資料包含 place ID 與 review ID。你可以快取、儲存並匯出下列回應資料：

- `placeId`
- `reviewId`

Google Maps 接地條款中針對快取的限制不適用。

### 禁止地區

Google Maps 接地針對特定內容與活動設有限制，以維護安全可靠的平台。客戶不得在禁止地區（Prohibited Territory）經銷或行銷提供 Google Maps 接地的客戶應用程式。如需詳細資訊，請參閱 [Google Maps Platform 禁止地區](https://cloud.google.com/maps-platform/terms/maps-prohibited-territories)。禁止地區清單可能會不時更新。

## 計費

Google Maps 接地會針對每次 Google Maps 查詢收費（請參閱[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)）。

客戶向 Gemini 提交的一個請求，可能會產生一或多次對 Google Maps 的查詢。對於 Gemini 4 及後續模型，當省略 `grounding_types` 時，地點與路線規劃都會啟用，因此這類請求可能會產生 Place Search、Find Directions 與 Search Along Route 查詢。若要將請求限制為 Place Search 查詢，請在 `grounding_types` 中只指定 `places`。下表列出幾個範例：

| 範例提示詞 | Google Maps 查詢的可能數量 | 查詢產生範例 |
|---|---|---|
| Sushi restaurants near the Hilton Hotel (1335 6th Ave in NYC). | 3 次 Place Search 查詢（Google Maps 查詢），假設此提示詞產生 3 次 fanout 查詢。 | 3 次 fanout Place Search 查詢：- Best sushi near Hilton Midtown Manhattan - Sushi restaurants near 1335 6th Ave New York - Japanese restaurants near 1335 6th Ave New York |
| How do I get to 200 W 44th St, New York from Hilton Hotel, 1335 6th Ave. | 1 次 Find Directions 查詢（Google Maps 查詢） | 1 次 Find Directions 查詢：- Directions from Hilton Hotel, 1335 6th Ave, New York, NY to 200 W 44th St, New York, NY 10036 |
| Distance from the Hilton Hotel (1335 6th Ave in NYC) to the airport. | 4 次 Google Maps 查詢（1 次 Place Search 查詢 + 3 次 Find Directions 查詢），假設地點搜尋傳回 3 座機場。 | 1 次 fanout Place Search 查詢：- Airports near New York City 3 次 Find Directions 查詢：- Directions from 1335 6th Ave, New York, NY 10019, USA to John F. Kennedy International Airport, Queens, NY 11430, USA - Directions from 1335 6th Ave, New York, NY 10019, USA to Newark Liberty International Airport, Newark, NJ 07114, USA - Directions from 1335 6th Ave, New York, NY 10019, USA to LaGuardia |
| Find gas stations on the way from 1800 Amphibious Blvd. Mountain View, CA 94045, to 456 Sunny St, Sunnyvale CA. | 1 次 Search Along Route 查詢（Google Maps 查詢） | 1 次 Search Along Route 查詢：- Gas stations from 1800 Amphibious Blvd. Mountain View, CA 94045, to 456 Sunny St, Sunnyvale CA |

## 後續步驟

- 如需進一步瞭解如何將 Gemini 模型接地至你的資料，請參閱[使用你的資料接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag)。
- 如需進一步瞭解負責任 AI 最佳做法與 Gemini Enterprise Agent Platform 的安全篩選器，請參閱 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
