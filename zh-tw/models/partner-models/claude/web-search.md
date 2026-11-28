---
title: "網路搜尋"
original_title: "Web Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search"
lastmod: "2026-11-24T22:39:00+00:00"
---

網路搜尋是一項能讓 Claude 模型以網路即時資料擴充自身知識的功能。Claude 模型會使用第三方搜尋供應商來提供網路搜尋功能。網路搜尋功能特別適合需要精確引用來源的 RAG（Retrieval-Augmented Generation，檢索增強生成）應用。

網路搜尋功能非常適合以下使用案例：

- **擷取最新技術文件**：軟體開發人員可以向 Claude 詢問最新的 API 文件或技術規格，Claude 能直接從來源文件擷取並綜整資訊。
- **蒐集商業與市場資訊**：商業分析師可以蒐集目前的市場資料、公司資訊或產業新聞，以支援決策流程
- **協助研究**：知識工作者可以把 Claude 當作研究助理，從多個網路來源尋找、綜整並說明資訊，同時維持引用正確無誤
- **支援客戶**：客戶服務應用程式可以從公司網站存取最新的產品資訊、價格或支援文件

## 支援的模型

Gemini Enterprise Agent Platform 為以下 Anthropic Claude 模型支援網路搜尋：

- [Anthropic's Claude Sonnet 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5)
- [Anthropic's Claude Fable 5.2 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)
- [Anthropic's Claude Fable 5.1 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1)
- [Anthropic's Claude Sonnet 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5)
- [Anthropic's Claude Opus 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5)
- [Anthropic's Claude Opus 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5)
- [Anthropic's Claude Fable 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)
- [Anthropic's Claude Opus 4.8 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8)
- [Anthropic's Claude Opus 4.7 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7)
- [Anthropic's Claude Opus 4.6 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6)
- [Anthropic's Claude Sonnet 4.6 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6)
- [Anthropic's Claude Opus 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5)
- [Anthropic's Claude Sonnet 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5)
- [Anthropic's Claude Haiku 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5)
- [Anthropic's Claude Haiku 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5)

<br />

## 控制網路搜尋的存取權

網路搜尋功能需要公開網際網路存取權。對於隸屬某個機構的專案，機構政策限制 `constraints/vertexai.allowedPartnerModelFeatures` 預設會停用網路搜尋。網路搜尋遭到禁止時，包含 `web_search_20250305` 工具的請求會失敗並回傳 `HTTP 400 FAILED_PRECONDITION` 錯誤；不使用網路搜尋的請求則不受影響。

如要啟用網路搜尋，具備機構政策管理員角色（`roles/orgpolicy.policyAdmin`）的管理員必須將 `publishers/anthropic:web_search` 或 `publishers/anthropic/models/MODEL_NAME:web_search` 加入該限制的 `allowedValues`。

此外，您也可以設定機構政策限制 `constraints/vertexai.allowedModels`，以限制 Claude 模型的存取權。
**重要事項：** 以下模型版本自 2026 年 12 月 2 日起，將強制執行網路搜尋的預設拒絕：

- Claude Opus 4.5 (`claude-opus-4-5`)
- Claude Sonnet 4.5 (`claude-sonnet-4-5`)
- Claude Haiku 4.5 (`claude-haiku-4-5`)

為確保這些模型版本在 2026 年 12 月 2 日當天或之後仍能繼續存取網路搜尋，請在 2026 年 12 月 2 日之前設定機構政策 `constraints/vertexai.allowedPartnerModelFeatures`，允許網路搜尋。

如需設定機構政策限制的詳細說明，請參閱
[控制 Model Garden 模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt#enable-web-search)。

## 使用網路搜尋

> [!IMPORTANT]
> **重要：** 您是透過 `web_search_20250305` 工具來叫用網路搜尋功能。如果已設定 [VPC-SC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，任何使用 `web_search_20250305` 工具的請求都會遭到封鎖。

在 API 請求中提供 Anthropic 網路搜尋工具定義（`web_search_20250305`），即可啟用網路搜尋。

例如，以下程式碼片段使用網路搜尋來擷取即時天氣資訊：

```python
response = await client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": "What is the weather in San Francisco?"
    }],
    tools=[{
        "type": "web_search_20250305",
        "name": "web_search",
        "max_uses": 5
    }]
)
```

您也可以使用選用欄位來指定允許與封鎖的網域。例如：

```python
tools=[{
  ...
  # Only one of allowed_domains and blocked_domains can be provided.
  # allowed_domains excludes everything except the specified domains
    "allowed_domains": ["example.com", "example.org"],

  # blocked_domains includes everything except the specified domains
  # Use the `NOT site:` search operator
    "blocked_domains": ["example.net"],
}]
```

如需選用欄位的詳細資訊，請參閱 [Claude 網路搜尋工具文件](https://docs.claude.com/en/docs/agents-and-tools/tool-use/web-search-tool#tool-definition)

當模型判定需要網路搜尋時，API 會持續叫用網路搜尋工具，直到不再需要任何工具呼叫為止。回應會包含中間搜尋的詳細資訊，且結果經過加密。

以下程式碼片段是包含網路搜尋的回應範例：

```javascript
{
  ...
  "role": "assistant",
  "content": [
    // Initial output from the model
    {
      "type": "text",
      "text": "I need to search the web to answer this question about the weather in San Francisco."
    },
    {
      "type": "server_tool_use",
      "id": "srvtoolu_9a90a390a",
      "name": "web_search",
      "input": {
        "query": "What is the weather in San Francisco?",
      }
    },
    // API sees an `</antml:function_calls>` stop sequence here, sees that
    // the tool use is for a server-side tool, and then runs that
    // tool. If there is a mix of client and server-side, the API would
    // need to return to the client and let it pass back client tool results
    // before continuing with server tools.
    {
      "type": "web_search_tool_result",
      // "name": "web_search", use this to determine what types of blocks are inside `content`
      "tool_use_id": "srvtoolu_9a90a390a",
      "content": [
        {
          "type": "web_search_result",
          "uri": "https://weather.com",
          "title": "National and Local Weather",
          "encrypted_content": "eyJlbmNyeXB0ZWRfa2V5Ijoic2VjcmV0LW...", // encrypted list of snippets from the web search provider
        },
        {
          "type": "web_search_result",
          "uri": "https://accuweather.com",
          "title": "San Francisco, CA Hourly Weather",
          "encrypted_content": "yaJlbmNyeXB0ZWRfa2V5Ijoic2VjcmV0LW...", // encrypted list of snippets from the web search provider
        },
      ],
    },
    // Server starts a new sampling run with the above content appended (unencrypted)
    // to the original request. Everything below is completion content from the
    // second sampling run.
    {
      "type": "text",
      "text": "The current weather in San Francisco, CA is 65 degrees Fahrenheit and partly cloudy."
    }
  ],
  // Server output is no longer 1-to-1 with a single sampling run. From the
  // user's perspective, there is just one "Message" with a single id
  "id": "msg_a930390d3",
  "usage": {
    "input_tokens": 3029,
    "output_tokens": 6039,
    "server_tool_use": {
      "web_search_requests": 2
    }
  },
  "stop_reason": "end_turn"
}
```

## 搭配網路搜尋進行串流

啟用串流時，模型會將搜尋事件作為串流的一部分回傳。例如：

```javascript
// Claude's decision to search

event: content_block_start
data: {"type": "content_block_start", "index": 1, "content_block": {"type": "server_tool_use", "id": "srvtoolu_xyz789", "name": "web_search"}}

// Search query streamed
event: content_block_delta
data: {"type": "content_block_delta", "index": 1, "delta": {"type": "input_json_delta", "partial_json": "{\"query\":\"latest quantum computing breakthroughs 2025\"}"}}

// Pause while search executes

// Search results streamed
event: content_block_start
data: {"type": "content_block_start", "index": 2, "content_block": {"type": "web_search_tool_result", "tool_use_id": "srvtoolu_xyz789", "content": [{"type": "web_search_result", "title": "Quantum Computing Breakthroughs in 2025", "url": "https://example.com"}]}}
```

用量會被計量並包含在 `message_delta` 訊息中，其中包含 `web_search` 項目的累計數量。例如：

```javascript
event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"end_turn","stop_sequence":null},"usage":{"input_tokens":10682,"cache_creation_input_tokens":0,"cache_read_input_tokens":0,"output_tokens":510,"server_tool_use":{"web_search_requests":1}}}
```

## 啟用網路搜尋之請求的資料治理

Claude 4.0 及更新版本模型的網路搜尋功能，是 Anthropic Claude 模型的一項選用功能。您可以在請求中提供[網路搜尋工具](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/web-search-tool#how-to-use-web-search)來啟用它。啟用這項功能時，即表示您指示 Gemini Enterprise Agent Platform 讓 Claude 模型將由您的請求衍生的搜尋查詢，傳送給 Anthropic 選定的第三方搜尋服務供應商。Google 不對這家第三方供應商的資料處理方式負責。搜尋查詢一經傳送，該資料的處理即受第三方自身的服務條款與隱私權政策規範，而非 Google 的規範。

啟用網路搜尋功能會直接影響您的資料治理與安全狀態。當資料由第三方搜尋供應商處理時，Gemini Enterprise Agent Platform 的額外承諾（例如 Customer-managed encryption keys (CMEK) 與 Data Residency）並不適用。如果您的取用專案位於 VPC-SC 邊界之內，VertexAI 會以下列錯誤訊息拒絕請求：

    {
      "error": {
        "code": 400,
        "message": "The requested model does not serve requests restricted by VPCSC",
        "status": "FAILED_PRECONDITION"
      }
    }

這項功能僅適用於 Claude 4.0 及後續模型；Gemini Enterprise Agent Platform 上的舊版 Claude 模型無法使用。使用網路搜尋功能時，Anthropic 網路搜尋功能可能呼叫的第三方搜尋服務清單如下：

- [Brave Search](https://search.brave.com/)

## 定價

網路搜尋的定價是標準 messages API 用量的附加項目，依網路請求量計費。由於會產生額外的取樣呼叫，使用者也會被收取額外輸入 token 的費用。

如需詳細資訊，請參閱
[定價](https://cloud.google.com/model-garden/partner-models/pricing#anthropics-claude-models)。
