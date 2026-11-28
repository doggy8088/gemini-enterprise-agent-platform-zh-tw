---
title: "擷取範例"
original_title: "Retrieve examples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/retrieve-examples"
lastmod: "2026-11-20T00:25:09+00:00"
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

本頁說明如何從 Example Store 擷取範例。
擷取範例有下列選項：

- [`FetchExamples`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/retrieve-examples.md.txt#fetch-examples)：擷取完全符合篩選條件的所有範例。當範例數量不多，或需要較低延遲時，請使用此選項。

- [`SearchExamples`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/retrieve-examples.md.txt#search-examples)：利用使用者查詢與已儲存範例之間的相似度搜尋來擷取範例。若範例數量龐大，請使用此選項。

## 事前準備

使用本頁的 Python 範例之前，請先在本機 Python 環境中安裝並初始化
Agent Platform SDK。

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

## 擷取範例

使用下列範例來擷取範例。`FetchExamples` 會擷取完全符合篩選條件的所有範例。

### Agent Platform SDK

下列程式碼會傳回 Example Store 中的所有範例，每頁最多 100 個：

```python
from vertexai.preview import example_stores

example_store = example_stores.ExampleStore(EXAMPLE_STORE_NAME)
# Returns the dictionary representation of FetchExamplesResponse.
examples = example_store.fetch_examples()
```

您可以使用 `function_names` 指定一或多個篩選條件，限制傳回哪些範例。下列範例只傳回包含 `flight_booking_tool` 與 `hotel_booking_tool` 函式的範例：

```python
# Returns examples that include either tool.
example_store.fetch_examples(
    filter={
        "function_names": {
            "values": ["flight_booking_tool", "hotel_booking_tool"],
            "array_operator": "CONTAINS_ANY"
        }
    }
)

# Returns examples that include *both* tools.
example_store.fetch_examples(
    filter={
        "function_names": {
            "values": ["flight_booking_tool", "hotel_booking_tool"],
            "array_operator": "CONTAINS_ALL"
        }
    }
)
```

您可以使用 `search_keys` 篩選條件，依搜尋鍵限制傳回哪些範例。

```python
# Returns examples that include any of the following search keys.
example_store.fetch_examples(
    filter={"search_keys": ["How do I get to the airport?"]}
)
```

您可以使用 `example_ids` 篩選條件，依範例 ID 限制傳回哪些範例。範例 ID 使用 `exampleTypes/stored_contents_example/examples/<var>EXAMPLE_ID</var>` 格式，其中 <var translate="no">EXAMPLE_ID</var> 代表為該範例產生的數字 ID。

```python
# Returns examples that have any of the following Example IDs.
example_store.fetch_examples(
  example_ids=["exampleTypes/stored_contents_example/examples/09b1d383f92c47e7a2583a44ebbc7854"]
)
```

### REST API

如要擷取範例，請使用 `exampleStores.fetchExamples` 方法傳送 POST 請求。

範例請求 JSON 主體中指定的 `function_names` 篩選條件，只會傳回包含 `flight_booking_tool` 與 `hotel_booking_tool` 函式的範例：


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立範例存放區的區域。唯一支援的區域是 `us-central1`。
- <var class="edit" scope="EXAMPLE_STORE_ID" translate="no">EXAMPLE_STORE_ID</var>：您要上傳範例的 Example Store 執行個體 ID。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:fetchExamples
```


請求 JSON 主體：

```
{
  "stored_contents_example_filter": {
    "function_names": {
      "values": ["flight_booking_tool", "hotel_booking_tool"],
      "array_operator": "CONTAINS_ANY"
     }
  }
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
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:fetchExamples"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/exampleStores/EXAMPLE_STORE_ID:fetchExamples" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應，其中 <var translate="no">EXAMPLE_ID</var>
代表為該範例產生的 ID。

#### Response

```
{'examples': [{'exampleId': 'exampleTypes/stored_contents_example/examples/EXAMPLE_ID',
 'storedContentsExample': {'searchKey': 'What is the weather like in Boston?',
  'contentsExample': {'contents': [{'role': 'user',
     'parts': [{'text': 'What is the weather like in Boston?'}]}],
   'expectedContents': [{'content': {'parts': [{'functionCall': {'name': 'get_current_weather',
         'args': {'location': 'New York, NY'}}}]}},
    {'content': {'parts': [{'functionResponse': {'name': 'get_current_weather',
         'response': {'humidity': 65.0,
          'description': 'Partly Cloudy',
          'icon': 'partly-cloudy',
          'temperature': 38.0,
          'location': 'New York, NY',
          'wind': {'speed': 10.0, 'direction': 'NW'}}}}]}},
    {'content': {'role': 'model',
      'parts': [{'text': 'The weather in NYC is 38 degrees and partly cloudy.'}]}}]}}}],
 'nextPageToken': 'ElNidWlsdF9pbl9leGFtcGxlcy9zdG9yZWRfY29udGVudHNfZXhhbXBsZS9leGFtcGxlcy81MGVmM2E5ZjliNjc0MzRkYjg2ZDczMWVjYzNmOTdlYQ=='}
```

<br />

## 搜尋範例

Example Store 會根據 `stored_contents_example_key` 與已儲存範例搜尋鍵之間的相似度分數，找出最相關的範例。使用與對話相關的範例，有助於模型學會預期行為。

### Agent Platform SDK

使用下列程式碼範例，透過 Agent Platform SDK for Python 搜尋相關範例：

```python
example_store.search_examples(
    parameters={
        "stored_contents_example_key": "what's the weather in nyc"
    },
    # Only fetch the most similar examaple. The default value is 3.
    top_k=1
)

"""
Response -- dictionary representation of SearchExamplesResponse.
{'results': [{'example': {'exampleId': 'exampleTypes/stored_contents_example/examples/16834837b178453783e471b459d99195',
    'storedContentsExample': {'searchKey': 'What is the weather like in Boston?',
    'contentsExample': {'contents': [{'role': 'user',
        'parts': [{'text': 'What is the weather like in Boston?'}]}],
      'expectedContents': [{'content': {'parts': [{'functionCall': {'name': 'get_current_weather',
            'args': {'location': 'New York, NY'}}}]}},
      {'content': {'parts': [{'functionResponse': {'name': 'get_current_weather',
            'response': {'humidity': 65.0,
            'description': 'Partly Cloudy',
            'icon': 'partly-cloudy',
            'temperature': 38.0,
            'location': 'Boston, MA',
            'wind': {'speed': 10.0, 'direction': 'NW'}}}}]}},
      {'content': {'role': 'model',
        'parts': [{'text': 'The weather in Boston is 38 degrees and partly cloudy.'}]}}]}}},
  'similarityScore': 0.73527116}]}
"""
```

您可以使用 `function_names` 篩選條件，限制哪些範例納入相似度搜尋。

```python
example_store.search_examples(
  parameters={
    "stored_contents_example_key": "What's the weather in nyc",
    "function_names": {
      "values": ["weather_tool", "hotel_booking_tool"],
      "array_operator": "CONTAINS_ANY"
    }
  }
)
```
