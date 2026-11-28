---
title: "啟用稽核記錄"
original_title: "Enable Audit Logs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/enable-audit-logs"
lastmod: "2026-11-20T00:25:16+00:00"
---

若要取得生成式模型與模型端點使用情形的稽核記錄，請為 Gemini Enterprise Agent Platform 啟用 [Data Access 稽核記錄](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)。Data Access 稽核記錄包含讀取中繼資料或設定資訊的 `ADMIN_READ` 作業，以及讀取或寫入使用者提供資料的 `DATA_READ` 與 `DATA_WRITE` 作業。

為 Agent Platform 啟用 Data Access 稽核記錄後，請授予 Private Logs Viewer 角色（`roles/logging.privateLogViewer`），以便在 Google Cloud 控制台的 Cloud Logging 中查看 `data_access` 記錄串流（`projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access`）。

如需啟用與查看 Data Access 稽核記錄的操作說明，請參閱 [Agent Platform 稽核記錄資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt)。

## 受稽核的生成式模型作業

當您為 `aiplatform.googleapis.com` 啟用 `DATA_READ` 稽核記錄時，Agent Platform 會針對發佈者模型（`publishers.models.*`）與已部署端點（`endpoints.*`）上的下列生成式模型與預測作業，記錄 Data Access 稽核記錄項目：

- **內容與聊天生成**：`generateContent`、`streamGenerateContent` 與 `chatCompletions`

- **嵌入**：`embedContent` 與 `batchEmbedContents`

- **token 計數**：`countTokens` 與 `computeTokens`

- **線上預測與解釋**：`predict`、`rawPredict`、`streamRawPredict`、`directPredict`、`directRawPredict`、`streamDirectPredict`、`streamDirectRawPredict`、`serverStreamingPredict`、`predictLongRunning`、`fetchPredictOperation` 與 `explain`

如需所有類別受稽核方法的完整清單，請參閱 [Agent Platform 稽核記錄資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt#audited_operations)。

## 驗證與呼叫者歸屬

應用程式採用的驗證方法，決定了 `DATA_READ` 稽核記錄如何記錄呼叫者的身分（`protoPayload.authenticationInfo.principalEmail`）與 IP 位址（`protoPayload.requestMetadata.callerIp`）：

- **[應用程式預設憑證（ADC）與 Identity and Access Management（IAM）主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)**：以 ADC、使用者憑證或特定工作負載的服務帳戶驗證的請求，會在 `DATA_READ` 稽核記錄中同時記錄呼叫者的 IP 位址（`callerIp`）與個別呼叫者經驗證的主體（`principalEmail`）。在正式環境中需要依使用者或工作負載進行稽核歸屬時，請使用 ADC。

- **[標準 Google Cloud API 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt?usertype=standard)**：標準 Google Cloud API 金鑰透過單一綁定的服務帳戶驗證 API 呼叫。`DATA_READ` 稽核記錄會記錄呼叫者的 IP 位址（`callerIp`），但會將 `principalEmail` 歸屬給該單一綁定的服務帳戶，而非個別使用者或工作負載；凡是使用該 API 金鑰發出的每個請求皆然。

- **[快速模式 API 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt?usertype=expressmode)**：以[快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt)傳送的請求，目標為無專案端點，不會在 Logging 中產生客戶可存取的 `DATA_READ` 稽核記錄。

## 比較稽核記錄與推論記錄

Agent Platform 為模型推論提供多種記錄機制。下表比較 Data Access（`DATA_READ`）稽核記錄與其他推論記錄選項：

| 記錄功能 | 目的地 | 記錄的欄位 | 提示詞與回應酬載 | 呼叫者 IP 與 IAM 主體 |
|---|---|---|---|---|
| **Data Access（`DATA_READ`）稽核記錄** | Logging（`cloudaudit.googleapis.com%2Fdata_access`） | API 方法名稱、目標模型或端點資源，以及請求中繼資料 | 不記錄 | 記錄 `callerIp` 與 `principalEmail`（標準 API 金鑰則為綁定的服務帳戶） |
| **[推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)** | Logging（`aiplatform.googleapis.com%2Finference_request`） | token 計數（`usageMetadata`）、請求延遲（`requestDuration`）、用量選項（`trafficType`）與自訂標頭（`httpHeaders`） | 不記錄 | 記錄服務帳戶（`principal`，如有提供）；不記錄 `callerIp` |
| **[請求-回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt)** | BigQuery 資料表 | 抽樣的推論請求、回應、token 計數與延遲中繼資料 | 記錄 `full_request` 與 `full_response` 酬載 | 不記錄 `callerIp` 或 `principalEmail` |
| **[線上推論存取與容器記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt)** | Logging（`prediction_access` 與 `prediction_container`） | 自訂訓練與 AutoML 模型的端點存取狀態、延遲，以及容器 `stdout` 與 `stderr` 串流 | 僅容器輸出 | 不記錄 `callerIp` |

## 後續步驟

總覽

### [微調簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt)


瞭解如何透過提供包含一組特定下游工作範例的訓練資料集來微調模型。

總覽

### [負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)


瞭解生成式 AI 的部分限制，以及使用生成式 AI 的建議做法。
