---
title: "使用 Agent Retrieval MCP 伺服器"
original_title: "Use the Agent Retrieval MCP server"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/use-agent-retrieval-mcp"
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

<br />

本文件說明如何使用 Gemini Enterprise Agent Platform 遠端 Model Context Protocol (MCP) 伺服器，連接 Antigravity、ChatGPT、Claude 等 AI 應用程式，以及您自行開發的自訂應用程式。Agent Retrieval 遠端 MCP 伺服器可讓您存取並執行 Agent Retrieval 工具，從具備 AI 功能的開發環境與 AI 代理程式平台中，檢視集合與索引，並對您的資料執行向量、語意、混合與文字搜尋。只要啟用 Gemini Enterprise Agent Platform API，就會同時啟用 Gemini Enterprise Agent Platform 遠端 MCP 伺服器。

[Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)
(MCP) 標準化了大型語言模型 (LLM) 與 AI 應用程式或
代理程式連接外部資料來源的方式。MCP 伺服器可讓您使用其工具、
資源與提示詞採取行動，並從其後端
服務取得最新資料。

## 本機與遠端 MCP 伺服器有何差異？

本機 MCP 伺服器
:   通常在您的本機電腦上執行，並使用標準輸入
    與輸出串流 (stdio) 在同一部裝置上的服務之間
    通訊。

遠端 MCP 伺服器
:   在服務的基礎架構上執行，並提供 HTTP
    端點，讓 AI 應用程式在 AI MCP 用戶端與
    MCP 伺服器之間通訊。如要進一步瞭解 MCP 架構，請參閱
    [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)。

## 無狀態核心

隨著
[MCP 2026-07-28 版](https://modelcontextprotocol.io/specification/2026-07-28)，
MCP 從雙向、有狀態的通訊協定轉變為無狀態通訊協定。
每個 MCP 請求都是自我描述的，可以使用標頭進行路由。由於
每個請求都在 HTTP 標頭或 `_meta`
參數中包含所需的全部資訊，因此不再需要 `initialize`/`initialized` 交握或 `Mcp-Session-Id`。MCP 伺服器可以透過
[多輪往返請求 (MRTR)](https://modelcontextprotocol.io/specification/latest/basic/patterns/mrtr) 向工具請求所需的額外資訊。

為了在不剖析請求主體的情況下路由與處理請求，某些 MCP
標頭是必要的，包括下列項目：

- MCP 規格要求的標頭，例如[通訊協定版本標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#protocol-version-header)與[標準請求標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#standard-request-headers)。
- 由 MCP 伺服器定義的[自訂標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#custom-headers-from-tool-parameters)。這些標頭會使用 `x-mcp-header` 屬性，從工具的輸入結構定義鏡像至 HTTP 標頭。例如，MCP 伺服器可能會定義一個自訂標頭，用來指定 Google Cloud 區域或專案 ID。

如要進一步瞭解 MCP 架構，請參閱 MCP 2026-07-28 版
[規格](https://modelcontextprotocol.io/specification/2026-07-28)與
[主要變更](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

## Google 與 Google Cloud 遠端 MCP 伺服器

Google 與 Google Cloud 遠端 MCP 伺服器具備下列功能與優勢：

<br />

- 簡化且集中式的探索
- 受管理的全域或區域 HTTP 端點
- 細緻的授權控管
- 可選的 Model Armor 保護，提供提示詞與回應安全性
- 集中式稽核記錄

如要瞭解其他 MCP 伺服器，以及 Google Cloud MCP 伺服器可用的安全性
與治理控管，請參閱 [Google Cloud MCP servers overview](https://docs.cloud.google.com/mcp/overview.md.txt)。

## 事前準備

1.


   啟用 Agent Retrieval API（如果尚未啟用）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果
   專案是您建立的，您很可能已透過
   擁有者角色 (`roles/owner`) 擁有這項權限。否則，您可以透過
   Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [Enable the API](https://console.cloud.google.com/apis/enableflow?apiid=vectorsearch.googleapis.com)

### 必要角色


如要取得
使用 Agent Retrieval MCP 伺服器所需的權限，

請管理員在您要使用 Agent Retrieval MCP 伺服器的專案上，授予您
下列 IAM 角色：

- 進行 MCP 工具呼叫：[MCP Tool User](https://docs.cloud.google.com/iam/docs/roles-permissions/mcp.md.txt#mcp.toolUser) (`roles/mcp.toolUser`)
- 讀取 Agent Retrieval 資源：[Vector Search Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch.md.txt#vectorsearch.viewer) (`roles/vectorsearch.viewer`)


如要進一步瞭解如何授予角色，請參閱 [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這些預先定義的角色包含

使用 Agent Retrieval MCP 伺服器所需的權限。如要查看確切
所需的權限，請展開**必要權限**一節：


#### 必要權限

使用 Agent Retrieval MCP 伺服器需要下列權限：

- 進行 MCP 工具呼叫：`mcp.tools.call`
- 列出並檢視集合與索引：`vectorsearch.collections.list`、`vectorsearch.collections.get`、`vectorsearch.indexes.list`、`vectorsearch.indexes.get`
- 讀取並搜尋資料物件：`vectorsearch.dataObjects.get`、`vectorsearch.dataObjects.query`、`vectorsearch.dataObjects.search`


您也可能可以透過
[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他
[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
這些權限。

Agent Retrieval MCP 伺服器只公開唯讀工具，不需要
寫入權限。

## 驗證與授權

Agent Retrieval MCP 伺服器使用 [OAuth
2.0](https://developers.google.com/identity/protocols/oauth2) 通訊協定與
[IAM](https://docs.cloud.google.com/iam/docs/overview.md.txt) 進行驗證與授權。
所有 [Google Cloud 身分](https://docs.cloud.google.com/docs/authentication/identity-products.md.txt)都
支援向 MCP 伺服器進行驗證。

我們建議您為使用 MCP
工具的代理程式建立獨立的身分，以便控管與監控資源的存取。如要
進一步瞭解驗證，請參閱
[Authenticate to MCP servers](https://docs.cloud.google.com/mcp/authenticate-mcp.md.txt)。

## Agent Retrieval MCP OAuth 範圍

OAuth 2.0 使用範圍與憑證，判斷已驗證的
主體是否有權對資源採取特定動作。如要
進一步瞭解 Google 的 OAuth 2.0 範圍，請參閱
[Using OAuth 2.0 to access Google APIs](https://developers.google.com/identity/protocols/oauth2)。

Agent Retrieval MCP 伺服器接受下列 OAuth 範圍：

| Scope URI | Description |
|---|---|
| `https://www.googleapis.com/auth/cloud-platform` | 授予所有 Google Cloud 服務的廣泛存取權，包括所有 Agent Retrieval 功能。 |

## 設定 MCP 用戶端以使用 Agent Retrieval MCP 伺服器

Claude 或 Antigravity 等 AI 應用程式與代理程式，可以建立連接到單一 MCP 伺服器的 MCP 用戶端。一個 AI 應用程式可以有多個用戶端，分別連接到不同的 MCP 伺服器。如果您的應用程式未列於[用戶端專屬指南](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt#client-specific-guidance)中，您可以使用下列資訊從大多數應用程式連接。

在您的 AI 應用程式中，尋找新增或連接遠端 MCP
伺服器的方式。對於 Agent Retrieval MCP 伺服器，請依需求輸入
下列資訊：

- **伺服器名稱**：Agent Retrieval MCP server

- **伺服器 URL** 或**端點**：
  `https://vectorsearch.googleapis.com/mcp`

  這個單一端點公開全部九個 Agent Retrieval MCP 工具。
  工具呼叫會透過
  [以標頭為基礎的路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/use-agent-retrieval-mcp.md.txt#header-based-routing)分派至正確的後端。
- **傳輸方式**：[Streamable HTTP](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http)

- **驗證詳細資料**：您的 Google Cloud 憑證、您的
  OAuth 用戶端 ID 與密鑰，或代理程式身分與憑證。如要
  進一步瞭解驗證，請參閱
  [Authenticate to MCP servers](https://docs.cloud.google.com/mcp/authenticate-mcp.md.txt)。

### 以標頭為基礎的路由與用戶端通訊協定需求

Agent Retrieval MCP 伺服器會在
網路邊緣，根據兩個 HTTP 標頭分派每個 `tools/call`：

- `Mcp-Name` --- 必須與請求主體中的工具名稱 (`params.name`) 相同。
- `Mcp-Param-Region` --- 必須與請求主體中的 `location` 引數相同 (`params.arguments.location`，例如 `us-central1`)。

如果任一標頭缺失或與主體不符，請求
會遭到拒絕，並回傳 `HTTP 400 Bad Request`。

您的 MCP 用戶端必須針對每個 `tools/call` 動態發出這些標頭。
這項行為已在 MCP 通訊協定 `2026-07-28` 版
及後續版本中標準化；請確保您的 MCP 用戶端程式庫在 `initialize` 交握期間宣告至少這個
通訊協定版本。固定使用較早通訊協定版本的用戶端，或不支援
動態標頭發送的 SDK 版本，無法透過統一的 `/mcp` 端點使用 Agent Retrieval MCP
伺服器。

### 重新導向 URI

對於網頁型應用程式，以及某些桌面應用程式，您在建立用於驗證的用戶端 ID 與密鑰時，必須將
重新導向 URI 加入許可清單。
授權伺服器會使用重新導向 URI，將 token
傳送至您的應用程式。您的應用程式文件應指明您
必須使用的重新導向 URI。[自訂重新導向 URI](https://developers.google.com/identity/protocols/oauth2/native-app#redirect-uri_custom-scheme)
不受支援。
如需設定與連接 MCP 伺服器的應用程式專屬指南，請參閱 [Client-specific guidance](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt#client-specific-guidance)。

如需更通用的指南，請參閱下列資源：

- [Connect to remote MCP servers](https://modelcontextprotocol.io/docs/develop/connect-remote-servers)。
- [Configure MCP in an AI application](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt)。

## 可用工具

Agent Retrieval MCP 伺服器公開九個唯讀工具：

| Tool | Description |
|---|---|
| `list_collections` | 列出專案與位置中的 Agent Retrieval 集合。 |
| `get_collection` | 擷取特定集合的結構定義與中繼資料。 |
| `list_indexes` | 列出在集合上定義的索引。 |
| `get_index` | 擷取特定索引的設定。 |
| `get_data_object` | 依 ID 從集合中擷取資料物件。 |
| `search_data_objects` | 對集合執行向量、語意或文字搜尋。 |
| `query_data_objects` | 列出符合篩選運算式的資料物件。 |
| `batch_search_data_objects` | 平行執行多個搜尋，並使用 Reciprocal Rank Fusion (RRF) 或 Vertex Ranking API 融合結果。 |
| `aggregate_data_objects` | 匯總符合篩選運算式的資料物件（例如計數）。 |

所有工具都是唯讀的；MCP 伺服器不會對 Agent Retrieval 資源公開任何寫入、更新或
刪除作業。

### 列出工具

使用 [MCP inspector](https://modelcontextprotocol.io/docs/tools/inspector) 列出工具，或直接向 Agent Retrieval MCP 伺服器傳送
`tools/list` HTTP 請求。
`tools/list` 方法不需要驗證。

Agent Retrieval MCP 伺服器支援
[MCP 2026-07-28 無狀態通訊協定](https://modelcontextprotocol.io/specification/2026-07-28)，
因此每個無狀態請求都是自我描述的，必須在 `MCP-Protocol-Version` HTTP 標頭與
`_meta.io.modelcontextprotocol/protocolVersion` 主體欄位中宣告通訊協定
版本，並附上
`_meta.io.modelcontextprotocol/clientCapabilities` 物件（可接受空物件）。`Mcp-Method` HTTP 標頭也必須與主體中的 `method`
相符。

    curl -X POST 'https://vectorsearch.googleapis.com/mcp' \
      -H 'Content-Type: application/json' \
      -H 'Accept: application/json' \
      -H 'MCP-Protocol-Version: 2026-07-28' \
      -H 'Mcp-Method: tools/list' \
      -d '{
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {
          "_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {}
          }
        }
      }'

## 範例用途

以下是 Agent Retrieval MCP 伺服器的範例用途：

- **資源檢視**：列出專案中的集合與索引，並檢視其結構定義與中繼資料。
- **向量與語意搜尋**：對集合執行向量或語意搜尋，找出與查詢最相關的資料物件。
- **混合檢索**：在單一批次呼叫中結合語意、文字與向量搜尋，並使用 Reciprocal Rank Fusion (RRF) 或 Vertex Ranking API 融合結果。
- **資料物件擷取**：依 ID 擷取個別資料物件，或依篩選條件查詢集合，以檢視已擷取的記錄。

### 範例提示詞

- 「列出專案 <var translate="no">`PROJECT_ID`</var> 中位於 <var translate="no">`REGION`</var> 的 Agent Retrieval 集合。」
- 「顯示集合 <var translate="no">`COLLECTION_ID`</var> 在區域 <var translate="no">`REGION`</var> 中的結構定義。」
- 「對集合 <var translate="no">`COLLECTION_ID`</var> 執行語意搜尋，查詢 <var translate="no">`QUERY_TEXT`</var>，並回傳前 5 個最近鄰。」
- 「對集合 <var translate="no">`COLLECTION_ID`</var> 執行混合搜尋，查詢 <var translate="no">`QUERY_TEXT`</var>，結合語意與文字搜尋，然後用 `semantic-ranker-fast@latest` 重新排名前 50 個結果。」
- 「從集合 <var translate="no">`COLLECTION_ID`</var> 取得 ID 為 <var translate="no">`DATA_OBJECT_ID`</var> 的資料物件。」

在提示詞中，請將下列項目替換：

- <var translate="no">`PROJECT_ID`</var>：Google Cloud 專案 ID
- <var translate="no">`REGION`</var>：您的集合所在區域（例如 `us-central1`）
- <var translate="no">`COLLECTION_ID`</var>：Agent Retrieval 集合的 ID
- <var translate="no">`DATA_OBJECT_ID`</var>：集合中資料物件的 ID
- <var translate="no">`QUERY_TEXT`</var>：查詢的自然語言文字

## 配額與限制

Agent Retrieval MCP 伺服器本身沒有配額。對 MCP 伺服器的呼叫次數
沒有限制。您
仍受 Agent Retrieval API 強制執行的配額約束，該 API
由 MCP 伺服器工具代為呼叫。如要進一步瞭解，請參閱
[Agent Retrieval quotas](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/quotas.md.txt)。

## 後續步驟

- 請參閱 [Agent Retrieval MCP reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp.md.txt)。
- 瞭解如何[建立 Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt#creating_a_collection)。
- 瞭解如何[搜尋資料物件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt)。
- 瞭解如何[重新排名搜尋結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking.md.txt)。
- 進一步瞭解 [Google Cloud MCP servers](https://docs.cloud.google.com/mcp/overview.md.txt)。
