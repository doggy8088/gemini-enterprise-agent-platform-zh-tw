---
title: "快速模式總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview"
lastmod: "2026-11-24T17:58:11+00:00"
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

使用快速模式的 Gemini Enterprise Agent Platform，您可以註冊並開始在 Google Cloud 上建構生成式 AI 應用程式。這個精簡的設定體驗簡化了組織、帳單與專案管理，讓您更輕鬆地存取 Google Cloud API。

如要進一步瞭解快速模式的 Agent Platform，請參閱 [Google Cloud
快速模式常見問題](https://cloud.google.com/resources/cloud-express-faqs)。

## 註冊快速模式

Agent Platform 快速模式適用於使用 `@gmail.com` [Google 帳戶](https://accounts.google.com/) 的開發人員：

- **新使用者**：Google Cloud 新使用者可以註冊免費層級的快速模式帳戶，在指定的配額內免費試用 Agent Platform 最多 90 天。註冊免費層級時不需要提供帳單資訊。您可以加入帳單帳戶，升級至付費層級。

  快速模式的 Agent Platform 與 [Google Cloud 免費方案](https://docs.cloud.google.com/free/docs/free-cloud-features) 是分開的，也無法透過該方案使用。如果您參加的是 [Google Cloud 免費方案](https://docs.cloud.google.com/free/docs/free-cloud-features.md.txt)，請參閱 **開始使用** 區段中的其他快速入門。

如要註冊快速模式的 Agent Platform，請從 Google Cloud 控制台開啟 **Express Mode**：

[前往 Express Mode](https://console.cloud.google.com/expressmode)

完成設定後，您可以依照下列其中一篇教學課程，開始使用快速模式的 Agent Platform：

- [教學課程：快速模式的 Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/studio-express-mode-quickstart.md.txt)
- [教學課程：快速模式的 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/express-mode-api-quickstart.md.txt)

## 瞭解快速模式的 Agent Platform

當您註冊快速模式時，Google Cloud 會代表您啟用 API。這個程序會在背景進行，因此您不需要手動設定資源，就能開始使用 Agent Platform。

註冊快速模式後，您可以使用下列項目：

- **Agent Studio 核心功能**。為不同的生成式 AI 模型測試及自訂提示詞，並取得要在應用程式中使用的對應程式碼。
- **API 金鑰**。驗證來自您應用程式的請求。
- **Google Cloud 新使用者 90 天免費層級**。在新使用者免費層級的 90 天期限內，您可以免費使用[支援快速模式的 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference.md.txt)，但不得超過其配額。您不需要提供帳單資訊。您可以隨時[啟用帳單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview#billing)，提高配額上限。

如果您是既有 Google Cloud 使用者，或在啟用帳單之後，90 天免費層級就會移除。您會轉換為付費層級，以使用更高的配額上限與額外的 Google Cloud 功能。隨著配額提高，您只需為實際使用的部分付費。您可以隨時選擇[結束快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview#endexpressmode)，開始使用所有 Google Cloud 服務與功能。

下表列出快速模式體驗與完整 Agent Platform 體驗之間的差異：

| 項目 | 免費層級的 Agent Platform 快速模式 | 完整的 Agent Platform |
|---|---|---|
| 時間限制 | 90 天 | 無限制 |
| 可用服務 | 基本生成式 AI 服務。 | 所有 Google Cloud 服務，包括 Agent Platform。 |
| 資料來源 | Google Drive | Google Cloud 中所有可用的資料來源。 |
| 配額 | 免費層級限制。請參閱[快速模式可用的模型與速率限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt#models)。 | 標準的隨用隨付限制。請參閱[速率限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。 |
| API 端點的標準格式 | 使用不含專案 ID 或地點的全域端點，並在 `x-goog-api-key` HTTP 標頭（或 `key` 查詢參數）中傳遞您的 API 金鑰。例如：`https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:streamGenerateContent` | 指定專案 ID 與地點。例如：`https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent` |

## 快速模式可用的模型與速率限制

您可以在快速模式中試用多種模型，包括 Gemini Flash 模型。下表列出快速模式可用的模型及其速率限制：

| 模型類別 | 可用模型 | 每分鐘請求數上限 |
|---|---|---|
| Gemini | [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | [動態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota.md.txt) |
| Gemini | [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | [動態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota.md.txt) |
| Gemini | [`gemini-3.1-pro-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) | [動態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota.md.txt) |
| Gemini | [`gemini-3-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) | [動態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota.md.txt) |
| Gemini | [`gemini-2.5-pro`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) | 10 |
| Gemini | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | 10 |
| Gemini | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | 10 |
| Gemini | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) | 10 |

快速模式僅支援上表所列的模型。專用的 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 模型，例如
[Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
(`gemini-3.8-live`) 與
[Gemini 2.5 Flash Live API Native Audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt)
(`gemini-live-2.5-flash-native-audio`)，在快速模式中不受支援，且快速模式的 Google Cloud 控制台也無法使用 Gemini Live API。如要使用
[受支援的 Gemini Live API 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#supported-models)，
請將快速模式[升級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt#endexpressmode)為標準 Google Cloud 帳戶。

## 快速模式 Agent Platform 的工作流程

只要三個步驟，您就能開始從應用程式向 Agent Platform API 傳送請求：

1. [註冊快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt#eligibility)後，使用 Agent Studio 試用 Agent Platform 功能：


   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio)

   <br />

   例如，選取 **Agent Studio \> Create prompt**，使用多種 Gemini 模型建立及最佳化多模態提示詞。
2. 取得您以 UI 實作內容的程式碼。

   在提示詞頁面上，按一下 **Build with code \> Get code**。系統會開啟一個面板，顯示以程式設計方式傳送與您在 UI 中相同請求的程式碼。您可以取得程式語言或 curl 版本的程式碼。您可以使用 [Google Colab](https://colab.research.google.com/) 試用 Python 程式碼。
3. 使用您的 API 金鑰向 Agent Platform API 進行驗證。

   在快速模式的 Google Cloud 控制台中，開啟 **APIs \& Services \> Credentials**：


   [前往 Credentials](https://console.cloud.google.com/apis/credentials)

   <br />

   然後，將您的 Generative Language API Key 複製到程式碼中標示 `"YOUR_API_KEY"` 的位置。例如：

   <br />


   ### Python

   適用於 Python 的 Google Gen AI SDK 可在 PyPI 與 GitHub 上取得：
   - [`google-genai` on PyPI](https://pypi.org/project/google-genai/)
   - [`python-genai` on GitHub](https://github.com/googleapis/python-genai)

   如要進一步瞭解，請參閱
   [Python SDK 參考文件（在新分頁中開啟）](https://googleapis.github.io/python-genai/)。


   ```python
   from google import genai

   # TODO(developer): Update below line
   API_KEY = "YOUR_API_KEY"

   client = genai.Client(vertexai=True, api_key=API_KEY)

   response = client.models.generate_content(
       model="gemini-3.5-flash",
       contents="Explain bubble sort to me.",
   )

   print(response.text)
   # Example response:
   # Bubble Sort is a simple sorting algorithm that repeatedly steps through the list
   ```

   <br />

## 快速模式有何不同

快速模式的 Agent Platform 僅提供生成式 AI 的部分功能。因此，如果您是以快速模式註冊，部分 Agent Platform 文件與您無關。如需快速模式可用 API 端點的詳細資訊，請參閱
[快速模式 Agent Platform REST API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference)。

此外，Google Cloud 客戶通常使用*組織*與*專案*來處理資源（例如呼叫 API 端點）。使用快速模式的 Agent Platform 時，您不需要煩惱組織或專案。不過，在使用快速模式 Agent Platform 期間，您參閱的部分 Google Cloud 文件可能會提到這些概念。您仍然可以使用這些文件，但請忽略提及組織與專案的概念和操作說明。此外，您在註冊快速模式時選取的[地點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)，會在整個使用體驗中沿用。

在快速模式中呼叫 REST API 端點時，請使用快速模式的全域端點格式，並以 API 金鑰進行驗證：

|---|---|
| 標準端點 URL | `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent` |
| 快速模式的端點 URL | `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:streamGenerateContent` |

在快速模式中傳送 REST 請求時，請留意下列端點與驗證細節：

- **發布者模型路徑 (`{model}`)**：在 [快速模式 Agent Platform REST API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference.md.txt) 中，`https://aiplatform.googleapis.com/v1/{model}:streamGenerateContent` 與 `https://aiplatform.googleapis.com/v1beta1/{model}:streamGenerateContent` 等端點範本使用 `{model}` 表示完整的發布者模型資源路徑 (`publishers/google/models/MODEL_ID`)。兩者都會解析為相同的端點 URL。
- **API 金鑰驗證標頭**：不需要將 API 金鑰以查詢參數傳遞。請將 API 金鑰放在 `x-goog-api-key` HTTP 標頭中傳遞（例如 `-H "x-goog-api-key: API_KEY"`）。如果您的用戶端環境不允許設定 HTTP 標頭，您可以改用 `key` 系統查詢參數傳遞 (`?key=API_KEY`)。如需更多資訊，請參閱[使用 API 金鑰](https://docs.cloud.google.com/docs/authentication/api-keys-use.md.txt)。

## 查看及管理 API 金鑰

如要向[支援快速模式的 Agent Platform API 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference)進行驗證，請使用註冊時為您建立的 API 金鑰，或您在快速模式中建立的任何金鑰。API 金鑰是您註冊快速模式時自動產生的加密字串。您可以在 **APIs \& Services** 頁面上查看及管理這些 API 金鑰。

如要進一步瞭解管理 API 金鑰的最佳做法，請參閱 [管理 API 金鑰的最佳做法](https://docs.cloud.google.com/docs/authentication/api-keys-best-practices)。

如要查看及管理您的 API 金鑰，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **API Keys** 頁面：

   <br />

   [前往 API Keys](https://console.cloud.google.com/agent-platform/studio/settings/api-keys)

   <br />

## 啟用及管理帳單

您可以啟用帳單，提高配額並移除 90 天限制。

啟用帳單後，您只需為實際使用的部分付費。您也可以儲存提示詞，並使用 Google Cloud 控制台中未啟用帳單時呈灰色不可用的額外設定。

如要管理帳單，請執行下列操作：

1. 前往快速模式的 Agent Studio 總覽頁面。

   [前往 Agent Studio](https://console.cloud.google.com/freetrial/?redirectPath=/agent-platform/studio)
2. 在快速模式的 Google Cloud 控制台中，開啟 **Billing**：


   [前往 Billing](https://console.cloud.google.com/billing/linkedaccount)

   <br />

3. 管理您的帳單帳戶。

## 開始使用所有 Google Cloud 功能與服務

快速模式旨在協助您快速上手。當您準備好使用其他 Google Cloud 服務，或需要更完整地掌控您的環境時，可以將快速模式帳戶轉換為標準 Google Cloud 帳戶。這個程序有時稱為*升級*。

只要升級快速模式帳戶，您就能在專案中使用 Google Cloud 提供的所有功能與服務。

如要從快速模式升級，請執行下列操作：

1. 前往快速模式的 Agent Studio 總覽頁面。

   [前往 Agent Studio](https://console.cloud.google.com/freetrial/?redirectPath=/agent-platform/studio)
2. 按一下 **Activate now**，並依照指示操作。

從快速模式升級後，呼叫 REST API 端點時，請指定您的專案 ID 與地點，而不是 API 金鑰。例如：

```bash
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent
```
