---
title: "MCP"
original_title: "MCP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp"
lastmod: "2026-10-16T18:17:13+00:00"
---

Agent Retrieval（前身為 Vector Search 2.0）的 MCP 伺服器，提供用來查看與查詢 Collections、索引及執行搜尋的工具。

[Model Context Protocol (MCP) 伺服器](https://modelcontextprotocol.io/docs/learn/server-concepts)扮演代理角色，介於外部服務與大型語言模型（LLM）或 AI 應用程式之間，為後者提供脈絡、資料或功能。MCP 伺服器將 AI 應用程式連接到資料庫與 Web 服務等外部系統，並將其回應轉換為 AI 應用程式能理解的格式。

### 伺服器設定


使用前，您必須先[啟用 MCP 伺服器](https://docs.cloud.google.com/mcp/enable-disable-mcp-servers)並[設定驗證](https://docs.cloud.google.com/mcp/authenticate-mcp)。如需產品專屬的設定說明，請參閱[使用 Agent Retrieval 遠端 MCP 伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/use-agent-retrieval-mcp)。如需使用 Google 與 Google Cloud 遠端 MCP 伺服器的一般資訊，請參閱 [Google Cloud MCP 伺服器總覽](https://docs.cloud.google.com/mcp/overview)。

### 伺服器端點

MCP 服務端點是 MCP 伺服器的網路位址與通訊介面（通常是 URL），AI 應用程式（MCP 用戶端的主機）用它來建立安全、標準化的連線。它是 LLM 請求脈絡、呼叫工具或存取資源的接觸點。Google MCP 端點可以是全球或區域端點。

Agent Retrieval（Vector Search API）MCP 伺服器公開單一 MCP 端點：

- `https://vectorsearch.googleapis.com/mcp`

## MCP 工具

[MCP 工具](https://modelcontextprotocol.io/docs/concepts/tools)是 MCP 伺服器向 LLM 或 AI 應用程式公開的函式或可執行功能，用來在真實世界中執行動作。

Agent Retrieval MCP 伺服器目前在單一 `/mcp` 端點上公開下列工具。如果您使用 MCP 2026-07-28 無狀態通訊協定，每個 `tools/call` 請求還必須包含 `Mcp-Name` HTTP 標頭，其值等於 `params.name`（直接區域路由還需 `Mcp-Param-Region`；請參閱[以標頭為基礎的路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/use-agent-retrieval-mcp#header-based-routing)）；傳送 `tools/list` 時不要傳送 `Mcp-Name`。使用較早 MCP 通訊協定版本的請求，例如工具頁面上的 `curl` 範例（帶有 `Authorization: Bearer` 標頭），也會被接受。

- [`list_collections`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections) -- 列出專案與位置中的 Vector Search Collections。
- [`get_collection`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_collection) -- 擷取特定 Collection 的結構定義與中繼資料。
- [`list_indexes`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes) -- 列出在 Collection 上定義的索引。
- [`get_index`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_index) -- 擷取特定索引的設定。
- [`get_data_object`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object) -- 依 ID 從 Collection 擷取資料物件。
- [`search_data_objects`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects) -- 對 Collection 執行向量、語意或文字搜尋。
- [`query_data_objects`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/query_data_objects) -- 列出符合篩選運算式的資料物件。
- [`batch_search_data_objects`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects) -- 平行執行多個搜尋，並以 Reciprocal Rank Fusion (RRF) 或 Vertex Ranking API 融合結果。
- [`aggregate_data_objects`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/aggregate_data_objects) -- 彙總符合篩選運算式的資料物件（例如計數）。

### 取得 MCP 工具規格


如要取得 MCP 伺服器中所有工具的 MCP 工具規格，請使用 `tools/list` 方法。Vector Search API MCP 伺服器支援 [MCP 2026-07-28 無狀態通訊協定](https://modelcontextprotocol.io/specification/2026-07-28)：每個請求都是自我描述的，並在 `MCP-Protocol-Version` HTTP 標頭與 `params._meta.io.modelcontextprotocol/protocolVersion` 主體欄位中都包含通訊協定版本、在 `Mcp-Method` 標頭中包含與 JSON-RPC `method` 相符的值，以及 `params._meta.io.modelcontextprotocol/clientCapabilities` 物件（接受空物件）。下列 `curl` 範例列出所有工具及其規格。

| Curl Request |
|---|
| ```bash curl -X POST 'https://vectorsearch.googleapis.com/mcp' \ -H 'Content-Type: application/json' \ -H 'Accept: application/json' \ -H 'MCP-Protocol-Version: 2026-07-28' \ -H 'Mcp-Method: tools/list' \ -d '{ "jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": { "_meta": { "io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {} } } }' ``` |
