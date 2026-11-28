---
title: "使用 Provisioned Throughput"
original_title: "Use Provisioned Throughput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明 Provisioned Throughput 的運作方式、如何控制超額部分或略過 Provisioned Throughput，以及如何監控用量。

## Provisioned Throughput 的運作方式

本節透過配額強制執行期間的配額檢查，說明 Provisioned Throughput 的運作方式。

### Provisioned Throughput 配額檢查

您的 Provisioned Throughput 配額上限，是購買的生成式 AI 規模單位（GSU）數量與每個 GSU 輸送量的乘積。系統會在您的*配額強制執行期間*內，每次您提出請求時檢查此配額；配額強制執行期間指的是 Provisioned Throughput 配額上限的強制執行頻率。

在收到請求時，真正的回應大小尚屬未知。由於我們優先考量即時應用程式的回應速度，Provisioned Throughput 會估算輸出 token 大小。如果初始估算超過可用的 Provisioned Throughput 配額上限，該請求會以隨用隨付方式處理；否則，會以 Provisioned Throughput 方式處理。這是透過將初始估算與您的 Provisioned Throughput 配額上限比較來完成的。

當回應產生且真正的輸出 token 大小已知後，實際用量與配額會透過將估算與實際用量的差額加回您可用的 Provisioned Throughput 配額金額來對帳。

### Provisioned Throughput 配額強制執行視窗

Agent Platform 在為 Gemini 模型強制執行 Provisioned Throughput 配額時，會套用動態視窗。這能為容易出現流量尖峰的流量提供最佳穩定性。Agent Platform 不使用固定視窗，而是依模型類型與您佈建的 GSU 數量，在彈性視窗內強制執行配額並自動調整。因此，在某些情況下，您可能會暫時體驗到每秒超過配額金額的優先流量。不過，在視窗期間內，您不得超過配額。這些期間以 Agent Platform 的內部時鐘時間為準，與提出請求的時間無關。

#### 配額強制執行視窗的運作方式

強制執行視窗決定了在受到節流之前，您可以在每秒上限之上超出（即「爆發」）多少。此視窗會自動套用。請注意，這些視窗可能會為了最佳化效能與可靠性而變更。

- **小型 GSU 配置**（3 個 GSU 或更少）：視窗範圍為 40 到 120 秒，讓較大的個別請求能不中斷地處理。

  舉例來說，如果您購買 1 GSU 的 `gemini-2.5-flash`，您平均每秒可獲得 2,690 tokens 的持續輸送量。您在任何 120 秒視窗內的總用量不得超過 322,800 tokens（每秒 2,690 tokens \* 120 秒）。因此，如果您送出的請求每秒使用 70,000 tokens，但 120 秒內的總用量仍低於 322,800 tokens，那麼每秒 70,000-token 的爆發仍計為 Provisioned Throughput，因為平均用量未超過每秒 2,690 tokens。
- **標準（中型）GSU 配置**（超過 3 個 GSU）：對於中型 GSU 部署（例如少於 50 個 GSU），視窗範圍為 5 秒到 30 秒。GSU 門檻與上下文視窗會依模型而異。

  舉例來說，如果您購買 25 GSU 的 `gemini-2.5-flash`，您平均每秒可獲得 67,250 tokens（每秒 2,690 tokens \* 25）的持續輸送量。您在任何 30 秒視窗內的總用量不得超過 2,017,500 tokens（每秒 67,250 tokens \* 30 秒）。因此，如果您送出的請求每秒使用 1,000,000 tokens，但 30 秒內的總用量仍在 2,017,500 tokens 以內，那麼每秒 1,000,000-token 的爆發仍計為 Provisioned Throughput，因為平均用量未超過每秒 67,250 tokens。
- **高精確度（大規模）GSU 配置**：對於大規模 GSU 部署（例如 50 個 GSU 或更多），視窗範圍為 1 到 5 秒，確保高頻請求在整個基礎架構中以最高精確度處理。

  舉例來說，如果您購買 250 GSU 的 `gemini-2.5-flash`，您平均每秒可獲得 672,500 tokens（每秒 2,690 tokens \* 250）的持續輸送量。您在任何 5 秒視窗內的總用量不得超過 3,362,500 tokens（每秒 672,500 tokens \* 5 秒）。因此，如果您送出的請求每秒使用 5,000,000 tokens，它就不會以 Provisioned Throughput 方式處理，因為 5,000,000 tokens 的總用量超過了 5 秒視窗內 3,362,500 token 的上限。另一方面，如果 5 秒視窗內的平均用量未超過每秒 672,500 tokens，每秒使用 1,000,000 tokens 的請求就可以用 Provisioned Throughput 方式處理。

## 控制超額部分或略過 Provisioned Throughput

當您超過購買的輸送量時，使用 API 控制超額部分，或逐請求略過 Provisioned Throughput。

請詳閱每個選項，判斷您必須怎麼做才能符合您的使用案例。

### 預設行為

如果請求超過剩餘的 Provisioned Throughput 配額，整個請求預設會以隨需請求方式處理，並以[隨用隨付費率](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)計費。發生這種情況時，該流量會在監控資訊主頁上顯示為 **spillover**。如要進一步瞭解如何監控 Provisioned Throughput 用量，請參閱[監控 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#dimensions)。

在您的 Provisioned Throughput 訂單啟用後，預設行為會自動生效。只要您在佈建的區域內使用訂單，就不需要變更程式碼即可開始使用訂單。

### 僅使用 Provisioned Throughput

如果您是為了避免隨需費用而管理成本，請僅使用 Provisioned Throughput。超過 Provisioned Throughput 訂單金額的請求會傳回[錯誤 `429`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt)。

將請求傳送至 API 時，請將 `X-Vertex-AI-LLM-Request-Type` HTTP 標頭設為 `dedicated`。

### 僅使用隨用隨付

這也稱為使用隨需模式。請求會略過 Provisioned Throughput 訂單，直接送往隨用隨付。這對實驗或開發中的應用程式可能很有用。

將請求傳送至 API 時，請將 `X-Vertex-AI-LLM-Request-Type` HTTP 標頭設為 `shared`。

### 範例

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(
        http_options=HttpOptions(
            api_version="v1",
            headers={
                # Options:
                # - "dedicated": Use Provisioned Throughput
                # - "shared": Use pay-as-you-go
                # https://cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput
                "X-Vertex-AI-LLM-Request-Type": "shared"
            },
        )
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="How does AI work?",
    )
    print(response.text)
    # Example response:
    # Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
    #
    # Here's a simplified overview:
    # ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"
    	"net/http"

    	"google.golang.org/genai"
    )

    // generateText shows how to generate text Provisioned Throughput.
    func generateText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{
    			APIVersion: "v1",
    			Headers: http.Header{
    				// Options:
    				// - "dedicated": Use Provisioned Throughput
    				// - "shared": Use pay-as-you-go
    				// https://cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput
    				"X-Vertex-AI-LLM-Request-Type": []string{"shared"},
    			},
    		},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-2.5-flash"
    	contents := genai.Text("How does AI work?")

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// Artificial Intelligence (AI) isn't magic, nor is it a single "thing." Instead, it's a broad field of computer science focused on creating machines that can perform tasks that typically require human intelligence.
    	// .....
    	// In Summary:
    	// ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function generateWithProvisionedThroughput(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
          headers: {
            // Options:
            // - "dedicated": Use Provisioned Throughput
            // - "shared": Use pay-as-you-go
            // https://cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput
            'X-Vertex-AI-LLM-Request-Type': 'shared',
          },
        },
      });

      const response = await client.models.generateContent({
        model: 'gemini-2.5-flash',
        contents: 'How does AI work?',
      });

      console.log(response.text);

      // Example response:
      //  Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
      //  Here's a simplified overview:
      //  ...

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import java.util.Map;

    public class ProvisionedThroughputWithTxt {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates content with Provisioned Throughput.
      public static String generateContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("us-central1")
                .vertexAI(true)
                .httpOptions(
                    HttpOptions.builder()
                        .apiVersion("v1")
                        .headers(
                            // Options:
                            // - "dedicated": Use Provisioned Throughput
                            // - "shared": Use pay-as-you-go
                            // https://cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput
                            Map.of("X-Vertex-AI-LLM-Request-Type", "shared"))
                        .build())
                .build()) {

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId, "How does AI work?", GenerateContentConfig.builder().build());

          System.out.println(response.text());
          // Example response:
          // At its core, **AI (Artificial Intelligence) works by enabling machines to learn,
          // reason, and make decisions in ways that simulate human intelligence.** Instead of being
          // explicitly programmed for every single task...
          return response.text();
        }
      }
    }

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Vertex-AI-LLM-Request-Type: dedicated" \ # Options: dedicated, shared
  $URL \
  -d '{"contents": [{"role": "user", "parts": [{"text": "Hello."}]}]}'
```

<br />

## 搭配 API 金鑰使用 Provisioned Throughput

如果您已為特定專案、Google 模型與區域購買 Provisioned Throughput，並想用它搭配 API 金鑰傳送請求，那麼您必須在請求中納入專案 ID、模型、位置與 API 金鑰作為參數。

如要瞭解如何建立繫結至服務帳戶的 Google Cloud API 金鑰，請參閱[取得 Google Cloud API 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt)。如要瞭解如何使用 API 金鑰將請求傳送至 Gemini API，請參閱 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt?usertype=apikey#make-first-request)。

舉例來說，以下範例示範如何在使用 Provisioned Throughput 的同時，以 API 金鑰提交請求：

### REST

```bash
curl \
-X POST \
-H "Content-Type: application/json" \
"https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent?key=YOUR_API_KEY" \
-d $'{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Explain how AI works in a few words"
        }
      ]
    }
  ]
}'

```

<br />

## 取得電子郵件通知

您可以使用 [Essential Contacts API](https://docs.cloud.google.com/resource-manager/docs/reference/essentialcontacts/rest.md.txt)，取得 Provisioned Throughput 訂單的電子郵件通知。啟用後，按一下 Provisioned Throughput Orders 頁面頂端的 **Notifications**。接著，在開啟的對話框中，按一下 **Essential contacts**，並依照畫面上的指示操作。

1.


   啟用 Essential Contacts API（如果尚未啟用）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是您建立的，您可能已透過 Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=essentialcontacts.googleapis.com&redirect=https://console.cloud.google.com)
2. 前往 Provisioned Throughput 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)
3. 按一下 **Notifications**。

4. 在 **Notifications** 對話框中，按一下 **Essential contacts**。

   Essential contacts 頁面隨即開啟。
5. 按一下 **Add contact**。

6. 在 **Add a contact** 對話框中，將聯絡人的電子郵件地址輸入 **Email** 與 **Confirm email** 欄位。

7. 選取 **Product updates**。

8. 按一下 **Save**。

聯絡人電子郵件地址會在以下 Provisioned Throughput 事件時收到通知：

| Event | When the contact is notified |
|---|---|
| Order submitted | 數分鐘內 |
| Order activated | 數分鐘內 |
| Order update submitted | 數分鐘內 |
| Order update activated | 數分鐘內 |
| 1 month, 3 month, or 1 year order expiration | 到期日前 2 週 |
| 1 week order expiration. | 到期日前 3 天 |
| 1 month, 3 month, or 1 year auto-renewal | 自動續訂日期前 2 週 |

## 監控 Provisioned Throughput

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

您可以使用一組在 `aiplatform.googleapis.com/PublisherModel` 資源類型上測量的指標，自行監控 Provisioned Throughput 用量。

Provisioned Throughput 流量監控是公開預覽功能。

#### 維度

您可以使用以下維度篩選指標：

| **Dimension** | **Values** |
|---|---|
| `type` | `input` `output` |
| `request_type` | **`dedicated`**：流量使用 Provisioned Throughput 處理。**`spillover`**：在您超過 Provisioned Throughput 配額後，流量以隨用隨付配額處理。請注意，如果已啟用[顯式快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#explicit-caching)，Gemini 2.0 模型的 Provisioned Throughput 不支援 `spillover` 指標，因為這些模型不支援顯式快取。在這種情況下，流量會顯示為 `shared`。**`shared`**：如果 Provisioned Throughput 已啟用，流量會使用共用 [HTTP 標頭](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#only-pay-as-you-go)，以隨用隨付配額處理。如果 Provisioned Throughput 未啟用，流量預設會以隨用隨付方式處理。 |

#### 路徑前置字串

指標的路徑前置字串為 `aiplatform.googleapis.com/publisher/online_serving`。

舉例來說，`/consumed_throughput` 指標的完整路徑為 `aiplatform.googleapis.com/publisher/online_serving/consumed_throughput`。

#### 指標

以下 Cloud Monitoring 指標可在 Gemini 模型的 `aiplatform.googleapis.com/PublisherModel` 資源上使用。使用 `dedicated` 請求類型來篩選 Provisioned Throughput 用量。

| Metric | Display name | Description |
|---|---|---|
| `/dedicated_gsu_limit` | **Limit (GSU)** | 以 GSU 為單位的專用上限。使用此指標瞭解您以 GSU 為單位的 Provisioned Throughput 配額上限。 |
| `/tokens` | **Tokens** | 輸入與輸出 token 數量分布。 |
| `/token_count` | **Token count** | 累計的輸入與輸出 token 數量。 |
| `/consumed_token_throughput` | **Token throughput** | 輸送量用量，以 token 計入消耗率，並納入配額對帳。請參閱 [Provisioned Throughput 配額檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-checking)。使用此指標瞭解您的 Provisioned Throughput 配額是如何被使用的。 |
| `/dedicated_token_limit` | **Limit (tokens per second)** | 以每秒 tokens 為單位的專用上限。使用此指標瞭解您以 token 為基礎之模型的 Provisioned Throughput 配額上限。 |
| `/characters` | **Characters** | 輸入與輸出字元數量分布。 |
| `/character_count` | **Character count** | 累計的輸入與輸出字元數量。 |
| `/consumed_throughput` | **Character throughput** | 輸送量用量，以字元計入消耗率，並納入配額對帳 [Provisioned Throughput 配額檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-checking)。使用此指標瞭解您的 Provisioned Throughput 配額是如何被使用的。對於以 token 為基礎的模型，此指標等同於以 tokens 計的已消耗輸送量乘以 4。 |
| `/dedicated_character_limit` | **Limit (characters per second)** | 以每秒字元數為單位的專用上限。使用此指標瞭解您以字元為基礎之模型的 Provisioned Throughput 配額上限。 |
| `/model_invocation_count` | **Model invocation count** | 模型叫用（預測請求）的次數。 |
| `/model_invocation_latencies` | **Model invocation latencies** | 模型叫用延遲（預測延遲）。 |
| `/first_token_latencies` | **First token latencies** | 從收到請求到傳回第一個 token 的時間。 |

Anthropic 模型也有 Provisioned Throughput 的篩選條件，但僅適用於 `tokens` 與 `token_count`。

### 資訊主頁

Provisioned Throughput 的預設監控資訊主頁提供[指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#metrics)，讓您更瞭解用量與 Provisioned Throughput 利用率。如要存取資訊主頁，請執行以下操作：

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput** 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)

   <br />

2. 如要查看各模型在您所有訂單中的 Provisioned Throughput 利用率，請選取 **Utilization summary** 分頁。

   在 **Provisioned Throughput utilization by model** 表格中，您可以查看所選時間範圍的以下資訊：
   - 您擁有的 GSU 總數。

   - 以 GSU 計的輸送量用量峰值。

   - 平均 GSU 利用率。

   - 您達到 Provisioned Throughput 上限的次數。

3. 從 **Provisioned Throughput utilization by model** 表格中選取一個模型，查看該所選模型的更多專屬指標。

### 詳細指標

詳細指標是從逐請求推論記錄計算 Provisioned Throughput 資訊主頁，而非一分鐘彙總指標。它們以秒級解析度顯示流量，讓您能看見一分鐘平均值所掩蓋的爆發，以及流量溢出的個別秒數。

詳細指標會在標準圖表旁新增以下圖表：輸送量、快取命中率與快取 token 用量。

如要開啟詳細指標，請參閱[在主控台中啟用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-console)。記錄值區升級完成後，從 **Utilization summary** 分頁開啟一筆訂單或一個模型，即可查看詳細圖表。如要以 SQL 查詢相同資料，例如依專案劃分的消耗率、每分鐘溢出或快取命中率，請參閱[使用 Observability Analytics 查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#observability-analytics)。

> [!NOTE]
> **注意：** 開啟詳細指標會為整個專案開啟推論請求中繼資料記錄：涵蓋每個 Gemini 與 Claude 模型，包括 Provisioned Throughput 以及記錄功能支援的每個隨用隨付選項。

![Detailed metrics on a Provisioned Throughput details page](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/provisioned-throughput/images/pt_detailed_metrics.png) 在 Provisioned Throughput 詳細資料頁面上選取詳細指標，顯示過去一天的資料。Provisioned Throughput Utilization 顯示每秒輸送量，分為 dedicated 與 spillover，並對照上限（每秒 tokens）。Request Rate 顯示每秒請求數，分為 dedicated 與 spillover。 ![Cached Token Hit Rate chart with detailed metrics selected](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/provisioned-throughput/images/pt_cached_token_hit_rate.png) 選取詳細指標後的 Cached Token Hit Rate 圖表，顯示七天的資料。它顯示從快取提供的輸入 tokens 百分比，標示為 cached token use。

### 如何解讀監控資訊主頁

Provisioned Throughput 會在請求提出時，以毫秒級即時[檢查可用配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-checking)，但會將這些資料與以 Agent Platform 內部時鐘時間為準的滾動式[配額強制執行期間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-enforcement-period)比較。此比較與提出請求的時間無關。監控資訊主頁會在配額對帳完成後回報用量指標。不過，這些指標會依所選時間範圍，彙總為資訊主頁對齊期間的平均值。監控資訊主頁支援的最低粒度為分鐘級。如要查看秒級流量，請開啟[詳細指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#detailed-metrics)。此外，監控資訊主頁的時鐘時間與 Agent Platform 不同。

這些時間差異偶爾可能導致監控資訊主頁中的資料與即時效能之間出現落差。落差可能源於以下任一原因：

- 配額是即時強制執行的，但監控圖表會依監控資訊主頁中指定的時間範圍，將資料彙總為 1 分鐘或更高的平均資訊主頁對齊期間。

- Agent Platform 與監控資訊主頁運行在不同的系統時鐘上。

- 在一秒的期間內，如果流量爆發依[強制執行視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-enforcement-period)超過您的 Provisioned Throughput 配額，整個請求會以溢出流量處理。不過，當該秒的監控資料在 1 分鐘對齊期間內取平均時，整體 Provisioned Throughput 利用率可能看起來偏低，因為整個對齊期間的平均利用率可能未超過 100%。如果您看到溢出流量，即表示在提出那些特定請求時的配額強制執行期間內，您的 Provisioned Throughput 配額已被充分利用。這與監控資訊主頁上顯示的平均利用率無關。

#### 監控資料可能出現落差的範例

此範例說明視窗未對齊所造成的部分落差。圖 1 代表特定時間段內的輸送量用量。在此圖中：

- 藍色長條代表獲准為 Provisioned Throughput 的流量。

- 橙色長條代表使用量超出 GSU 上限、並以溢出方式處理的流量。

![Throughput usage over time periods](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/provisioned-throughput/images/quota_usage.png) **圖 1。** 不同時段的輸送量用量

根據輸送量用量，圖 2 代表因視窗未對齊而可能出現的視覺落差。在此圖中：

- 藍線代表 Provisioned Throughput 流量。

- 橙線代表溢出流量。

![Possible discrepancies in monitoring data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/provisioned-throughput/images/monitoring_timeframes.png) **圖 2。** 監控資訊主頁中可能出現的視覺落差

在這種情況下，監控資料可能在某個監控彙總時間範圍內顯示 Provisioned Throughput 用量且無溢出，同時在另一個監控彙總時間範圍內觀察到 Provisioned Throughput 用量低於 GSU 上限卻伴隨溢出。

#### 疑難排解監控資訊主頁

您可以執行以下步驟，疑難排解資訊主頁中意外的溢出或 429 錯誤：

1. **放大檢視**：將資訊主頁時間範圍設為 12 小時或更短，以提供 1 分鐘的最精細對齊期間。較大的時間範圍會平滑掉造成節流的尖峰，並提高對齊期間平均值。

2. **檢查總流量**：您專屬模型的資訊主頁會將 dedicated 與 spillover 流量顯示為兩條獨立的線，這可能導致錯誤結論，認為 Provisioned Throughput 配額未被充分利用、過早溢出。如果您的流量超過可用配額，整個請求會以溢出方式處理。另一個有用的視覺化方式是，使用 Metrics Explorer 在資訊主頁中新增查詢，並納入特定模型與區域的 token 輸送量。不要納入任何額外的彙總或篩選條件，即可查看所有流量類型（dedicated、spillover 與 shared）的總流量。

### 監控 Genmedia 模型

Veo 模型無法使用 Provisioned Throughput 監控。

### 警示

啟用警示後，設定預設警示以協助您管理流量用量。

#### 啟用警示

如要在資訊主頁中啟用警示，請執行以下操作：

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput** 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)

   <br />

2. 如要查看各模型在您所有訂單中的 Provisioned Throughput 利用率，請選取 **Utilization summary** 分頁。

3. 選取 **Recommended alerts**，以下警示隨即顯示：

   - `Provisioned Throughput Usage Reached Limit`
   - `Provisioned Throughput Utilization Exceeded 80%`
   - `Provisioned Throughput Utilization Exceeded 90%`
4. 勾選有助於您管理流量的警示。

#### 查看更多警示詳細資料

如要查看警示的更多資訊，請執行以下操作：

1. 前往 **Integrations** 頁面。

   [前往 Integrations](https://console.cloud.google.com/monitoring/integrations)

   <br />

2. 在 **Filter** 欄位中輸入 *Agent Platform*，然後按下 **Enter**。**Google Agent Platform** 隨即顯示。

3. 如要查看更多資訊，請按一下 **View details**。**Google Agent Platform details** 窗格隨即顯示。

4. 選取 **Alerts** 分頁，您就可以選取 **Alert Policy** 範本。

## 後續步驟

- 疑難排解[錯誤碼 `429`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt#troubleshoot-provisioned-through)。
