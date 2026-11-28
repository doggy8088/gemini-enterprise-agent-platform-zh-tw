---
title: "重試策略"
original_title: "Retry strategy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy"
lastmod: "2026-11-20T00:25:16+00:00"
---

Google Gen AI SDK 用戶端程式庫內建自動重試邏輯，採用指數退避處理逾時、網路問題與速率限制（HTTP `429` 與 `5xx` 狀態碼）等暫時性錯誤。例如，Python SDK 會自動重試暫時性錯誤最多四次，初始延遲約 1 秒，最大延遲為 60 秒。SDK 預設即會處理這些情況，但您可以調整此行為，使其更符合您的工作負載需求。

## 判斷何時重試

在實作自訂重試策略之前，請先考量端點選擇、付款模式與工作負載如何影響您的需求。

### 選擇合適的端點

- **全域端點**：基於可用性考量，建議使用此端點。全域端點會動態路由流量，可減少因區域容量問題而需要在用戶端重試的情況。
- **區域端點**：限定於特定位置。若某個區域過載，立即重試可能失敗；此時應改考慮容錯移轉策略。

### 依付款模式調整

- [**標準隨用隨付**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)：使用共用資源。請使用指數退避，處理流量尖峰造成的暫時性速率限制錯誤（429）。
- [**Flex 隨用隨付**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt)：專為優先順序較低、處理速度較慢的情境設計。**請勿**積極重試；應改為提高請求逾時時間（例如提高至 30 分鐘），讓系統有時間完成工作。
- [**Priority 隨用隨付**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)：專為對延遲敏感、可靠性要求高的工作負載設計，且無須像 Provisioned Throughput 那樣預先承諾用量。若在此層級收到 429 錯誤，請以指數退避重試，但務必確保未超過配額。
- [**Provisioned Throughput**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)：使用保留容量。頻繁出現錯誤通常表示您已超過購買的容量，增加重試次數未必能解決根本問題。

### 定義延遲容忍度

- **即時**（例如聊天）：快速失敗。請限制重試次數，避免使用者無限期等待回應。
- **Batch Inference**：**請勿重試個別項目。** Batch 服務會自動重試工作內的個別請求，以追求高完成率。您唯一需要負責的，是成功*提交*工作一次。如需更多資訊，請參閱 [Batch prediction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)。

## 識別可重試的錯誤

判斷某個請求是否可安全重試，主要有兩個因素：

### 回應

收到的錯誤碼或回應會指出問題是暫時性還是永久性。與暫時性問題相關的回應通常可以重試，包括：

- **HTTP 狀態碼**：`408`（Request Timeout）、`429`（Too Many Requests）與 `5xx`（Server Errors）。
- **網路問題**：Socket 逾時與 TCP 連線中斷。

如需更多資訊，請參閱 [API errors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/api-errors.md.txt)。

> [!NOTE]
> **Note:** Permanent errors (e.g., `401` Authorization, `400` Bad Request) indicate issues with the request itself and shouldn't be retried without changes. `499` (Client Closed Request) typically means the client closed the connection before the server could respond. Check logs and increase client-side timeout.

### 冪等性

冪等請求可以重複執行，而不會改變資源的最終狀態。判斷冪等性時請考量以下事項：

- **一律冪等**：列出作業（不會修改資源）、取得請求、token 計數請求與嵌入請求。
- **絕不冪等**：每次成功都會建立唯一資源的作業，例如建立新的微調模型。
- **生成式 AI 的細微差別**：雖然 `generateContent` 因生成模型的隨機特性而非嚴格冪等，但由於它不會修改伺服器端狀態，針對暫時性錯誤重試通常是安全的。

## 設定重試

Google Gen AI SDK 可讓您透過用戶端參數或 `HttpRetryOptions` 設定重試行為。

### 關鍵參數

- **`initial_delay`**：第一次重試前的初始延遲秒數（預設值：`1.0`）。
- **`attempts`**：重試次數上限（預設值：`5`）。
- **`exp_base`**：指數退避計算的基數（預設值：`2`）。
- **`max_delay`**：重試之間的最大延遲秒數（預設值：`60`）。
- **`jitter`**：為退避加入隨機延遲的因子（預設值：`1`）。
- **`http_status_codes`**：會觸發重試的狀態碼清單。

### 範例

### 用戶端層級設定

您可以在初始化用戶端時全域設定選項。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location="global",
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            initial_delay=1.0,
            attempts=5,
            http_status_codes=[408, 429, 500, 502, 503, 504],
        ),
        timeout=120 * 1000,
    ),
)
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.HttpRetryOptions;

HttpOptions httpOptions = HttpOptions.builder()
  .retryOptions(
      HttpRetryOptions.builder()
          .attempts(5)
          .httpStatusCodes(408, 429, 500, 502, 503, 504).build())
  .build();

Client client = Client.builder()
  .project(PROJECT_ID)
  .location("global")
  .vertexAI(true)
  .httpOptions(httpOptions)
  .build();
```

### 請求層級設定

您也可以使用 `config` 參數，為單一請求覆寫設定。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Tell me a joke about a rabbit.",
    config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=1.0,
                attempts=10,
                http_status_codes=[408, 429, 500, 502, 503, 504],
            ),
            timeout=120 * 1000,
        )
    )
)
```

### Flex PayGo

對於 Flex PayGo，由於處理速度較慢且有透明重試機制，預設逾時為 10 分鐘。使用者可以將其提高至 30 分鐘，以獲得更好的成功率。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
  vertexai=True, project=PROJECT_ID, location='global',
  http_options=types.HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex" # Use Flex PayGo
      },
      timeout = 30 * 60 * 1000 # Increase to 30 minutes
  )
)
```

## 最佳做法與反模式

無論您是使用預設重試機制、自訂重試機制，還是自行實作重試邏輯，都請遵循以下最佳做法，並避免常見的反模式。

### 最佳做法

- **使用指數退避**：第一次重試前先等待短暫時間（例如 1 秒），然後以指數方式增加延遲（例如 2 秒、4 秒、8 秒）。
- **加入 jitter**：在延遲中加入隨機的「jitter」，有助於避免所有用戶端在完全相同的時間重試。
- **針對特定錯誤重試**：只針對暫時性錯誤（`429`、`408`、`5xx`）重試。
- **設定重試上限**：定義重試次數上限，避免無限迴圈。
- **監控並記錄**：記錄重試次數、錯誤類型與回應時間等詳細資訊，以利偵錯您的策略。

### 重試反模式

- **不退避就重試**：立即重試可能導致連鎖故障，並使服務不堪負荷。
- **重試不可重試的錯誤**：請勿重試用戶端錯誤（`429`／`408` 以外的 `4xx`），因為這類錯誤表示 API 金鑰無效或語法錯誤等問題。
- **無條件重試非冪等作業**：重複執行非冪等作業可能帶來副作用，例如產生重複的資源。
- **忽略重試上限**：無限重試可能導致資源耗盡；請務必設定次數上限。

## 後續步驟

- [在 Colab 中設定重試選項](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/sdk/retries/configure_retries.ipynb)。
- 進一步瞭解 [API errors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/api-errors.md.txt)。
- 瞭解 [Quotas and system limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。
- 瞭解 [Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
