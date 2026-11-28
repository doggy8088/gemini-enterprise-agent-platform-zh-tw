---
title: "上傳範例"
original_title: "Upload examples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/upload-examples"
lastmod: "2026-11-20T00:25:30+00:00"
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

建立 Example Store 執行個體後，您就可以開始撰寫範例並上傳到
其中。範例存放區執行個體可儲存的範例數量沒有上限。範例上傳到
Example Store 執行個體後，隨即就能使用。

下列是幾個需要上傳範例的情境：

- 查詢與現有範例無關。

- 模型在某些推理上遇到困難。

- 現有範例未涵蓋您預期的所有函式、結果或
  推理。

只要撰寫格式符合預期的相關範例，您就能達成下列目標：

- 提升 LLM 留意範例並加以運用的能力，
  避免提示詞的微小變動造成回應模式出現非預期變化。

- 降低為無關查詢新增範例可能帶來的負面影響。

- LLM 對相似查詢的表現符合預期。

若 LLM 出現非預期的行為或推理，您可以上傳修正後的
回應，引導模型在後續請求中遵循預期的模式或推理。

本頁的範例讓您根據 LLM 輸出撰寫範例。根據 LLM 輸出撰寫
範例，相較於手動撰寫範例，有下列優勢：

- 根據預期的 LLM 輸出撰寫範例，所需的人工投入較少。

- 根據非預期的 LLM 行為撰寫範例，可以直接
  修正失敗案例。

- 您可以根據表現良好的模型的回應撰寫範例，
  改善其他模型的行為。

## 使用範例改善函式呼叫效能

您可以使用少樣本範例改善函式呼叫
效能，示範下列事項：
\* 何時呼叫特定函式。

- 如何擷取函式呼叫要使用的引數。

- 模型如何根據函式傳回的回應做出回應，
  若是多步驟推理，則是根據多個函式的回應。

如要進一步瞭解函式呼叫，請參閱 [Function calling 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#examples_of_function_calling)。

## 事前準備

使用本頁的 Python 範例之前，您必須先在本機 Python 環境中安裝並初始化
適用於 Example Store 的 Agent Platform SDK。

1. 執行下列指令，安裝適用於 Example Store 的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform>=1.87.0
   ```
2. 使用下列程式碼範例，匯入並初始化適用於 Example Store 的 SDK。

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

## 上傳範例

使用下列範例，將範例上傳到 Example Store 執行個體。每個請求最多可以上傳
五個範例。

### Python

下列範例讓您利用從 LLM 收到的回應，建立範例並上傳到 Example Store 執行個體，進而改善 LLM 行為與函式呼叫效能。使用下列範例之前，請確認您已完成下列事項：

<br />

請依照
[安裝用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/client-libraries.md.txt) 中的 Python 設定說明，並
使用應用程式預設憑證設定驗證。

如需更多資訊，請參閱 [Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


### 根據預期回應上傳範例

在 LLM 回應格式符合預期的情境下，使用下列範例撰寫並上傳範例。此範例讓您傳送
請求、根據回應建立範例，然後將範例上傳
到 Example Store 執行個體。

```python
from vertexai.preview.example_stores import ContentsExample, StoredContentsExample

client = genai.Client(
    http_options=genai_types.HttpOptions(api_version="v1"),
    vertexai=True,
    project="PROJECT_ID",
    location="LOCATION")

user_content = genai_types.Content(
    role="user",
    parts=[genai_types.Part(text="EXAMPLE_QUERY")],
)

response = client.models.generate_content(
    model="MODEL_NAME",
    user_content,
    config=genai_types.GenerateContentConfig(
      tools=[FUNCTION_OR_FUNCTION_DECLARATION]
    )
  )

# Upload example.
example = {
  "contents_example": {
    "contents": [user_content.to_json_dict()],
    "expected_contents": [
      {"content": response.candidates[0].content.to_json_dict()},
      {"content": EXPECTED_FUNCTION_RESPONSE.to_json_dict()},
      {"content": EXPECTED_FINAL_MODEL_RESPONSE.to_json_dict()},
    ],
  },
  "search_key": user_content.parts[0].text,
}
example_store.upsert_examples(examples=[example])
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">LOCATION</var>：您的區域。僅支援 `us-central1`。

- <var translate="no">EXAMPLE_QUERY</var>：向 LLM 或代理程式提出的使用者請求或查詢。

- <var translate="no">MODEL_NAME</var>：模型名稱。例如 `gemini-3.5-flash`。

- <var translate="no">FUNCTION_OR_FUNCTION_DECLARATION</var>：要在請求中使用的函式或函式
  宣告。如需將函式定義為工具的協助，請參閱 [GenAI SDK 的 Function Calling 文件](https://googleapis.github.io/python-genai/#function-calling)。

- <var translate="no">EXPECTED_FUNCTION_RESPONSE</var>：預期函式呼叫的預期函式回應（一個 [`FunctionResponse`object](https://googleapis.github.io/python-genai/genai.html#genai.types.FunctionResponse)）。如需定義函式回應的協助，請參閱 [GenAI SDK 的 Function Calling 文件](https://googleapis.github.io/python-genai/#function-calling)。

- <var translate="no">EXPECTED_FINAL_MODEL_RESPONSE</var>：預期函式呼叫與回應的預期最終模型回應（一個 [`Content` object](https://googleapis.github.io/python-genai/genai.html#genai.types.Content))。

### 上傳範例以修正非預期回應

若 LLM 未依預期產生回應，您可以根據修正後的回應建立範例。這有助於 LLM 在後續請求中遵循預期的
推理。

使用下列範例，將含有修正後回應的範例上傳到
Example Store 執行個體。

```python
user_content = genai_types.Content(
    role="user",
    parts=[genai_types.Part(text="EXAMPLE_QUERY")],
)

example = {
  "contents_example": {
    "contents": [user_content.to_json_dict()],
    "expected_contents": [
      {"content": EXPECTED_FUNCTION_CALL.to_json_dict()},
      {"content": EXPECTED_FUNCTION_RESPONSE.to_json_dict()},
      {"content": EXPECTED_FINAL_MODEL_RESPONSE.to_json_dict()},
    ],
  },
  "search_key": user_content.parts[0].text,
}

example_store.upsert_examples(examples=[example])
```

請替換下列項目：

- <var translate="no">EXAMPLE_QUERY</var>：向 LLM 或代理程式提出的使用者請求或查詢。

- <var translate="no">EXPECTED_FUNCTION_CALL</var>：所提供使用者查詢的預期函式呼叫（一個 [`FunctionCall`object](https://googleapis.github.io/python-genai/genai.html#genai.types.FunctionCall)）。如需定義函式呼叫的協助，請參閱 [GenAI SDK 的 Function Calling 文件](https://googleapis.github.io/python-genai/#function-calling)。

- <var translate="no">EXPECTED_FUNCTION_RESPONSE</var>：預期函式呼叫的預期函式回應（一個 [`FunctionResponse`object](https://googleapis.github.io/python-genai/genai.html#genai.types.FunctionResponse)）。如需定義函式回應的協助，請參閱 [GenAI SDK 的 Function Calling 文件](https://googleapis.github.io/python-genai/#function-calling)。

- <var translate="no">EXPECTED_FINAL_MODEL_RESPONSE</var>：預期函式呼叫與回應的預期最終模型回應（一個 [`Content` object](https://googleapis.github.io/python-genai/genai.html#genai.types.Content))。

### REST


如要將範例上傳到 Example Store 執行個體，請使用
[`exampleStores.upsertExamples`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立範例存放區的區域。唯一支援的區域是 `us-central1`。
- <var class="edit" scope="EXAMPLE_STORE_ID" translate="no">EXAMPLE_STORE_ID</var>：您要上傳範例的 Example Store 執行個體 ID。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:upsertExamples
```


請求 JSON 主體：

```
{
  "examples": [
      {
          "stored_contents_example": {
              "contents_example": {
                  "contents": [
                      {
                          "role": "user",
                          "parts": [
                              {
                                  "text": "Is there a store in Mountain View, CA that I can visit to try the new Pixel 8 Pro?"
                              }
                          ]
                      }
                  ],
                  "expected_contents": [
                      {
                          "content": {
                              "role": "model",
                              "parts": [
                                  {
                                      "text": ""Yes, there is a store located at 2000 N Shoreline Blvd, Mountain View, CA 94043, US."
                                  }
                              ]
                          }
                      }
                  ]
              },
              "search_key_generation_method": {
                  "last_entry": {}
              }
          }
      }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:upsertExamples"
```

#### PowerShell

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:upsertExamples" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應，其中 <var translate="no">EXAMPLE_ID</var>
代表為該範例產生的數字 ID。

#### Response

```
{
  "results": [
    {
      "example": {
        "exampleId": "exampleTypes/stored_contents_example/examples/EXAMPLE_ID",
        "storedContentsExample": {
          "searchKey": "Is there a store in Mountain View, CA that I can visit to try the new Pixel 8 Pro?",
          "contentsExample": {
            "contents": [
              {
                "role": "user",
                "parts": [
                  {
                    "text": "Is there a store in Mountain View, CA that I can visit to try the new Pixel 8 Pro?"
                  }
                ]
              }
            ],
            "expectedContents": [
              {
                "content": {
                  "role": "model",
                  "parts": [
                    {
                      "text": ""Yes, there is a store located at 2000 N Shoreline Blvd, Mountain View, CA 94043, US."
                    }
                  ]
                }
              }
            ]
          },
          "searchKeyGenerationMethod": {
            "lastEntry": {}
          }
        }
      }
    }
  ]
}
```

<br />

## 後續步驟

- 瞭解如何 [擷取範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/retrieve-examples.md.txt)。
