---
title: "濫用監控"
original_title: "Abuse monitoring"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring"
lastmod: "2026-12-04T00:47:13+00:00"
---

Google 會監控 Gemini Enterprise Agent Platform 上的生成式 AI 流量，偵測是否可能違反可接受使用政策（AUP）與禁止使用政策。
多租戶應用程式與 API 轉售商也可以傳入匿名化的
`safety_identifier` 標籤，讓政策回饋能針對特定的最終使用者，而不是整個專案。

## 未被指定為「Google Frontier Models」或「Advanced AI」的 Google 模型

如 [Google Cloud
Platform 服務條款](https://cloud.google.com/terms/)第 4.3 節「Generative AI Safety and Abuse」所述，Google 採用
下列流程偵測潛在濫用行為，以及是否違反其[可接受
使用政策](https://cloud.google.com/terms/aup)與[禁止使用
政策](https://policies.google.com/terms/generative-ai/use-policy)，這是向客戶提供生成式 AI 服務的一環。

- **自動偵測**：Google 使用自動化安全分類器偵測潛在的濫用與違規行為。

- **提示詞記錄與人工審查**：如果自動化安全分類器偵測到可疑活動，需要進一步調查客戶是否違反我們的政策，Google 可能會記錄客戶的提示詞，僅用於檢視是否違反 AUP 或禁止使用政策。這類資料不會用於訓練或微調任何 AI/ML 模型。這類資料會安全地儲存在客戶為其專案所選的同一區域或多區域中，最長 90 天，並遵循 Google Cloud 的各項保證，例如資料駐留、存取透明化與 VPC Service Controls。用於濫用監控的提示詞記錄，不會以客戶管理的加密金鑰（CMEK）加密。

  - **處置**：獲授權的 Google 員工可以評估被標記的提示詞，並可能聯絡客戶要求說明。如果客戶未處理該行為，或發生重複或嚴重的濫用行為，Google 可能會暫停或終止客戶存取 Gemini Enterprise Agent Platform 或 Google Cloud 服務的權限。

  - **適用服務**：Google 的生成式 AI 服務。

  - **適用客戶**：僅限 Google Cloud 使用受 [Google Cloud Platform 服務
    條款](https://cloud.google.com/terms/)規範的客戶。也就是說，簽有 Google Cloud 主協議的客戶，預設可豁免於此濫用監控的提示詞記錄。

## Google Frontier Models

如[服務專屬條款](https://cloud.google.com/terms/service-terms)第 34 節「Google Frontier Models」所述，
Google 採用下列流程偵測潛在濫用行為，以及是否違反其協議，包括[可接受使用
政策](https://cloud.google.com/terms/aup)與[禁止使用
政策](https://policies.google.com/terms/generative-ai/use-policy)，這是向客戶提供生成式 AI 服務的一環。

- **用於濫用監控的提示詞與回應記錄**：Google 可能會記錄客戶的提示詞與回應，僅用於確保 Google Frontier Models 的安全使用，以及客戶對其 Google 協議的遵循（即[服務專屬
  條款](https://cloud.google.com/terms/service-terms)中所述的「目的」）。這包括以自動化方式處理資料，產生匿名化的 shingle 並分析使用模式，僅用於上述目的。這類資料不會用於訓練或微調任何 AI/ML 模型。這些記錄會安全地儲存在客戶的環境內，最長 30 天。用於濫用監控的提示詞記錄不會以 CMEK 加密。客戶無需為此記錄付費。

- **符合 ZDR 的濫用記錄（適用於簽有 Cloud 主協議的客戶）**：[服務專屬
  條款](https://cloud.google.com/terms/service-terms)第 34 節「Google Frontier Models」並未授予 Google 進行人工審查的權利。因此，對於簽有 Cloud 主協議的客戶，這些記錄遵循 ZDR 標準，因為它們儲存在客戶的環境內，且豁免於人工審查。

- **人工審查濫用記錄（適用於受 Google Cloud 線上條款規範的客戶）**：如 [Google Cloud Platform 服務條款](https://cloud.google.com/terms/)第 4.3 節「Generative AI Safety and Abuse」所述，Google 可能會對被濫用分類器標記的提示詞進行人工審查，僅用於判斷是否違反 AUP 或禁止使用政策。這類資料不會用於訓練或微調任何 AI/ML 模型。只有 Google Cloud 使用受 [Google Cloud Platform 服務
  條款](https://cloud.google.com/terms/)規範的客戶才在人工審查的範圍內。也就是說，簽有 Google Cloud 主協議的客戶，預設可豁免於此濫用監控的人工審查。

- **適用模型**：[Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
  （Google Frontier Model）、
  [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
  （Google Frontier Cyber Model）、
  [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)（Google Frontier Model）、
  [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
  （Google Frontier Cyber Model）、
  [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
  （Google Frontier Cyber Model）。

- **適用服務**：Google 的生成式 AI 服務。

## 非 Google 的 Advanced AI 模型

如[Advanced AI 安全附錄](https://cloud.google.com/terms/advanced-ai-safety-addendum)所述，
Google Cloud 已為被指定為「Advanced AI」的模型實施更嚴格的濫用監控系統。

- **提示詞與回應記錄**：所有提示詞與回應都會被記錄並安全儲存最長 30 天，僅用於監控濫用行為。這類資料不會用於訓練或微調任何 AI/ML 模型。這類資料儲存在客戶為其專案所選的同一區域或多區域中，並遵循 Google Cloud 的各項保證，例如資料駐留、存取透明化與 VPC Service Controls。用於濫用監控的提示詞與回應記錄不會以 CMEK 加密。使用某些 Advanced AI 功能時，可能無法選擇退出提示詞與回應記錄。如需釐清，請聯絡您的客戶團隊。

- **自動化調查**：Google 與模型供應商會部署自動化調查工具（包括安全分類器），分析記錄的資料並偵測潛在的濫用與違規行為。

- **處置**：獲授權的 Google 員工可以評估被標記的提示詞，並可能聯絡客戶要求說明。如果客戶未處理該行為，或發生重複或嚴重的濫用行為，Google 可能會暫停或終止客戶存取 Gemini Enterprise Agent Platform 或 Google Cloud 服務的權限。

- **適用服務**：被指定為「Advanced AI」的模型與功能，包括：

  - Anthropic 模型：

    - Claude Mythos（所有版本）
    - Claude Fable（所有版本）
    - Claude Opus \>=4.7 與 Sonnet \>=5，前提是在 Anthropic 的 [Cyber Verification
      Program](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude)（CVP）中使用，且 `advanced_ai_enabled` 設為 `true`。這些模型的其他所有用途均不在 Advanced AI 安全附錄的範圍內。如要為 Claude 模型註冊並啟用 CVP，請參閱 [Cyber Verification Program for
      Claude](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program)。
  - OpenAI 模型：

    - GPT Astra（所有版本）
    - GPT Sol（所有版本）
    - GPT Terra（所有版本）
    - GPT Luna（所有版本）
    - 平台上提供的所有其他 OpenAI 模型均未被指定為「Advanced AI」，不受 Advanced AI 安全附錄規範。
- **客戶選擇退出**：部分模型供應商針對特定模型提供零資料保留
  （ZDR），讓獲核准的專案豁免於 Advanced AI 安全附錄，但存取並非保證，且需要供應商核准。詳情請依您的需求聯絡 Google Cloud 客戶團隊。

### 同意 Advanced AI 安全附錄

每個專案在啟用 Advanced AI 模型之前，都必須先同意 Advanced AI 安全附錄一次。同意程序是在 Google Cloud 控制台的 Model Garden 中，於啟用任何 Advanced AI 模型之前完成。

同意的使用者必須確認自己是代表其組織行事，且具備使客戶受該附錄義務約束的必要權限。如要表示同意，使用者必須具備
`aiplatform.consents.update` 權限，該權限包含在
`aiplatform.admin` 角色中。

### 管理 Advanced AI 安全附錄

如要防止使用者同意此附錄，管理員可以：

- 在 [IAM](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt) 中對 `aiplatform.consents.update` 權限落實最小權限原則。
- [停用對 Model Garden 模型的存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)，範圍包括 Advanced AI 安全附錄涵蓋的模型。

## 合作夥伴專屬條款

在 Gemini Enterprise Agent Platform 上使用合作夥伴模型，須遵守合作夥伴專屬條款。

### Anthropic

在 Gemini Enterprise Agent Platform 上使用 Anthropic 模型，須受 Anthropic 的
[商業服務條款](https://www.anthropic.com/legal/commercial-terms)
或與 Anthropic 簽訂的其他適用協議規範；Anthropic Advanced AI 的使用則受 Anthropic [服務專屬
條款](https://www.anthropic.com/legal/service-specific-terms)第 F 節規範。本頁所述的濫用監控系統即用於確保對這些條款的遵循。

#### 資料保留

對於 Google Cloud 上的 Anthropic Claude Fable 5 與 Mythos 5，提示詞與回應會保留最長 30 天。如要使用 Google Cloud 上的 Anthropic Claude Fable 5 與 Mythos 5，依 Anthropic 的要求，您必須啟用與 Anthropic 分享這類資料以進行濫用監控。

## 在 API 呼叫中傳入最終使用者安全識別碼

API 轉售商、模型彙整商，以及有外部使用者的應用程式，可以在請求的 `labels` 欄位中傳入唯一的 `safety_identifier` 金鑰。附加個別使用者的安全識別碼，有助於 Google 將政策違規歸因於特定的最終使用者，避免對整個專案採取強制處置。

在 API 請求中傳入 `safety_identifier` 時，請遵守下列要求：

- **格式與長度**：為每位最終使用者指派一個 1 至 63 個字元的唯一字串，只能包含小寫字母、數字、底線（`_`）或連字號（`-`）。長度超過 63 個字元，或包含大寫字母或 `@`、`.` 等符號的值，會以 HTTP `400
  INVALID_ARGUMENT` 錯誤失敗。如果您以 SHA-256 對使用者 ID 進行雜湊，請將小寫十六進位摘要截斷為 63 個字元以內。
- **隱私**：請勿在 `safety_identifier` 值中包含個人識別資訊（PII），例如電子郵件地址或全名。請改用匿名化的使用者名稱或截斷後的雜湊。
- **支援的模型與端點**：支援 Gemini 的 `generateContent` 與 `streamGenerateContent` 請求（`global`、多區域與區域端點），以及 Veo 的 `predictLongRunning` 請求（區域端點，例如 `us-central1`）。
- **存取與計費**：傳入 `labels` 不需要 `aiplatform.endpoints.predict` 預測權限以外的額外 IAM 權限，也不會產生額外的 API 費用。每個 Cloud Billing 帳戶若有超過 1,000 個不重複值的金鑰，可能會從成本報表中省略，但不影響濫用歸因。一般標籤限制請參閱[標籤的
  要求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls#requirements)。

下列範例在 `labels` 欄位中傳入最終使用者的 `safety_identifier`：

### REST (Gemini)


在使用任何請求資料之前，請先進行下列替換：

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。例如 `my-genai-project`。
- 將 `labels.safety_identifier` 中的 `user_session_001` 換成您匿名化後的最終使用者識別碼（1 至 63 個小寫字母、數字、底線或連字號，且不含個人識別資訊）。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Summarize the key responsibilities of an API gateway."
        }
      ]
    }
  ],
  "labels": {
    "safety_identifier": "user_session_001"
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

下列指令使用 `gcloud auth print-access-token` 搭配使用者憑證，供本機測試使用。在生產環境中，請使用附加服務帳戶的[應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

下列指令使用 `gcloud auth print-access-token` 搭配使用者憑證，供本機測試使用。在生產環境中，請使用附加服務帳戶的[應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```


成功的請求會回傳 HTTP `200 OK` JSON 回應，其中包含生成的 `candidates` 與 `usageMetadata`：

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "An API gateway routes client requests, enforces authentication and rate limits, and centralizes observability across backend services."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 10,
    "candidatesTokenCount": 24,
    "totalTokenCount": 34
  }
}
```

### Python (Gemini)


使用適用於 Python 的 Google Gen AI SDK
（`google-genai >= 1.0.0`），將
`PROJECT_ID` 換成您的 Google Cloud 專案 ID（例如
`my-genai-project`）：

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Summarize the key responsibilities of an API gateway.",
    config=types.GenerateContentConfig(
        labels={"safety_identifier": "user_session_001"},
    ),
)
print(response.text)
```

### REST (Veo)


在使用任何請求資料之前，請先進行下列替換：

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。例如 `my-genai-project`。
- 將 `labels.safety_identifier` 中的 `user_session_001` 換成您匿名化後的最終使用者識別碼（1 至 63 個小寫字母、數字、底線或連字號，且不含個人識別資訊）。


HTTP 方法與 URL：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-3.1-generate-001:predictLongRunning
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "prompt": "A slow aerial pan over a coastal lighthouse at sunrise."
    }
  ],
  "parameters": {
    "aspectRatio": "16:9",
    "sampleCount": 1
  },
  "labels": {
    "safety_identifier": "user_session_001"
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

下列指令使用 `gcloud auth print-access-token` 搭配使用者憑證，供本機測試使用。在生產環境中，請使用附加服務帳戶的[應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-3.1-generate-001:predictLongRunning"
```

#### PowerShell

下列指令使用 `gcloud auth print-access-token` 搭配使用者憑證，供本機測試使用。在生產環境中，請使用附加服務帳戶的[應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-3.1-generate-001:predictLongRunning" | Select-Object -Expand Content
```


成功的請求會回傳 HTTP `200 OK` JSON 回應，其中包含長時間執行作業的資源 `name`：

#### Response

```
{
  "name": "projects/my-genai-project/locations/us-central1/publishers/google/models/veo-3.1-generate-001/operations/7f8e9d0c-1234-5678-9abc-def012345678"
}
```

### Python (Veo)


使用適用於 Python 的 Google Gen AI SDK
（`google-genai >= 1.69.0`），將
`PROJECT_ID` 換成您的 Google Cloud 專案 ID（例如
`my-genai-project`）：

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="us-central1",
)

operation = client.models.generate_videos(
    model="veo-3.1-generate-001",
    prompt="A slow aerial pan over a coastal lighthouse at sunrise.",
    config=types.GenerateVideosConfig(
        aspect_ratio="16:9",
        labels={"safety_identifier": "user_session_001"},
    ),
)
print(operation.name)
```

## 後續步驟

- 瞭解 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 為 API 呼叫加上[自訂中繼資料標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)。
