---
title: "Codex"
original_title: "Codex"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
>
> **Private Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1), and the
> [Additional Terms for Generative AI
> Preview Products](https://cloud.google.com/trustedtester/aitos).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

您可以設定 OpenAI Codex CLI 與 Codex Desktop App，讓模型請求透過您在 Agent Platform 上的 Google Cloud 專案傳送。

Codex 在您的開發工作站本機執行，同時透過 Google Cloud Identity and Access Management (IAM) 進行驗證，並使用您已核准的 Marketplace 配額。

## 事前準備

如要在 Gemini Enterprise Agent Platform 中使用 OpenAI Codex，您必須完成下列步驟。您的 Google Cloud 專案必須已啟用 Gemini Enterprise Agent Platform API（`aiplatform.googleapis.com`）。

1. 完成 [OpenAI GPT Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#preview-access) 中的導入步驟，包括透過 Google Cloud Marketplace 購買產品，並在 Model Garden 中啟用模型。

2. 如果貴機構的政策限制模型存取，請[在該政策中允許該模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)。

3. 安裝 Google Cloud CLI 並設定 Application Default Credentials (ADC)：

   ```bash
   gcloud auth application-default login
   ```
4. 在您的工作站上安裝 OpenAI Codex CLI 或 Codex Desktop App。

### 所需角色


如要取得將 Codex 連線至 OpenAI 合作夥伴模型所需的權限，

請管理員在專案上授予您
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您可能也可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 互動式設定

您可以使用內建的登入流程，以互動方式設定 Codex。

### Codex CLI

1. 在終端機中啟動 `codex`：

   ```bash
   codex
   ```
2. 選取 **Sign in another way**，然後選擇 **Use Google Cloud**（在 CLI 中顯示為 **Use Google Cloud Vertex AI**）。

3. 輸入您的 Google Cloud 專案 ID。

4. 輸入位置，或按 Enter 接受 `global`。

5. 按 Enter 使用您電腦上的 Application Default Credentials，或輸入服務帳戶憑證 JSON 檔案的絕對路徑。

### Codex Desktop App

1. 開啟 Codex Desktop App。
2. 選取 **Sign in another way**，然後選擇 **Use Google Cloud**。
3. 輸入您的 Google Cloud 專案 ID。
4. 輸入位置，或留空以接受 `global`。
5. 將憑證路徑留空以使用 Application Default Credentials，或選取服務帳戶金鑰 JSON 檔案。
6. 選取 **Continue**，然後驗證連線。

## 手動設定 Codex

如要在不使用互動提示的情況下設定 Codex，請將供應商設定加入 `~/.codex/config.toml`。請將頂層的 `model_provider` 設定放在任何表格標頭之前：

```toml
model_provider = "gcp"

[model_providers.gcp]
project_id = "PROJECT_ID"
location = "global"
```

請替換下列值：

- `<var>PROJECT_ID</var>`：您的 Google Cloud 專案 ID（例如 `my-project-123`）。

如果您使用服務帳戶金鑰檔案而非 Application Default Credentials，請指定 `credential_file`：

```toml
credential_file = "CREDENTIAL_FILE_PATH"
```

請替換下列值：

- `<var>CREDENTIAL_FILE_PATH</var>`：您下載的服務帳戶金鑰 JSON 檔案的絕對路徑（例如 `/Users/myuser/.config/gcloud/sa-key.json`）。

> [!CAUTION]
> **注意：** 服務帳戶金鑰一旦外洩，可能帶來安全風險。請盡可能使用 Application Default Credentials 或短期 token，不要將服務帳戶金鑰儲存在本機工作站上。詳情請參閱[管理服務帳戶金鑰的最佳
> 做法](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys)。

### 環境變數

您也可以使用 Codex 主機上的環境變數來設定或覆寫您的設定：

- `GOOGLE_CLOUD_PROJECT`：設定您的 Google Cloud 專案 ID，讓您可以省略 `config.toml` 中的 `project_id`。
- `GOOGLE_CLOUD_LOCATION`：覆寫端點位置（預設為 `global`）。

## 選取模型並驗證存取權

設定完成後，請驗證您的連線與模型存取權：

1. 使用 `codex` 啟動新的工作階段，或在 Codex Desktop 中建立新工作。
2. 在 CLI 中執行 `/model`，或在 Codex Desktop 中開啟模型選擇器。
3. 為您的工作負載選取已啟用的模型：
   - `gpt-6.1-sol`：旗艦合作夥伴模型，適用於程式編寫與代理式工作流程。
   - `gpt-6-luna`：低延遲合作夥伴模型，適用於快速互動式輔助。
   - `gpt-6-astra`：能力最高的合作夥伴模型，適用於複雜的多步驟推理。
   - `gpt-6.1-terra`：均衡的合作夥伴模型，適用於高輸送量自動化。
4. 傳送測試提示詞（例如「List the files in the current directory」），確認驗證與請求處理成功。

## Codex 的功能支援情形

連線至 Agent Platform 時，Codex 使用 OpenAI Responses API。下表列出支援與不支援的功能：

| 功能 | 支援狀態 | 說明 |
|---|---|---|
| 本機 shell 與 bash 執行 | 支援 | Codex 在您開發機器的本機上、於核准的終端機範圍內執行 shell 指令。 |
| 檔案編輯與修補 | 支援 | Codex 在您的工作站本機讀取與修改檔案。 |
| 本機 Model Context Protocol (MCP) | 支援 | 在 `~/.codex/config.toml` 中設定的本機 MCP 伺服器會在您的工作站上執行。 |
| 用戶端函式呼叫 | 支援 | 模型工具請求由 Codex 用戶端在本機評估與執行。 |
| 代管的網路搜尋與檔案搜尋 | 不支援 | Private Preview 期間，Agent Platform 端點不提供 OpenAI 代管的搜尋工具。 |
| 代管的 Code Interpreter | 不支援 | 不提供由 OpenAI 代管的遠端雲端沙箱。程式碼執行使用本機工具在本機執行。 |

## 後續步驟

- 探索 [Responses
  API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses) 中的程式化 SDK 整合方式。
- 在 [OpenAI
  GPT Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai) 中查看模型功能與規格。
- 瞭解[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)與[零資料
  保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention)。
