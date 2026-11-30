---
title: "使用 Agent Platform MCP"
original_title: "Use Agent Platform MCP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/use-agent-platform-mcp"
lastmod: "2026-11-20T00:24:58+00:00"
---

<br />

本文件說明如何使用 Gemini Enterprise Agent Platform 遠端模型情境協定 (MCP) 伺服器，連線至 Antigravity、ChatGPT、Claude 等 AI 應用程式，以及您正在開發的自訂應用程式。Agent Platform 遠端 MCP 伺服器可讓您透過 AI 應用程式管理 Agent Platform 資源。啟用 Gemini Enterprise Agent Platform API 後，即會啟用 Gemini Enterprise Agent Platform 遠端 MCP 伺服器。

[模型情境協定](https://modelcontextprotocol.io/docs/getting-started/intro) (MCP) 可讓大型語言模型 (LLM) 與 AI 應用程式或代理連線至外部資料來源的方式標準化。MCP 伺服器可讓您使用其工具、資源與提示詞，採取動作並從其後端服務取得最新資料。

## 本機與遠端 MCP 伺服器有何不同？

本機 MCP 伺服器
:   通常會在本機上執行，並使用標準輸入與輸出串流 (stdio)，讓同一裝置上的服務彼此通訊。

遠端 MCP 伺服器
:   會在服務的基礎架構上執行，並提供 HTTP 端點給 AI 應用程式，讓 AI MCP 用戶端與 MCP 伺服器彼此通訊。如需進一步瞭解 MCP 架構，請參閱 [MCP 架構](https://modelcontextprotocol.io/docs/learn/architecture)。

## 無狀態核心

在 [MCP 2026-07-28 版](https://modelcontextprotocol.io/specification/2026-07-28)中，MCP 從雙向、有狀態的通訊協定改為無狀態通訊協定。每個 MCP 請求都是自我描述的，可以透過標頭進行轉送。由於每個請求會在 HTTP 標頭或 `_meta` 參數中包含所有必要的資訊，因此不需要 `initialize`/`initialized` 交握或 `Mcp-Session-Id`。MCP 伺服器可以透過 [多輪往返請求 (MRTR)](https://modelcontextprotocol.io/specification/latest/basic/patterns/mrtr)，要求工具所需的額外資訊。

為協助在不剖析請求主體的情況下轉送及處理請求，必須提供部分 MCP 標頭，包括下列項目：

- MCP 規格規定的標頭，例如 [通訊協定版本標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#protocol-version-header)與 [標準請求標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#standard-request-headers)。
- 由 MCP 伺服器定義的 [自訂標頭](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#custom-headers-from-tool-parameters)。這些標頭會使用 `x-mcp-header` 屬性，從工具的輸入結構描述對應至 HTTP 標頭。例如，MCP 伺服器可能會定義自訂標頭來指定 Google Cloud 區域或專案 ID。

如需進一步瞭解 MCP 架構，請參閱 MCP 2026-07-28 版 [規格](https://modelcontextprotocol.io/specification/2026-07-28)與 [主要變更](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

## Google 與 Google Cloud 遠端 MCP 伺服器

Google 與 Google Cloud 遠端 MCP 伺服器具有下列功能與優點：

<br />

- 簡化、集中化的探索功能
- 受管理的全球或區域 HTTP 端點
- 精細授權
- 選用的提示詞與回應安全性，具備 Model Armor 保護
- 集中式稽核記錄

如需瞭解其他 MCP 伺服器，以及適用於 Google Cloud MCP 伺服器的安全性與治理控制措施，請參閱 [Google Cloud MCP 伺服器總覽](https://docs.cloud.google.com/mcp/overview.md.txt)。

## 開始之前

<br />

### 必要的角色


如要取得使用 Gemini Enterprise Agent Platform MCP 伺服器所需的權限，請要求管理員在您要使用 Gemini Enterprise Agent Platform MCP 伺服器的專案上，授予您下列 IAM 角色：

- 進行 MCP 工具呼叫：[MCP 工具使用者](https://docs.cloud.google.com/iam/docs/roles-permissions/mcp.md.txt#mcp.toolUser) (`roles/mcp.toolUser`)
- 管理 Agent Platform 資源：[Agent Platform 使用者](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)


如需進一步瞭解如何授予角色，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他 [預定義角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需的權限。

> [!NOTE]
> **注意：** Agent Platform 中的特定工作除了需要使用 Agent Platform，還需要使用其他 Google Cloud 產品。例如，建立自訂訓練管線時，通常必須使用 Cloud Storage 與 Artifact Registry。您可能需要執行額外的設定工作，才能使用其他 Google Cloud 產品。

## 驗證與授權

Gemini Enterprise Agent Platform 遠端 MCP 伺服器會使用 [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2) 通訊協定搭配 [Identity and Access Management (IAM)](https://docs.cloud.google.com/iam/docs/overview.md.txt) 進行驗證與授權。向 MCP 伺服器進行驗證時，支援所有 [Google Cloud 身分](https://docs.cloud.google.com/docs/authentication/identity-products.md.txt)。

Agent Platform 接受 API 金鑰進行驗證。您可以搭配 [快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt)使用 API 金鑰搭配 Agent Platform 進行快速原型設計，或在標準專案中使用 [繫結至服務帳戶的 API 金鑰](https://docs.cloud.google.com/docs/authentication/api-keys.md.txt#bound-keys)。未繫結至服務帳戶的標準 API 金鑰不受支援，因為這類金鑰無法為 Identity and Access Management (IAM) 控制提供主體。

建議您為使用 MCP 工具的代理建立獨立的身分，以便控制及監控資源存取權。如需進一步瞭解驗證，請參閱 [向 MCP 伺服器進行驗證](https://docs.cloud.google.com/mcp/authenticate-mcp.md.txt)。

## Agent Platform MCP OAuth 範圍

OAuth 2.0 會使用範圍與憑證，判斷通過驗證的主體是否有權對資源採取特定動作。如需進一步瞭解 Google 的 OAuth 2.0 範圍，請參閱 [使用 OAuth 2.0 存取 Google API](https://developers.google.com/identity/protocols/oauth2)。

Agent Platform 需要 OAuth 範圍，才能授權存取其資源。請根據所需的存取層級使用下列範圍：

| 範圍 URI | 說明 |
|---|---|
| `https://www.googleapis.com/auth/aiplatform` | 授予完整的控制層存取權，可查看、編輯、設定及刪除 Agent Platform 資源與資料。 |
| `https://www.googleapis.com/auth/cloud-platform` | 授予對所有 Google Cloud 服務的廣泛存取權，包括所有 Agent Platform 功能。 |

在工具呼叫期間存取的資源上，可能還需要其他範圍。如要查看 Agent Platform 所需的範圍清單，請參閱 [Gemini Enterprise Agent Platform API，v1](https://developers.google.com/identity/protocols/oauth2/scopes#aiplatform)。

## 設定 MCP 用戶端以使用 Gemini Enterprise Agent Platform MCP 伺服器

Claude 或 Antigravity 等 AI 應用程式與代理可以建立 MCP 用戶端，連線至單一 MCP 伺服器。一個 AI 應用程式可以有多個用戶端，分別連線至不同的 MCP 伺服器。如果您的應用程式未列於 [用戶端專屬指引](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt#client-specific-guidance)中，您可以使用下列資訊，從大多數應用程式進行連線。

在您的 AI 應用程式中，找出新增或連線至遠端 MCP 伺服器的方法。對於 Gemini Enterprise Agent Platform MCP 伺服器，請視需要輸入下列資訊：

- **伺服器名稱**：Gemini Enterprise Agent Platform MCP server

- **伺服器網址**或**端點**：
  `https://aiplatform.googleapis.com/TOOLSET_ENDPOINT`

  請將 <var translate="no">TOOLSET_ENDPOINT</var> 替換為工具集端點，例如：
  `/mcp/generate`。請參閱 [工具集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp.md.txt#toolsetsSection)。
- **傳輸方式**：[Streamable HTTP](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http)

- **驗證詳細資料**：您可以根據要採用的驗證方式，輸入 Google Cloud 憑證、OAuth 用戶端 ID 與密鑰，或代理身分與憑證。如需進一步瞭解驗證，請參閱 [向 MCP 伺服器進行驗證](https://docs.cloud.google.com/mcp/authenticate-mcp.md.txt)。

- **OAuth 範圍**：連線至 Gemini Enterprise Agent Platform MCP 伺服器時，要使用的 [OAuth 2.0 範圍](https://developers.google.com/identity/protocols/oauth2/scopes)。

如需瞭解特定應用程式的 MCP 伺服器設定與連線指引，請參閱 [用戶端專屬指引](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt#client-specific-guidance)。

如需更一般的指引，請參閱下列資源：

- [連線至遠端 MCP 伺服器](https://modelcontextprotocol.io/docs/develop/connect-remote-servers)。
- [在 AI 應用程式中設定 MCP](https://docs.cloud.google.com/mcp/configure-mcp-ai-application.md.txt)。

## 可用的工具

如要查看 Gemini Enterprise Agent Platform MCP 伺服器可用的 MCP 工具及其說明，請參閱 [Gemini Enterprise Agent Platform MCP 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp.md.txt)。

### 列出工具

請使用 [MCP 檢查器](https://modelcontextprotocol.io/docs/tools/inspector)列出工具，或直接向 Gemini Enterprise Agent Platform 遠端 MCP 伺服器傳送 `tools/list` HTTP 請求。`tools/list` 方法不需要驗證。

    curl -X POST https://aiplatform.googleapis.com/TOOLSET_ENDPOINT \
        -H 'Content-Type: application/json' \
        -H 'Accept: application/json' \
        -H 'MCP-Protocol-Version: MCP_PROTOCOL_VERSION' \
        -H 'Mcp-Method: tools/list' \
        -d '{
          "jsonrpc": "2.0",
          "id": 1,
          "method": "tools/list",
          "params": {
            "_meta": {
              "io.modelcontextprotocol/protocolVersion": "MCP_PROTOCOL_VERSION",
              "io.modelcontextprotocol/clientCapabilities": {
                "extensions": {
                  "io.modelcontextprotocol/ui": {
                    "mimeTypes": ["text/html;profile=mcp-app"]
                  }
                }
              }
            }
          }
        }'

請替換下列內容：

- <var translate="no">`TOOLSET_ENDPOINT`</var>：服務名稱之後的 MCP 端點其餘部分。例如，對於 Gemini Enterprise Agent Platform，這可能是 `mcp/toolset-name`。
- <var translate="no">`MCP_PROTOCOL_VERSION`</var>：MCP 通訊協定版本。例如 `2026-07-28`。

## 選用的安全性與安全防護設定

由於 MCP 工具可執行的動作種類繁多，MCP 帶來了新的安全性風險與考量。為盡可能降低並管理這些風險，Google Cloud 提供預設設定與可自訂的政策，用於控制 Google Cloud 機構或專案中 MCP 工具的使用方式。

如需進一步瞭解 MCP 安全性與治理，請參閱 [AI 安全性與安全防護](https://docs.cloud.google.com/mcp/ai-security-safety.md.txt)。

### 使用 Model Armor

<br />

<br />

<br />

<br />

[Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt) 是一項 Google Cloud 服務，旨在提升 AI 應用程式的安全性與安全防護。其運作方式是主動篩查 LLM 提示詞與回應，以防範各種風險並支援負責任的 AI 做法。無論您是在雲端環境中部署 AI，還是在外部雲端供應商上部署，Model Armor 都能協助您防範惡意輸入、驗證內容安全性、保護敏感資料、維持法規遵循，並在多元的 AI 環境中一致地執行 AI 安全性與安全防護政策。

啟用 Model Armor 並 [啟用記錄功能](https://docs.cloud.google.com/model-armor/configure-logging.md.txt)後，Model Armor 會記錄整個酬載。這可能會使記錄中暴露敏感資訊。

#### 將 MCP 請求轉送至 Model Armor

Gemini Enterprise Agent Platform MCP 伺服器會根據您使用的端點類型，採取不同的轉送行為。轉送至 Model Armor 的行為如下：

<br />

<br />

- **全球端點**：Gemini Enterprise Agent Platform MCP 伺服器會使用 [管轄區路由](https://docs.cloud.google.com/mcp/model-armor-supported-products.md.txt#jurisdictional-routing)。啟用 Model Armor 後，如果 MCP 伺服器在 Model Armor 可用的管轄區中傳送請求，MCP 伺服器會將請求傳送至 Model Armor 進行篩查。如果 MCP 伺服器在 Model Armor 無法使用的管轄區中傳送請求，MCP 伺服器不會將請求傳送至 Model Armor 進行篩查。略過 Model Armor 篩查時，MCP 伺服器不會寫入任何記錄或錯誤。
- **多區域端點**：Gemini Enterprise Agent Platform MCP 伺服器會使用具備 [符合資料落地規範的路由](https://docs.cloud.google.com/mcp/model-armor-supported-products.md.txt#drz-compliant) 的多區域端點。啟用 Model Armor 後，MCP 伺服器會將所有請求傳送至 Model Armor，因為 Gemini Enterprise Agent Platform MCP 伺服器僅在 Model Armor 可用的管轄區中提供服務。
- **區域端點**：Gemini Enterprise Agent Platform MCP 伺服器會使用具備 [符合資料落地規範的路由](https://docs.cloud.google.com/mcp/model-armor-supported-products.md.txt#drz-compliant) 的區域端點。在 Model Armor 可用的管轄區中為 MCP 伺服器啟用 Model Armor 後，MCP 伺服器會將所有請求傳送至 Model Armor 進行篩查。

  <br />

  在 Model Armor 無法使用的管轄區中啟用 Model Armor 後，MCP 伺服器不會將請求傳送至 Model Armor 進行篩查。略過 Model Armor 篩查時，MCP 伺服器不會寫入任何記錄或錯誤。
- **位置端點**：Gemini Enterprise Agent Platform MCP 伺服器會使用 [管轄區路由](https://docs.cloud.google.com/mcp/model-armor-supported-products.md.txt#jurisdictional-routing)。啟用 Model Armor 後，如果 MCP 伺服器在 Model Armor 可用的管轄區中傳送請求，MCP 伺服器會將請求傳送至 Model Armor 進行篩查。如果 MCP 伺服器在 Model Armor 無法使用的管轄區中傳送請求，MCP 伺服器不會將請求傳送至 Model Armor 進行篩查。略過 Model Armor 篩查時，MCP 伺服器不會寫入任何記錄或錯誤。

如需進一步瞭解其他 MCP 伺服器的行為，請參閱 [Model Armor 支援的產品](https://docs.cloud.google.com/mcp/model-armor-supported-products.md.txt)。

<br />

#### 啟用 Model Armor

您必須先啟用 Model Armor API，才能使用 Model Armor。

### 控制台

1.


   啟用 Model Armor API（如果尚未啟用）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您建立了該專案，可能是透過 Owner 角色 (`roles/owner`) 已取得這項權限。否則，您可以透過 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=modelarmor.googleapis.com)

   <br />

2. 選取您要啟用 Model Armor 的專案。

### gcloud

開始之前，請使用 Google Cloud CLI 搭配 Model Armor API 執行下列步驟：

1.


   在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是殼層環境，已預先安裝 Google Cloud CLI，並已為您目前的專案設定好相關值。工作階段可能需要幾秒鐘才能完成初始化。

   <br />

2.

   執行下列指令，為 Model Armor 服務設定 API 端點。

   ```bash
   gcloud config set api_endpoint_overrides/modelarmor "https://modelarmor.LOCATION.rep.googleapis.com/"
   ```

   請將 `LOCATION` 替換為您要使用 Model Armor 的區域。

   <br />

#### 為 Google 與 Google Cloud 遠端 MCP 伺服器設定保護措施

為協助保護 MCP 工具呼叫與回應，您可以使用 Model Armor 基準設定。基準設定會定義適用於整個專案的最低安全性篩選器。此設定會針對專案內的所有 MCP 工具呼叫與回應，套用一組一致的篩選器。

> [!TIP]
> **提示：** 除非 MCP 流量包含自然語言資料，否則請勿啟用提示詞注入與越獄篩選器。

請設定已啟用 MCP 清理功能的 Model Armor 基準設定。如需更多資訊，請參閱 [設定 Model Armor 基準設定](https://docs.cloud.google.com/model-armor/configure-floor-settings)。

> [!NOTE]
> **注意：** 如果代理與 MCP 伺服器位於不同的專案，您可以在兩個專案（用戶端專案與資源專案）中建立基準設定。在這種情況下，Model Armor 會呼叫兩次，每個專案各一次。

請參閱下列範例指令：

```bash
gcloud model-armor floorsettings update \
--full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
--enable-floor-setting-enforcement=TRUE \
--add-integrated-services=GOOGLE_MCP_SERVER \
--google-mcp-server-enforcement-type=INSPECT_AND_BLOCK \
--enable-google-mcp-server-cloud-logging \
--malicious-uri-filter-settings-enforcement=ENABLED \
--add-rai-settings-filters='[{"confidenceLevel": "MEDIUM_AND_ABOVE", "filterType": "DANGEROUS"}]'
```

請將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。

請注意下列設定：

- <var translate="no">`INSPECT_AND_BLOCK`</var>：針對 Google MCP 伺服器檢查內容，並封鎖符合篩選器的提示詞與回應的強制執行類型。
- <var translate="no">`ENABLED`</var>：啟用篩選器或強制執行的設定。
- <var translate="no">`MEDIUM_AND_ABOVE`</var>：Responsible AI - Dangerous 篩選器設定的信心水準。您可以修改此設定，但較低的值可能會導致更多誤判。如需更多資訊，請參閱 [Model Armor 信心水準](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-confidence-levels)。

#### 停用 Model Armor 掃描 MCP 流量

如要停止 Model Armor 根據專案的基準設定，自動掃描往返 Google MCP 伺服器的流量，請執行下列指令：

```bash
gcloud model-armor floorsettings update \
  --full-uri='projects/PROJECT_ID/locations/global/floorSetting' \
  --remove-integrated-services=GOOGLE_MCP_SERVER
```

請將 `PROJECT_ID` 替換為 Google Cloud 專案 ID。Model Armor 不會自動將此專案基準設定中定義的規則套用至任何 Google MCP 伺服器流量。

Model Armor 基準設定與一般設定造成的影響不只限於 MCP。由於 Model Armor 會與 Vertex AI 等服務整合，您對基準設定所做的任何變更，都可能影響所有整合服務的流量掃描與安全行為，而不只是 MCP。

### 使用 IAM 政策控制 MCP 的使用方式

Identity and Access Management (IAM) [拒絕政策](https://docs.cloud.google.com/iam/docs/deny-overview.md.txt)與 [允許政策](https://docs.cloud.google.com/iam/docs/allow-policies.md.txt)可協助您保護 Google Cloud 與 Google MCP 伺服器。

您可以結合多項條件，根據下列項目允許或拒絕存取權，藉此建立自訂的安全性與治理政策：

- 主體。
- 工具屬性，例如唯讀屬性。
- 服務名稱或工具名稱。
- 應用程式的 OAuth 用戶端 ID。

如需更多資訊，請參閱 [使用 Identity and Access Management 控制 MCP 的使用方式](https://docs.cloud.google.com/mcp/control-mcp-use-iam.md.txt)。

## 後續步驟

- 閱讀 [Gemini Enterprise Agent Platform MCP 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp.md.txt)。
- 進一步瞭解 [Google Cloud MCP 伺服器](https://docs.cloud.google.com/mcp/overview.md.txt)。