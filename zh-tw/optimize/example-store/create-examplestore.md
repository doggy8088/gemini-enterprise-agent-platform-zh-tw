---
title: "建立 Example Store 執行個體"
original_title: "Create Examplestore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore"
lastmod: "2026-11-20T00:24:58+00:00"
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

本頁說明如何建立新的 Example Store 執行個體，或重複使用
現有的 Example Store 執行個體。開發 LLM 應用程式時，您可以將範例儲存在 Example Store
中，並動態擷取這些範例，用於您的 LLM 提示詞。

如要使用少樣本範例教導 LLM 或代理程式，您必須
先為您的專案和位置建立或重複使用 Example Store 執行個體，
然後將範例上傳到其中。

對於每個專案和位置，您最多可以擁有
50 個 Example Store 執行個體。建立 Example Store 執行個體後，您
可以在多個 LLM 應用程式與代理程式之間共用它。

佈建 Example Store 執行個體有兩種方式：

- **建立新的 Example Store 執行個體**：當您建立新的 Example Store
  執行個體時，您需要指定嵌入模型，Example Store 會使用它來
  判斷哪些範例與使用者的查詢相關。Example Store
  支援下列嵌入模型：

  - `text-embedding-005`

  - `text-multilingual-embedding-002`

  建立 Example Store 執行個體後，您無法變更嵌入模型
  。如果您想使用不同的嵌入模型，您必須建立
  另一個 example store。如需文字嵌入的詳細資訊，請參閱
  [Get text embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。

  <br />

- **重複使用現有的 Example Store 執行個體**：Example Store 執行個體的設計可供
  多個代理程式使用，因此您可以跨 LLM 應用程式存取已儲存的範例。
  重複使用現有的 Example Store
  執行個體時，您無法變更嵌入模型。

## 事前準備

使用本頁的 Python 範例之前，請先在您的本機 Python 環境中安裝並初始化
Agent Platform SDK。

1. 執行下列指令，安裝 Example Store 用的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform>=1.87.0
   ```
2. 使用下列程式碼範例，匯入並初始化 Example Store 用的 SDK。

   ```python
   import vertexai
   from vertexai.preview import example_stores

   vertexai.init(
     project="PROJECT_ID",
     location="LOCATION"
   )
   ```

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：您的專案 ID。

   - <var translate="no">LOCATION</var>：您的區域。僅支援 `us-central1`。

## 建立 Example Store 執行個體

使用下列範例，為指定的專案
和位置建立 Example Store 執行個體。請注意，建立 Example Store 執行個體需要幾分鐘的時間。

### Python


嘗試此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需詳細資訊，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import vertexai
from vertexai.preview import example_stores

vertexai.init(
    project="PROJECT_ID",
    location="LOCATION"
)

my_example_store = example_stores.ExampleStore.create(
    example_store_config=example_stores.ExampleStoreConfig(
        vertex_embedding_model="EMBEDDING_MODEL"
    )
)
```

請替換下列項目：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立 example store 的區域。唯一支援的區域是 `us-central1`。
- <var class="edit" scope="EMBEDDING_MODEL" translate="no">EMBEDDING_MODEL</var>：Example Store 執行個體用來判斷哪些範例與使用者查詢相關的嵌入模型。Example Store 支援下列嵌入模型：
  - `text-embedding-005`
  - `text-multilingual-embedding-002`

### REST


如要建立 [`ExampleStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores.md.txt)
資源，請使用
[`exampleStores.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立 Example Store 執行個體的區域。唯一支援的區域是 `us-central1`。
- <var class="edit" scope="DISPLAY_NAME" translate="no">DISPLAY_NAME</var>：Example Store 執行個體的名稱。
- <var class="edit" scope="EMBEDDING_MODEL" translate="no">EMBEDDING_MODEL</var>：Example Store 執行個體用來判斷哪些範例與使用者查詢相關的嵌入模型。Example Store 支援下列嵌入模型：
  - `textembedding-gecko@003`
  - `text-embedding-004`
  - `text-multilingual-embedding-002`


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores
```


JSON 請求主體：

```
{
  "display_name": "DISPLAY_NAME",
  "example_store_config": {"vertex_embedding_model": EMBEDDING_MODEL}
}

```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores"
```

#### PowerShell

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應，其中 <var translate="no">EXAMPLE_STORE_ID</var>
代表 Example Store 執行個體的 ID。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID/operations/",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateExampleStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2024-10-10T02:06:10.417111Z",
      "updateTime": "2024-10-10T02:06:10.417111Z"
    }
  }
}
```

<br />

## 重複使用現有的 Example Store 執行個體

使用下列範例，重複使用指定
專案和位置的現有 Example Store 執行個體。

### Python


嘗試此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需詳細資訊，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import vertexai
from vertexai.preview import example_stores

vertexai.init(
    project="PROJECT_ID",
    location="LOCATION"
)

example_store = example_stores.ExampleStore(
    "EXAMPLE_STORE_NAME")
```

請替換下列項目：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立 example store 的區域。唯一支援的區域是 `us-central1`。
- <var class="edit" scope="EXAMPLE_STORE_NAME" translate="no">EXAMPLE_STORE_NAME</var>：您要重複使用的 Example Store 執行個體名稱。

<br />

## 後續步驟

- [將範例上傳至 Example Store 執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/upload-examples.md.txt)
