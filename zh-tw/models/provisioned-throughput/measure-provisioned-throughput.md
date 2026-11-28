---
title: "測量 Provisioned Throughput"
original_title: "Measure Provisioned Throughput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput"
lastmod: "2026-11-24T17:58:53+00:00"
---

本節說明生成式 AI 規模單位（GSU）與
消耗率的概念。Provisioned Throughput 是使用
生成式 AI 規模單位（GSU）與消耗率來計算與定價的。

## GSU 與消耗率

*生成式 AI 規模單位（GSU）*是衡量您的提示詞
與回應吞吐量的單位。這個數量指定要為模型佈建多少吞吐量
。

*消耗率*是一個比率，可將輸入與輸出單位（例如
tokens、字元或圖片）分別轉換為每秒輸入 tokens、每秒輸入字元
或每秒輸入圖片。這個比率代表
吞吐量，用於在各模型之間產生標準單位。

不同模型使用的吞吐量多寡不同。如要瞭解
每個模型的 GSU 最低購買量與增量資訊，請參閱本文件中的[受支援模型
與消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models)。

下列方程式示範吞吐量的計算方式：

    inputs_per_query = inputs_across_modalities_converted_using_burndown_rates
    outputs_per_query = outputs_across_modalities_converted_using_burndown_rates

    throughput_per_second = (inputs_per_query + outputs_per_query) * queries_per_second

計算出的每秒吞吐量，決定您的使用情境需要多少 GSU
。

## 重要考量

為協助您規劃 Provisioned Throughput 需求，請檢視
下列重要考量：

- **請求會優先處理。**

  Provisioned Throughput 客戶的請求會優先處理並先獲得服務，
  之後才處理隨需請求。
- **吞吐量不會累積。**

  未使用的吞吐量不會累積，也不會結轉至下一個
  月。
- **Provisioned Throughput 以每秒 tokens、每秒字元或每秒圖片為測量單位。**

  Provisioned Throughput 並非僅以每分鐘查詢數
  （QPM）測量。它是依據您使用情境的查詢大小、回應
  大小與 QPM 來測量。
- **Provisioned Throughput 專屬於特定專案、區域、模型與版本。**

  Provisioned Throughput 會指派給特定的
  專案-區域-模型-版本組合。從不同
  區域呼叫的相同模型，不會計入您的 Provisioned Throughput
  配額，也不會優先於隨需請求處理。

### 上下文快取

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

Provisioned Throughput 支援
[隱含快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#implicit-caching)
與[明確快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#explicit-caching)。
如要瞭解受支援模型與限制的資訊，請參閱[上下文
快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)。

隱含快取預設在所有 Google Cloud 專案中啟用。隱含
快取可在快取命中時降低成本與延遲。快取
tokens 在快取命中時，會以相對於標準輸入 tokens 的[折扣](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
計費。
明確快取提供更多控制，並確保在參照明確快取時享有折扣。如要瞭解如何為明確快取建立上下文快取，
請參閱[建立上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)。
如要查看各模型的折扣，請參閱
[上下文快取總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)。
對於 Provisioned Throughput，折扣是透過
降低消耗率來套用。

舉例來說，Gemini 2.5 Pro 對輸入
文字 tokens 與快取 tokens 的消耗率如下：

- 1 個輸入文字 token = 1 token

- 1 個輸入快取文字 token = 0.1 tokens

將 1,000 個輸入 tokens 傳送至此模型，會使您的
Provisioned Throughput 每秒消耗 1,000 個輸入 tokens。不過，
如果您將 1,000 個快取 tokens 傳送至 Gemini 2.5 Pro，則會使您的
Provisioned Throughput 每秒消耗 100 tokens。

請注意，這可能導致類似查詢在 tokens
未快取且未套用快取折扣時，吞吐量較高。

如要查看 Provisioned Throughput 中受支援模型的消耗率，
請參閱[受支援模型與消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。

## 瞭解 Gemini Live API 的消耗

**Request access:** The model `gemini-live-2.5-flash` is in private GA. For information about access to this release, see the [access request page](https://docs.google.com/forms/d/e/1FAIpQLScxBeD4UJ8GbUfX4SXjj5a1XJ1K7Urwvb0iSGdGccNcFRBrpQ/viewform).

Provisioned Throughput 支援 Gemini 3.8 Live 與
搭配 Gemini Live API 的 Gemini 2.5 Flash。如要瞭解如何計算
使用 Gemini Live API 時的消耗，請參閱
[Gemini Live API 的 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/live-api.md.txt)
（以及 Gemini 3.8 Live 的[估算 GSU 需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/live-api.md.txt#estimating-gsu-requirements)
）。

## 估算 Provisioned Throughput 需求的範例

如要估算您的 Provisioned Throughput 需求，請使用
[Google Cloud 控制台中的估算工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#estimate-provisioned-throughput)。
下列範例說明估算您模型所需
Provisioned Throughput 數量的流程。估算計算中不考慮區域
。

下表提供 Gemini 3.8 Flash 的消耗率，
您可以據此跟著範例操作。

| **模型** | **每個 GSU 的吞吐量** | **單位** | **GSU 最低購買增量** | **消耗率** |
|---|---|---|---|---|
| Gemini 3.8 Flash | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 5 tokens |

1. **收集您的需求。** 在此範例中，您的需求是驗證
   您能否支援每秒 10 次查詢（QPS），查詢的
   輸入為 1,000 個文字 tokens 與 500 個音訊 tokens，並使用 `gemini-3.8-flash` 接收
   300 個文字回應 tokens 的輸出。

   如要計算您特定使用情境的吞吐量，請使用您所選模型的[消耗
   率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models#google-models)
   。
2. **計算您的吞吐量。** 將您的輸入乘以消耗率，得出
   輸入 tokens 總計：

   $\text{1,000} \times (\text{1 token per input text token}) + \text{500}
   \times (\text{1 token per input audio token}) = \text{1,500}$ 經消耗率調整的
   每查詢輸入 tokens。

   將您的輸出乘以消耗率，得出輸出
   tokens 總計：

   $\text{300} \times (\text{5 tokens per output text response token}) =
   \text{1,500}$ 經消耗率調整的每查詢輸出 tokens。

   將您的總計相加：

   $\text{1,500 burndown adjusted input tokens} + \text{1,500 burndown adjusted
   output tokens} = \text{3,000}$ 每查詢 tokens 總計。

   將 tokens 總數乘以 QPS，得出每秒
   總吞吐量：

   $\text{3,000 total tokens per query} \times \text{10 QPS} = \text{30,000}$
   每秒 tokens 總計。
3. **計算您所需的 GSU。** GSU 為每秒 tokens 總計
   除以消耗率表中每個 GSU 的每秒吞吐量：

   $\text{30,000 total tokens per second} \div \text{675 per-second throughput
   per GSU} = \text{44.44}$ GSUs。

   `gemini-3.8-flash` 的 GSU 最低購買增量為 **1**，因此
   您需要 **45 GSUs** 才能確保工作負載無虞。

## 後續步驟

- [購買 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt)。
