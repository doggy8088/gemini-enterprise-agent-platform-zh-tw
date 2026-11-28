---
title: "使用 Claude"
original_title: "Use Claude"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude"
lastmod: "2026-11-24T22:42:28+00:00"
---

您可以使用 Anthropic 的 SDK 或 curl 指令，透過下列模型名稱向 Gemini Enterprise Agent Platform 端點傳送請求：

- Anthropic 的 Claude Sonnet 5.5 on Google Cloud，請使用 `claude-sonnet-5-5`
- Anthropic 的 Claude Fable 5.2 on Google Cloud，請使用 `claude-fable-5-2`
- Anthropic 的 Claude Fable 5.1 on Google Cloud，請使用 `claude-fable-5-1`
- Anthropic 的 Claude Sonnet 5 on Google Cloud，請使用 `claude-sonnet-5`
- Anthropic 的 Claude Opus 5.5 on Google Cloud，請使用 `claude-opus-5-5`
- Anthropic 的 Claude Opus 5 on Google Cloud，請使用 `claude-opus-5`
- Anthropic 的 Claude Fable 5 on Google Cloud，請使用 `claude-fable-5`
- Anthropic 的 Claude Opus 4.8 on Google Cloud，請使用 `claude-opus-4-8`
- Anthropic 的 Claude Opus 4.7 on Google Cloud，請使用 `claude-opus-4-7`
- Anthropic 的 Claude Opus 4.6 on Google Cloud，請使用 `claude-opus-4-6`
- Anthropic 的 Claude Sonnet 4.6 on Google Cloud，請使用 `claude-sonnet-4-6`
- Anthropic 的 Claude Opus 4.5 on Google Cloud，請使用 `claude-opus-4-5`
- Anthropic 的 Claude Sonnet 4.5 on Google Cloud，請使用 `claude-sonnet-4-5`
- Claude 3.7 Sonnet on Google Cloud，請使用 `claude-3-7-sonnet`
- Claude 3.5 Sonnet v2 on Google Cloud，請使用 `claude-3-5-sonnet-v2`
- Anthropic 的 Claude Haiku 5.5 on Google Cloud，請使用 `claude-haiku-5-5`
- Anthropic 的 Claude Haiku 4.5 on Google Cloud，請使用 `claude-haiku-4-5`
- Claude 3.5 Haiku on Google Cloud，請使用 `claude-3-5-haiku`
- Claude 3.5 Sonnet on Google Cloud，請使用 `claude-3-5-sonnet`
- Claude 3 Opus on Google Cloud，請使用 `claude-3-opus`
- Claude 3 Haiku on Google Cloud，請使用 `claude-3-haiku`

> [!NOTE]
> **注意：** 圖片檔案大小上限為 5 MB，單一請求最多可包含 100 張圖片。

### 開始之前

Anthropic 強制執行禁止特定經銷商轉售其產品的政策。如果您的 Google Cloud 帳單帳戶是由被禁止的經銷商管理，您將無法接受服務條款或啟用 Claude 模型。若發生此情況，請直接聯絡您的經銷商。

> [!NOTE]
> **注意：** 如果是在 Assured Workloads 邊界內透過 Marketplace 啟用 Claude 模型，您可能需要為 `cloudcommerceconsumerprocurement.googleapis.com` 與 `commerceagreement.googleapis.com` 建立例外。例外處理程序的詳細資訊，請參閱[新增違規例外](https://docs.cloud.google.com/assured-workloads/docs/monitor-folder.md.txt#exception)。

若要搭配 Gemini Enterprise Agent Platform 使用 Anthropic Claude 模型，您必須執行下列步驟。必須啟用 Agent Platform API（`aiplatform.googleapis.com`）才能使用 Gemini Enterprise Agent Platform。如果您已有啟用 Agent Platform API 的專案，可以直接使用該專案，不必另外建立新專案。

請確認您具備啟用及使用合作夥伴模型所需的權限。如需更多資訊，請參閱[授予必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#grant-permissions)。

1. 前往下列任一 Model Garden 模型卡，然後按一下「Enable」：
   - [前往 Anthropic 的 Claude Sonnet 5.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5)
   - [前往 Anthropic 的 Claude Fable 5.2 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)
   - [前往 Anthropic 的 Claude Fable 5.1 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1)
   - [前往 Anthropic 的 Claude Sonnet 5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5)
   - [前往 Anthropic 的 Claude Opus 5.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5)
   - [前往 Anthropic 的 Claude Opus 5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5)
   - [前往 Anthropic 的 Claude Fable 5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)
   - [前往 Anthropic 的 Claude Opus 4.8 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8)
   - [前往 Anthropic 的 Claude Opus 4.7 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7)
   - [前往 Anthropic 的 Claude Opus 4.6 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6)
   - [前往 Anthropic 的 Claude Sonnet 4.6 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6)
   - [前往 Anthropic 的 Claude Opus 4.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5)
   - [前往 Anthropic 的 Claude Sonnet 4.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5)
   - [前往 Anthropic 的 Claude Haiku 5.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5)
   - [前往 Anthropic 的 Claude Haiku 4.5 on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5)
   - [前往 Claude 3.5 Haiku on Google Cloud 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku)

Anthropic 建議您啟用提示詞與完成內容活動的 30 天記錄，以記錄任何模型濫用情形。如要啟用記錄功能，請參閱[記錄請求與回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging)。

如要記錄每個 Claude 請求的 token 數量、延遲與錯誤，但不儲存提示詞或回應，請參閱[記錄推論請求中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)。如要從主控台開啟此功能，請參閱[在主控台中啟用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-console)。

### 使用 Anthropic SDK

您可以使用 [Anthropic Claude SDK](https://pypi.org/project/anthropic/) 向 Anthropic Claude 模型發出 API 請求。如需更多資訊，請參閱下列資源：

- [Claude messages API 參考文件](https://docs.anthropic.com/claude/reference/messages_post)
- [Anthropic Python API 程式庫](https://github.com/anthropics/anthropic-sdk-python)
- [Anthropic Gemini Enterprise Agent Platform TypeScript API 程式庫](https://github.com/anthropics/anthropic-sdk-typescript/tree/main/packages/vertex-sdk)

#### 使用 Anthropic Vertex SDK 對 Claude 模型進行串流呼叫

下列程式碼範例使用 Anthropic Vertex SDK，對 Claude 模型進行串流呼叫。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

下列範例使用區域端點。若要使用多區域或全球端點，請參閱[指定多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#multi-region) 或[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#global)。

    # TODO(developer): Vertex AI SDK - uncomment below & run
    # pip3 install --upgrade --user google-cloud-aiplatform
    # gcloud auth application-default login
    # pip3 install -U 'anthropic[vertex]'

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"

    from anthropic import AnthropicVertex

    client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
    result = []

    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": "Send me a recipe for banana bread.",
            }
        ],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            result.append(text)

    # Example response:
    # Here's a simple recipe for delicious banana bread:
    # Ingredients:
    # - 2-3 ripe bananas, mashed
    # - 1/3 cup melted butter
    # ...
    # ...
    # 8. Bake for 50-60 minutes, or until a toothpick inserted into the center comes out clean.
    # 9. Let cool in the pan for a few minutes, then remove and cool completely on a wire rack.

#### 使用 Anthropic Vertex SDK 對 Claude 模型進行一元呼叫

下列程式碼範例使用 Anthropic Vertex SDK，對 Claude 模型進行一元（unary）呼叫。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

下列範例使用區域端點。若要使用多區域或全球端點，請參閱[指定多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#multi-region) 或[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#global)。

    # TODO(developer): Vertex AI SDK - uncomment below & run
    # pip3 install --upgrade --user google-cloud-aiplatform
    # gcloud auth application-default login
    # pip3 install -U 'anthropic[vertex]'

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"

    from anthropic import AnthropicVertex

    client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": "Send me a recipe for banana bread.",
            }
        ],
    )
    print(message.model_dump_json(indent=2))
    # Example response:
    # {
    #   "id": "msg_vrtx_0162rhgehxa9rvJM5BSVLZ9j",
    #   "content": [
    #     {
    #       "text": "Here's a simple recipe for delicious banana bread:\n\nIngredients:\n- 2-3 ripe bananas...
    #   ...

### 使用 curl 指令

您可以使用 curl 指令向 Gemini Enterprise Agent Platform 端點發出請求。curl 指令會指定您要使用的受支援 Claude 模型。

下列主題將說明如何建立 curl 指令，並附上 curl 指令範例。

### REST

如要使用 Agent Platform API 測試文字提示詞，請向發布者模型端點傳送 POST 請求。下列範例使用區域端點。若要使用多區域或全球端點，請參閱[指定多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#multi-region) 或[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#global)。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Anthropic Claude 模型的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)。若要使用全球端點，請參閱[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#global)。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的[模型名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#model-list)。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。Claude 模型以交替的 `user` 與 `assistant` 輪次運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接從該訊息的內容接續。您可以用這個方式限制模型回應的一部分。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。串流回應可降低使用者感受到的延遲。設為 `true` 可串流回應，設為 `false` 可一次回傳完整回應。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_TOKENS" translate="no">MAX_TOKENS</var>：回應中最多可產生的 token 數量。一個 token 約為 3.5 個字元。100 個 token 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。
- <var class="edit" scope="TOP_P" translate="no">TOP_P</var>（選用）：Top-P 會改變模型選取輸出 token 的方式。token 會依機率由高至低選取，直到機率總和等於 top-P 值為止。例如，若 token A、B、C 的機率分別為 0.3、0.2、0.1，而 top-P 值為 `0.5`，模型會使用溫度參數從 A 或 B 中選出下一個 token，並將 C 排除在候選之外。

  若要隨機性較低的回應請指定較低的值，若要隨機性較高的回應請指定較高的值。
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>（選用）：Top-K 會改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中機率最高者（也稱為貪婪解碼）；top-K 為 `3` 則表示下一個 token 會使用溫度參數，從機率最高的三個 token 中選出。

  在每個 token 選取步驟中，會先對機率最高的 top-K 個 token 進行取樣。接著再依 top-P 進一步篩選 token，最終使用溫度取樣選出 token。

  若要隨機性較低的回應請指定較低的值，若要隨機性較高的回應請指定較高的值。
- <var class="edit" scope="THINKING_TYPE" translate="no">TYPE</var>：對於 Claude 3.7 Sonnet on Google Cloud 及更新的 Claude 模型，若要啟用延伸思考模式，請指定 `enabled`。
- <var class="edit" scope="THINKING_BUDGET" translate="no">BUDGET_TOKENS</var>：如果您啟用延伸思考，必須指定模型可用於其內部推理的 token 數量，作為輸出的一部分。較大的預算能針對複雜問題進行更徹底的分析，並提升回應品質。您必須指定大於或等於 `1024` 且小於 `MAX_TOKENS` 的值。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict
```


請求 JSON 主體：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "thinking": {
    "type": "TYPE",
    "budget_tokens": BUDGET_TOKENS
  }
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### Response

```
{
  "id":"msg_012NDLxqh6LsztWCU7zTb14C",
  "type":"message",
  "role":"assistant",
  "content":[{
    "type":"text",
    "text":"Hello! Nice to meet you."
  }],
  "model":"claude-2.1",
  "stop_reason":"end_turn",
  "stop_sequence":null,
  "usage":{
    "input_tokens":11,
    "output_tokens":11
  }
}
```

#### curl 指令範例

```bash
MODEL_ID="MODEL"
LOCATION="us-central1"
PROJECT_ID="PROJECT_ID"

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:streamRawPredict -d \
'{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [{
    "role": "user",
    "content": "Hello!"
  }],
  "max_tokens": 50,
  "stream": true}'
```

### 工具使用（函式呼叫）

Anthropic Claude 模型支援工具與函式呼叫，可強化模型的能力。如需更多資訊，請參閱 Anthropic 文件中的 [Tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)。Gemini Enterprise Agent Platform 上的 Claude 模型支援用戶端工具，但不支援伺服器工具。

下列範例示範如何使用 SDK 或 curl 指令來使用工具。這些範例會搜尋舊金山附近目前營業中的餐廳。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

下列範例使用區域端點。若要使用多區域或全球端點，請參閱[指定多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#multi-region) 或[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#global)。

    # TODO(developer): Vertex AI SDK - uncomment below & run
    # pip3 install --upgrade --user google-cloud-aiplatform
    # gcloud auth application-default login
    # pip3 install -U 'anthropic[vertex]'
    from anthropic import AnthropicVertex

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"

    client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        tools=[
            {
                "name": "text_search_places_api",
                "description": "returns information about a set of places based on a string",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "textQuery": {
                            "type": "string",
                            "description": "The text string on which to search",
                        },
                        "priceLevels": {
                            "type": "array",
                            "description": "Price levels to query places, value can be one of [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE, PRICE_LEVEL_EXPENSIVE, PRICE_LEVEL_VERY_EXPENSIVE]",
                        },
                        "openNow": {
                            "type": "boolean",
                            "description": "whether those places are open for business.",
                        },
                    },
                    "required": ["textQuery"],
                },
            }
        ],
        messages=[
            {
                "role": "user",
                "content": "What are some affordable and good Italian restaurants open now in San Francisco??",
            }
        ],
    )
    print(message.model_dump_json(indent=2))
    # Example response:
    # {
    #   "id": "msg_vrtx_018pk1ykbbxAYhyWUdP1bJoQ",
    #   "content": [
    #     {
    #       "text": "To answer your question about affordable and good Italian restaurants
    #       that are currently open in San Francisco....
    # ...

### REST

下列範例使用區域端點。若要使用多區域或全球端點，請參閱[指定多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#multi-region) 或[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#global)。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Anthropic Claude 模型的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)。若要使用全球端點，請參閱[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#global)。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要使用的[模型名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#model-list)。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。Claude 模型以交替的 `user` 與 `assistant` 輪次運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接從該訊息的內容接續。您可以用這個方式限制模型回應的一部分。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。串流回應可降低使用者感受到的延遲。設為 `true` 可串流回應，設為 `false` 可一次回傳完整回應。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_TOKENS" translate="no">MAX_TOKENS</var>：回應中最多可產生的 token 數量。一個 token 約為 3.5 個字元。100 個 token 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```


請求 JSON 主體：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "tools": [
    {
      "name": "text_search_places_api",
      "description": "Returns information about a set of places based on a string",
      "input_schema": {
        "type": "object",
        "properties": {
          "textQuery": {
            "type": "string",
            "description": "The text string on which to search"
          },
          "priceLevels": {
            "type": "array",
            "description": "Price levels to query places, value can be one of [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE, PRICE_LEVEL_EXPENSIVE, PRICE_LEVEL_VERY_EXPENSIVE]",
          },
          "openNow": {
            "type": "boolean",
            "description": "Describes whether a place is open for business at
            the time of the query."
          },
        },
        "required": ["textQuery"]
      }
    }
  ],
  "messages": [
    {
      "role": "user",
      "content": "What are some affordable and good Italian restaurants that are open now in San Francisco??"
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### Response

```
{
  "id": "msg_vrtx_01ErR7VMNQdnvDt3n7Nmc4ER",
  "type": "message",
  "role": "assistant",
  "model": "claude-3-opus-20240229",
  "content": [
    {
      "type": "text",
      "text": "\nTo find affordable and good Italian restaurants that are currently open in San Francisco, the text_search_places_api tool seems most relevant. \n\nThe required textQuery parameter can be inferred as \"Italian restaurants in San Francisco\", since the user specified Italian restaurants and the location of San Francisco.\n\nTwo optional parameters are also relevant:\nopenNow - this should be set to true, since the user specified they want restaurants open now\npriceLevels - to find affordable restaurants, this can be set to [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE]\n\nWith the textQuery provided and the two optional parameters that can help narrow the results to match the user's criteria, we have enough information to make a good call to the text_search_places_api tool to try to answer the user's request.\n"
    },
    {
      "type": "tool_use",
      "id": "toolu_vrtx_01TAJCTkxe8HhRoaQ69N4ouP",
      "name": "text_search_places_api",
      "input": {
        "textQuery": "Italian restaurants in San Francisco",
        "openNow": true,
        "priceLevels": [
          "PRICE_LEVEL_INEXPENSIVE",
          "PRICE_LEVEL_MODERATE"
        ]
      }
    }
  ],
  "stop_reason": "tool_use",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 727,
    "output_tokens": 308
  }
}
```

<br />

### 使用 Agent Studio

對於部分 Anthropic Claude 模型，您可以使用 Agent Studio 在 Google Cloud 主控台中快速建立原型並測試生成式 AI 模型。舉例來說，您可以使用 Agent Studio 將 Claude 模型的回應與 Gemini 等其他支援的模型進行比較。

如需更多資訊，請參閱[快速入門：使用 Agent Studio 將文字提示詞傳送至 Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart)。
