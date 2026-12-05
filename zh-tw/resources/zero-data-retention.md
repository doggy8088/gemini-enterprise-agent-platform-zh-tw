---
title: "零資料保留"
original_title: "Zero Data Retention"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention"
lastmod: "2026-12-04T01:20:50+00:00"
---

Google 是業界第一家發布 [AI/ML 隱私權承諾](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-unveils-ai-and-ml-privacy-commitment)的公司，該承諾闡述了我們的信念：客戶對於儲存在雲端中的資料，應享有最高層級的安全性與控制權。此承諾也延伸至 Google Cloud 的生成式 AI 產品。Google 透過健全的資料治理實務，確保其團隊遵循這些承諾，其中包括審查 Google Cloud 在產品開發中所使用的資料。如需進一步瞭解 Google 如何處理資料，也可參閱 Google 的[雲端資料處理附錄](https://cloud.google.com/terms/data-processing-addendum)（CDPA）。

## 訓練限制

如[服務條款之服務專屬條款](https://cloud.google.com/terms/service-terms)中「訓練限制」所述，未經您的事先許可或指示，Google 不會使用您的資料來訓練或微調任何 AI/ML 模型。此規定適用於 Gemini Enterprise Agent Platform 上的所有代管模型，包括 GA 與 pre-GA 模型。

## 客戶資料保留與實現零資料保留

在 Gemini Enterprise Agent Platform 的 Models as a Service (MaaS) 中，客戶資料會在下列情境與條件下保留有限的時間。若要實現零資料保留，客戶必須在下列每個領域中採取特定行動：

- **針對 Google 模型的濫用監控提示詞記錄**：如 [Google Cloud Platform 服務條款](https://cloud.google.com/terms)第 4.3 節「生成式 AI 安全與濫用」所述，Google 可能會記錄提示詞，以偵測潛在的濫用行為，以及違反其[可接受使用政策](https://cloud.google.com/terms/aup)與[禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy)的情形，作為向客戶提供生成式 AI 服務的一部分。只有 Google Cloud 使用受 [Google Cloud Platform 服務條款](https://cloud.google.com/terms)規範的客戶，才會受到濫用監控提示詞記錄的約束。

- **針對進階 AI 模型的濫用監控提示詞與回應記錄**：如[進階 AI 安全附錄](http://cloud.google.com/terms/advanced-ai-safety-addendum)所述，某些模型或功能可能還會受到額外的提示詞與回應記錄約束，以防止濫用。使用某些進階 AI 功能時，可能無法實現零資料保留。請聯絡您的客戶團隊以獲得說明。詳情請參閱[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。

- **使用 Google 搜尋接地**：如[服務專屬條款](https://cloud.google.com/terms/service-terms)第 20 節「生成式 AI 服務：使用 Google 搜尋接地」所述，Google 會收集並儲存記錄，其中包含下列客戶資料：由最終使用者提示詞衍生的查詢，以及客戶可能隨提示詞一併提供、且未與任何客戶或其最終使用者相關聯的脈絡資訊，最長儲存三（3）天；這些儲存的資訊可能會用於支援使用 Google 搜尋接地的系統除錯。如果您使用 Google 搜尋接地，就無法停用這項資訊的儲存。如果您需要零資料保留，建議使用 [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt)。

- **使用 Google 地圖接地**：如[服務專屬條款](https://cloud.google.com/terms/service-terms)第 20 節「生成式 AI 服務：使用 Google 地圖接地」所述，Google 會儲存客戶可能提供的提示詞與脈絡資訊，以及產生的輸出，為期三十（30）天，目的是建立接地結果；這些儲存的資訊僅可用於支援使用 Google 地圖接地的系統的可靠性工程，例如在發生服務問題時進行除錯。如果您使用 Google 地圖接地，就無法停用這項資訊的儲存。

- **請求-回應記錄**：此功能預設為停用。可以依模型、依專案透過設定加以啟用。啟用此記錄功能後，傳送至指定模型的特定請求與回應會寫入指定的 BigQuery 資料表。若要實現零資料保留，請勿啟用此功能。如需此功能的詳細資訊，包括如何啟用或停用，或讀取目前的設定，請參閱[記錄請求與回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging)。

- **Interactions API**：使用 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt) 且 `store = true` 時，Google 會儲存使用者資料（例如提示詞、回應與對話狀態），以支援多輪對話與後續擷取。如果您未為 `store` 指定值，對於所有模型，其預設值皆為 `true`。若要實現零資料保留，請在您的 API 請求中明確設定 `store = false`。

此規定適用於 Gemini Enterprise Agent Platform 上的所有代管模型，包括 GA 與 pre-GA 模型。

## 代理程式產品

若要為代理程式產品實現零資料保留，客戶必須遵守每個產品的下列條件與保留時程：

- **CodeMender 工作階段資料**——為了讓長時間執行的尋找與修復掃描能夠繼續進行，[CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt) 會將工作階段狀態儲存在 Spanner 中。掃描進行期間，工作階段資料——包括目標原始碼片段、差異、設定與分析檢查點——會加密儲存，自工作階段建立起最長七（7）天。當工作階段達到最終狀態時，原始碼與相關內容會在數秒內清除；其餘的工作階段記錄則會在七天的 TTL 到期時自動刪除。客戶可以在 TTL 到期前刪除工作階段（移除所有相關資料）。

- **Deep Research 代理程式工作階段資料**——Google 會透過 Interactions API 儲存提示詞與工作階段資料（包括搜尋結果與產生的圖片），為期七（7）天。這類工作階段資料會以靜態加密方式保存，並在七天 TTL 結束時自動刪除。客戶可以在 TTL 到期前刪除工作階段（移除所有相關資料）。使用 Deep Research 代理程式時，此功能無法停用。

- **Agent Platform Sandbox 快照**：如果您使用 Snapshot API 來保存 Sandbox 狀態，這些快照只會在 Sandbox TTL 的期間內儲存。若要實現零資料保留，請勿使用 Sandbox API。

## Google 模型

若要為 Google 訓練的模型實現零資料保留，客戶必須在下列每個領域中採取額外的特定行動：

### Gemini Live API 的工作階段恢復

Gemini Live API 的工作階段恢復預設為停用。使用者每次呼叫 API 時，都必須在 API 請求中指定該欄位來啟用它，且快取資料會強制執行專案層級的隱私保護。啟用工作階段恢復後，使用者可以在 24 小時內重新連線至先前的工作階段，方法是儲存快取資料（包括文字、影片與音訊提示詞資料以及模型輸出）最長 24 小時。若要實現零資料保留，請勿啟用此功能。如需此功能的詳細資訊，包括如何啟用，請參閱 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#session-resumption)。

### 隱含資料快取

根據預設，Google 發布的 Gemini 模型會快取客戶資料，以降低延遲並加速回應。隱含快取使用兩個儲存層級：

- **記憶體內快取**：在支援的 Gemini 模型上預設啟用。
- **持久性快取**：在支援的 Gemini 模型上預設啟用。如需支援的模型清單，請參閱[脈絡快取總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#durable-caching-supported-models)。

#### 記憶體內資料快取

隱含快取會將客戶資料（輸入、輸出與衍生資料）儲存在記憶體中。記憶體內快取資料具有下列特性：

- 僅儲存在記憶體中，不會靜態保存。
- 範圍限定於您的專案，絕不會提供給其他專案。
- 寫入後最遲 24 小時內刪除。
- 在處理請求的區域中處理。
- 僅用於更快地處理您的請求，絕不會用於訓練或微調模型。

#### 持久性資料快取

在支援持久性快取的模型上，當記憶體內快取容量耗盡時，Google 會將衍生的快取資料（由您的輸入計算出的鍵值表示法）儲存在 Agent Platform 服務環境內的持久性儲存空間中。持久性快取資料具有下列特性：

- 以靜態方式儲存，並使用 Google 預設加密進行加密。
- 範圍限定於您的專案，絕不會提供給其他專案。
- 寫入後最遲 24 小時內刪除，而且往往會更早遭到淘汰。
- 當您使用區域或多區域端點時，會留在所選位置內，並遵循其資料落地要求。當您使用全域端點時，請求及其快取資料可以從任何區域提供服務。
- 僅用於更快地處理您的請求，絕不會用於訓練或微調模型。

持久性快取不支援客戶管理的加密金鑰（CMEK）。

#### 控制資料快取

如果您組織的政策不允許客戶資料以靜態方式儲存，您可以[依專案停用持久性快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#enabling-disabling-caching)，同時保留記憶體內快取。或者，您也可以完全停用快取。若要在整個組織（而非專案層級）停用持久性快取，請聯絡您的客戶團隊。

#### 啟用與停用資料快取

您可以使用下列 curl 指令來取得快取狀態、停用快取、重新啟用快取，或開啟與關閉持久性快取。關閉快取會同時停用記憶體內快取與持久性快取。當您停用或重新啟用快取時，此變更會套用至所有 Google Cloud 區域。如需使用 Identity and Access Management 授予啟用或停用快取所需權限的詳細資訊，請參閱 [Gemini Enterprise Agent Platform 搭配 IAM 的存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。展開下列各節，瞭解如何取得目前的快取設定、停用快取、啟用快取，以及開啟與關閉持久性快取。

#### 取得目前的快取設定

執行下列指令，檢查專案是否已啟用記憶體內快取與持久性快取。若要執行此指令，使用者必須獲授下列其中一個角色：`roles/aiplatform.viewer`、`roles/aiplatform.user` 或 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
$ gcloud config set project PROJECT_ID

# GetCacheConfig
$ curl -X GET \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig

# Response if durable caching and in-memory caching are enabled (default).
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "DURABLE"
  }
}

# Response if durable caching is turned off and in-memory caching is enabled.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "EPHEMERAL"
  }
}

# Response if all caching is turned off.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "disableCache": true
}
    
```

#### 關閉快取

執行下列 curl 指令，關閉 Google Cloud 專案的所有快取。這會同時停用記憶體內快取與持久性快取，且不會保留任何快取資料。若要執行此指令，使用者必須獲授 Agent Platform Administrator 角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
$ gcloud config set project PROJECT_ID

# Turn off all caching.
$ curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": true
    }'

# A successful response confirms that caching is turned off for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
    
```

若要保留記憶體內快取、僅關閉持久性快取，請參閱**關閉持久性快取**。

#### 啟用快取

如果您已為 Google Cloud 專案停用快取，並想要重新啟用，請執行下列 curl 指令。若要執行此指令，使用者必須獲授 Agent Platform Administrator 角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
LOCATION_ID="us-central1"
# Setup project_id
$ gcloud config set project PROJECT_ID

# Setup project_id.
$ gcloud config set project ${PROJECT_ID}

# Opt in to caching.
$ curl -X PATCH     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" -H "Content-Type: application/json" https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig -d '{
  "name": "projects/PROJECT_ID/cacheConfig",
  "disableCache": false
}'

# A successful response confirms that caching is turned on for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_NUMBER}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
    
```

#### 關閉持久性快取

執行下列 curl 指令，關閉持久性快取並保留 Google Cloud 專案的記憶體內快取。若要執行此指令，使用者必須獲授 Agent Platform Administrator 角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
gcloud config set project PROJECT_ID

# Turn off durable caching.
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": false,
      "retentionConfig": {
        "retentionType": "EPHEMERAL"
      }
    }'

# A successful response confirms that durable caching is turned off and in-memory caching stays on.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
    
```

#### 開啟持久性快取

如果您已為 Google Cloud 專案關閉持久性快取，並想要重新開啟，請執行下列 curl 指令。若要執行此指令，使用者必須獲授 Agent Platform Administrator 角色 `roles/aiplatform.admin`。

```bash
PROJECT_ID=PROJECT_ID
# Setup project_id
gcloud config set project PROJECT_ID

# Turn on durable caching.
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": false,
      "retentionConfig": {
        "retentionType": "DURABLE"
      }
    }'

# A successful response confirms that durable caching is turned on for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
    
```

## 合作夥伴模型

您可以為 Agent Platform 上支援的合作夥伴模型請求零資料保留。

各合作夥伴模型供應商可能會自行定義零資料保留的範圍、資格要求，以及請求與核准流程。本文件所述適用於 Google 模型的做法，並不構成合作夥伴模型的零資料保留定義。某一供應商模型的零資料保留核准，不適用於同一 Google Cloud 專案中的其他模型。

### OpenAI 旗艦模型

對於 OpenAI 旗艦模型，零資料保留（ZDR）由 OpenAI 定義，Google 不為這些模型定義 ZDR。如需 OpenAI 對 ZDR 的定義與運作方式，請參閱下列 OpenAI 文件：

- [Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data#zero-data-retention)
- [OpenAI on Google Cloud](https://developers.openai.com/api/docs/guides/google-cloud#data-retention)

零資料保留（ZDR）可在經核准的專案基礎上用於 OpenAI 旗艦模型，但預設為停用。ZDR 僅適用於經核准之 Google Cloud 專案中的 OpenAI 旗艦模型，不適用於同一專案中使用的其他模型。OpenAI GPT Astra、Sol、Terra 與 Luna 系列的旗艦模型，依[進階 AI 安全附錄](https://cloud.google.com/terms/advanced-ai-safety-addendum)被指定為進階 AI。如需這些模型的安全與濫用監控詳細資訊，請參閱[非 Google 進階 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring#advanced-ai-safety)。

OpenAI 旗艦模型在 Agent Platform 上的 ZDR 是在 Google Cloud 專案層級進行設定。既有的直接 OpenAI API ZDR 核准不適用於 Agent Platform，且在 Responses API 請求中設定 `store: false` 也不會在 Agent Platform 上啟用 ZDR。根據預設，使用進階 AI 模型時，Google Cloud 會將提示詞、檔案輸入與回應記錄在 Google 擁有的儲存空間中（位於 `us` 多區域），最長 30 天，用於安全與濫用監控。如果 ZDR 已獲核准並針對某個 Google Cloud 專案的 OpenAI 模型啟用，Google Cloud 不會將這項 30 天記錄套用至該專案中這些 OpenAI 模型的請求。客戶資料絕不會用於訓練或微調模型。

#### 請求並驗證 ZDR

若要為 OpenAI 旗艦模型請求並驗證 ZDR，請依照下列步驟進行：

1. 聯絡您的 Google Cloud 客戶團隊，並提供您需要 ZDR 的 Google Cloud 專案 ID 與編號。

   您的客戶團隊會將 ZDR 請求提交給 OpenAI 審查與核准。OpenAI 核准請求後，Google Cloud 會將 ZDR 設定套用至您經核准的專案，並在 24 小時內散布至所有服務基礎架構。
2. 在 Google Cloud 主控台中，開啟 Model Garden，並前往您經核准專案中已啟用之 OpenAI 模型的模型頁面，確認 ZDR 已啟用。

   請查看模型卡片上的 **Zero Data Retention active** 確認橫幅。在啟用 ZDR 的專案中，不再需要接受進階 AI 安全附錄。

## 後續步驟

總覽

### [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)


瞭解生成式 AI 的一些限制，以及使用生成式 AI 的建議做法。

總覽

### [Gemini for Google Cloud 如何使用您的資料](https://docs.cloud.google.com/gemini/docs/discover/data-governance.md.txt)


瞭解 Gemini for Google Cloud 如何透過生成式 AI 技術遵循 Google 的隱私權承諾。
