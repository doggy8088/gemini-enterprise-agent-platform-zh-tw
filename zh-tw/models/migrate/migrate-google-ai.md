---
title: "從 Google AI 遷移"
original_title: "Migrate Google AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai"
lastmod: "2026-11-20T17:10:59+00:00"
---

隨著您的 [Gemini API](https://ai.google.dev/gemini-api/docs)
應用程式逐漸成熟，您可能會發現自己需要一個更完整的平台，以便端到端建構及部署生成式 AI 應用程式與解決方案。
Gemini Enterprise Agent Platform 提供全方位的工具生態系，讓開發人員充分運用生成式 AI 的能力，涵蓋應用程式開發初期、應用程式部署、應用程式代管，以及大規模管理複雜資料等階段。

透過 Gemini Enterprise Agent Platform，您可以存取一整套 Machine Learning
Operations (MLOps) 工具，簡化 AI 模型的使用、部署與監控，以提升效率與可靠性。此外，與資料庫、Development Operations (DevOps) 工具、記錄、監控及
IAM 的整合，提供了管理整個生成式 AI 生命週期的全方位方法。

## 單獨使用 Gemini API 與 Gemini Enterprise Agent Platform 的差異

下表概述 Gemini API 與 Gemini Enterprise Agent Platform 的主要差異，協助您決定哪個選項最符合您的用途：

| **功能** | **Gemini API** | **Gemini Enterprise Agent Platform** |
| Endpoint names | `generativelanguage.googleapis.com` | `aiplatform.googleapis.com` |
| Sign up | Google Account | Google Cloud account (with terms agreement and billing) |
| Authentication | API Key or [OAuth](https://ai.google.dev/gemini-api/docs/oauth) (if connected to Google Cloud project) | Google Cloud service account |
| User interface playground | Google AI Studio | Agent Studio on Gemini Enterprise Agent Platform |
| API \& SDK | Server and mobile/web client SDKs - Server: Python, JavaScript/TypeScript, Go, Java, C#, ABAP - Mobile/Web client (via [Firebase AI Logic](https://firebase.google.com/docs/ai-logic)): Android (Kotlin/Java), Swift, Web, Flutter, and Unity | Server and mobile/web client SDKs - Server: Python, JavaScript/TypeScript, Go, Java, C#, ABAP - Mobile/Web client (via [Firebase AI Logic](https://firebase.google.com/docs/ai-logic)): Android (Kotlin/Java), Swift, Web, Flutter, and Unity |
| No-cost usage of API \& SDK | Yes, [where applicable](https://ai.google.dev/gemini-api/docs/billing#is-Gemini-free-in-EEA-UK-CH) | $300 Google Cloud credit for new users |
| Quota (requests per minute) | 依模型與定價方案而異 (請參閱 [詳細資訊](https://ai.google.dev/pricing)) | 依模型與區域而異 (請參閱 [詳細資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)) |
| Commercial terms | 標準服務條款。不計入 Google Cloud 承諾用量。所有客戶支付相同價格。 | 企業級的資料處理、安全性與隱私條款。計入 Google Cloud 承諾用量。大量工作負載可享有自訂合約與折扣 (請聯絡業務團隊)。 |
| Enterprise support and SLA | 無企業級支援或服務等級協議 (SLA)。 | 全天候企業級支援，以及服務可用性的 SLA。 |
| Compliance and governance | 無合規認證 (例如 HIPAA、SOC2)。受監管的客戶應改用 Gemini Enterprise Agent Platform。 | 支援 HIPAA 與 SOC2 等認證的合規要求。提供資料落地、客戶自行管理的加密金鑰，以及 Access Transparency。 |
| Security | API 金鑰驗證。 | 使用 IAM (服務帳戶、OAuth) 進行驗證，安全性更高。透過 Virtual Private Cloud 強化安全性。 |
| Infrastructure | 全球端點。 | 全球端點與區域端點。 |
| Dedicated capacity | 無法存取專用容量。 | 可透過 Provisioned Throughput 存取專用容量。 |
| Model access | 可存取 Google 的模型。 | 可存取 Model Garden 中豐富的 Google 與第三方模型。 |
| Google model improvement | - **Free tier**: Your prompts and responses may be used to improve Google products. - **Paid tier**: Your prompts, responses, and data are never used to improve Google products. | 您的提示詞、回應與資料絕不會用於改善 Google 產品。 |
| Advanced features | 標準功能集。 | 完整支援模型微調等功能，以及更多種類的嵌入模型。 |
| MLOps | No | Full MLOps on Gemini Enterprise Agent Platform (examples: model evaluation, Gemini Enterprise Agent Platform Model Monitoring, Model Registry) |
|---|---|---|

## 啟用 API

如要使用 Gemini Enterprise Agent Platform，您必須在您的
Google Cloud 專案中啟用 Gemini Enterprise Agent Platform API：

[啟用
Gemini Enterprise Agent Platform API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com)

此外，如要使用 Agent Runtime on Gemini Enterprise Agent Platform 或 Agent Studio on Gemini Enterprise Agent Platform 等功能建構及部署代理程式，您可能需要啟用下列 API：

- [Cloud Storage API](https://console.cloud.google.com/apis/library/storage.googleapis.com)
- [Cloud Logging API](https://console.cloud.google.com/apis/library/logging.googleapis.com)
- [Cloud Monitoring API](https://console.cloud.google.com/apis/library/monitoring.googleapis.com)
- [Cloud Trace API](https://console.cloud.google.com/apis/library/cloudtrace.googleapis.com)
- [Cloud Resource Manager API](https://console.cloud.google.com/apis/library/cloudresourcemanager.googleapis.com)
- [Artifact Registry API](https://console.cloud.google.com/apis/library/artifactregistry.googleapis.com)

其他功能，例如 Agent Gateway 或與 Google Workspace 等其他 Google 服務的整合，可能需要啟用額外的 API。如要啟用其他 API，請前往 Google Cloud 控制台的 [API 程式庫](https://console.cloud.google.com/apis/library)。

## 遷移步驟

下列各節說明將 Gemini
API 程式碼遷移至 Gemini Enterprise Agent Platform 所需的步驟。這些步驟假設您已將 Google AI Studio 的提示詞資料儲存在 Google Drive 中。

遷移至 Gemini Enterprise Agent Platform 時：

- 您可以使用現有的 Google Cloud 專案 (與您產生 Gemini API 金鑰時所用的專案相同)，也可以建立新的 [Google Cloud 專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt)。
- Gemini API 與 Gemini Enterprise Agent Platform 支援的區域可能不同。請參閱 [Google Cloud 生成式
  AI 支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)清單。
- 您在 Google AI Studio 中建立的任何模型，都需要在 Gemini Enterprise Agent Platform 中重新訓練。

### 1. 將提示詞遷移至 Agent Studio

您的 Google AI Studio 提示詞資料儲存在 Drive 資料夾中。本節說明如何將提示詞遷移至 Agent Studio。

1. 開啟 [Drive](https://drive.google.com)。
2. 前往存放提示詞的 **AI_Studio** 資料夾。 ![Location of prompts in Drive](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/migrate/images/ai-studio-drive.png)
3. 將提示詞從 Drive 下載到本機目錄。

   > [!NOTE]
   > **Note:** Prompts downloaded from Drive are in the text (`txt`) format. Before you upload them to Agent Studio, change the file extensions from `.txt` to `.json` to convert them to JSON files.

4. 在 Google Cloud 控制台中開啟 [Agent Studio](https://console.cloud.google.com/agent-platform/generative)。

5. 在 **Gemini Enterprise Agent Platform** 選單中，按一下「**Recents \> View all**」開啟
   **Prompt management** 選單。

6. 按一下「**Import prompt**」。

7. 在「**Prompt file**」欄位旁按一下「**Browse**」，然後從本機目錄選取一個提示詞。

   如要大量上傳提示詞，您必須手動將提示詞合併為單一 JSON 檔案。
8. 按一下「**Upload**」。

### 2. 將訓練資料上傳至 Agent Studio

如要將訓練資料遷移至 Gemini Enterprise Agent Platform，您需要將資料上傳至 Cloud Storage 值區。如需詳細資訊，請參閱
[微調簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)

### 3. 刪除未使用的 API 金鑰

如果您不再需要使用 Gemini API 金鑰，請遵循安全性最佳做法將其刪除。

如要刪除 API 金鑰：

1. 開啟 [Google Cloud API Credentials](https://console.cloud.google.com/apis/credentials)
   頁面。

2. 找到您要刪除的 API 金鑰，然後按一下「**Actions**」圖示。

3. 選取「**Delete API key**」。

4. 在「**Delete credential**」對話框中，選取「**Delete**」。

   刪除 API 金鑰需要幾分鐘才能生效。生效完成後，任何使用已刪除 API 金鑰的流量都會遭到拒絕。

> [!IMPORTANT]
> **Important:** If you delete a key that's still used in production and need to recover it, see [`gcloud beta services api-keys
> undelete`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/api-keys/undelete).

## 後續步驟

- 使用 [Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt) 試用快速入門教學課程

- [連線至 Knowledge MCP 伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/connect-to-the-knowledge-mcp-server.md.txt)。
