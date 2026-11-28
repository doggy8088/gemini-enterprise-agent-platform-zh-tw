---
title: "配額"
original_title: "Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas"
lastmod: "2026-11-24T22:41:45+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 如何管理 Anthropic Claude 模型的配額。

## 總覽

Agent Platform 上的 Anthropic Claude 模型使用下列其中一種配額系統：

- **[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)**（2026 年 5 月 26 日之後推出的模型所使用的全球與多區域端點）：
  - **Claude Fable 5 及更新版本**（`anthropic-claude-fable`，快速模式則為 `anthropic-claude-fable-fast`）
  - **Claude Opus 4.8 及更新版本**（`anthropic-claude-opus`）
  - **Claude Sonnet 5 及更新版本**（`anthropic-claude-sonnet`）
  - **Claude Haiku 5.5 及更新版本**（`anthropic-claude-haiku`）
- **[個別模型配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#per-model-quotas)**（2026 年 5 月 26 日之前推出的模型，以及任何直接區域端點）：
  - **Claude Opus 4.7、4.6 與 4.5**：`claude-opus-4-7`、`claude-opus-4-6`、`claude-opus-4-5`
  - **Claude Sonnet 4.6**：`claude-sonnet-4-6`
  - **Claude Haiku 4.5**：`claude-haiku-4-5`

## 共用系列配額

2026 年 5 月 26 日之後推出的 Anthropic Claude 模型的全球與多區域端點，使用共用模型系列配額。在指定位置，單一配額上限由**模型系列中的所有模型版本**共用。

舉例來說，如果您透過全球端點呼叫 Google Cloud 上的 Anthropic's Claude Opus 4.8，那麼無論您呼叫的是哪個特定的 Opus 版本，所有請求、輸入 tokens 與輸出 tokens 都會計入全球端點的同一個 `anthropic-claude-opus` 配額 bucket。

全球端點與每個多區域端點的配額是各自獨立的 bucket。全球端點上的用量不會消耗多區域端點的配額，同樣地，多區域端點上的用量也不會消耗全球端點的配額。

下列各節說明全球端點與多區域端點的共用系列配額如何運作。

### 全球端點

下表說明全球端點的指標：

| 指標 | 配額維度 |
|---|---|
| `global_online_prediction_requests_per_base_model` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `global_online_prediction_input_tokens_per_minute_per_base_model` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| `global_online_prediction_output_tokens_per_minute_per_base_model` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |

### 多區域端點

下表說明多區域端點（例如 `us` 與 `eu`）的指標：

| 指標 | 配額維度 |
|---|---|
| ` LOCATION_multi_region_online_prediction_requests_per_base_model ` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| ` LOCATION_multi_region_online_prediction_input_tokens_per_minute_per_base_model ` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |
| ` LOCATION_multi_region_online_prediction_output_tokens_per_minute_per_base_model ` | `base_model`：- `anthropic-claude-opus` - `anthropic-claude-sonnet` - `anthropic-claude-haiku` - `anthropic-claude-fable` - `anthropic-claude-fable-fast` |

## 對應用程式的影響

- **為系列新增版本不需要提出新的配額申請。** 當模型系列的新版本（例如未來的 Sonnet 版本）在公開端點上推出時，它會共用現有的模型系列配額 bucket。您不需要另外申請提高配額即可使用新版本。

- **混用版本會消耗同一個配額 bucket。** 分散在同一模型系列多個版本的流量，會從同一個共用配額中扣除。請以系列層級（而非版本層級）規劃容量。

- **快速模式使用獨立的配額 bucket。** 在全球與多區域端點上，對共用系列模型發出 `"speed": "fast"` 的請求，會從專屬的 `*-fast` 配額 bucket（例如 `anthropic-claude-fable-fast`）扣除。這個 bucket 與標準速度的系列配額相互隔離；請參閱 [快速模式配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#quotas)。

## 查看與管理配額

如要查看目前的用量上限或申請提高配額，請前往 Google Cloud 控制台的 [配額與系統上限](https://console.cloud.google.com/iam-admin/quotas) 頁面。

如要篩選配額，請使用 `base_model` 的**模型系列**值，例如 `anthropic-claude-opus`。

## 個別模型配額

2026 年 5 月 26 日之前推出的 Anthropic Claude 模型，其配額依所使用的端點類型而定：區域、多區域或全球。配額以每分鐘查詢次數（QPM）與每分鐘 tokens 數（TPM）表示。TPM 包含輸入與輸出 tokens。

為了維持整體服務效能與合理使用，最大配額可能因帳戶而異，在某些情況下，存取可能會受到限制。您可以在 Google Cloud 控制台的 [Quotas \& Systems Limits](https://console.cloud.google.com/quotas) 頁面上查看專案的配額。您還必須具備下列配額：

- **每分鐘查詢次數（QPM）：**

  - 區域端點：`online_prediction_requests_per_base_model`
  - 全球端點：`global_online_prediction_requests_per_base_model`
  - 美國多區域端點：`us_multi_region_online_prediction_requests_per_base_model`
  - 歐盟多區域端點：`eu_multi_region_online_prediction_requests_per_base_model`
- **每分鐘 tokens 數（TPM）：**

  - 有些模型將輸入與輸出 tokens 合併計算：
    - 區域：`online_prediction_tokens_per_minute_per_base_model`
    - 全球：`global_online_prediction_tokens_per_minute_per_base_model`
  - 其他模型則分別計算輸入與輸出 tokens：
    - **輸入 TPM：**
      - 區域：`online_prediction_input_tokens_per_minute_per_base_model`
      - 全球：`global_online_prediction_input_tokens_per_minute_per_base_model`
      - 美國多區域：`us_multi_region_online_prediction_input_tokens_per_minute_per_base_model`
      - 歐盟多區域：`eu_multi_region_online_prediction_input_tokens_per_minute_per_base_model`
    - **輸出 TPM：**
      - 區域：`online_prediction_output_tokens_per_minute_per_base_model`
      - 全球：`global_online_prediction_output_tokens_per_minute_per_base_model`
      - 美國多區域：`us_multi_region_online_prediction_output_tokens_per_minute_per_base_model`
      - 歐盟多區域：`eu_multi_region_online_prediction_output_tokens_per_minute_per_base_model`

  如要查看哪些模型分別計算輸入與輸出 tokens，請參閱 [依模型與區域劃分的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas#quotas)。

### 輸入 tokens

> [!NOTE]
> **注意：** 由於 Anthropic Claude 模型的 token 估算與退款系統較為複雜，Google Cloud 控制台 [Quota](https://console.cloud.google.com/quotas) 頁面上回報的 token 用量可能不準確。如需準確的 token 用量與計費資訊，請使用下列其中一種方法：
>
> - [token counting API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens)。
> - Agent Platform 在 [Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer) 中的 `token_count` 指標。

下列清單定義了可能計入輸入 TPM 配額的輸入 tokens。每個模型計算的輸入 tokens 可能不同。如要查看某個模型計算哪些輸入 tokens，請參閱 [依模型與區域劃分的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#quotas)。

- **輸入 tokens** 包含所有輸入 tokens，包括快取讀取與快取寫入 tokens。
- **未快取的輸入 tokens** 僅包含未從快取讀取的輸入 tokens（快取讀取 tokens）。
- **快取寫入 tokens** 包含用於建立或更新快取的 tokens。

### 依模型與區域劃分的配額

下表顯示每個模型在每個區域的預設配額與支援的上下文長度。

> [!IMPORTANT]
> **重要：** 所有可用的 Anthropic 模型，其機器學習（ML）處理都是在美國境內進行（當請求傳送至美國的區域 API 時），或在歐盟境內進行（當請求傳送至歐洲的區域 API 時）。

| 模型 | 區域 | 配額 | 上下文長度 |
|---|---|---|---|
| Anthropic's Claude Sonnet 5.5 on Google Cloud | `us (US multi-region)` | - QPM：1,250 - 輸入 TPM：12,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,250,000 | 1,000,000 |
| Anthropic's Claude Sonnet 5.5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,250 - 輸入 TPM：12,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,250,000 | 1,000,000 |
| Anthropic's Claude Sonnet 5.5 on Google Cloud | `global endpoint` | - QPM：2,500 - 輸入 TPM：25,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,500,000 | 1,000,000 |
| Anthropic's Claude Fable 5.2 on Google Cloud | `us (US multi-region)` | - QPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） - TPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） | 1,000,000 |
| Anthropic's Claude Fable 5.2 on Google Cloud | `eu (Europe multi-region)` | - QPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） - TPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） | 1,000,000 |
| Anthropic's Claude Fable 5.2 on Google Cloud | `global (global endpoint)` | - QPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） - TPM：於模型啟用時授予（[共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas)） | 1,000,000 |
| Anthropic's Claude Fable 5.1 on Google Cloud | `us (US multi-region)` |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud | `eu (Europe multi-region)` |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud | `global endpoint` |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud | `us (US multi-region)` | - QPM：1,250 - 輸入 TPM：12,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,250,000 | 1,000,000 |
| Anthropic's Claude Sonnet 5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,250 - 輸入 TPM：12,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,250,000 | 1,000,000 |
| Anthropic's Claude Sonnet 5 on Google Cloud | `global endpoint` | - QPM：2,500 - 輸入 TPM：25,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,500,000 | 1,000,000 |
| Anthropic's Claude Opus 5.5 on Google Cloud | `us (US multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 5.5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 5.5 on Google Cloud | `global endpoint` | - QPM：2,000 - 輸入 TPM：20,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,000,000 | 1,000,000 |
| Anthropic's Claude Opus 5 on Google Cloud | `us (US multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 5 on Google Cloud | `global endpoint` | - QPM：2,000 - 輸入 TPM：20,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,000,000 | 1,000,000 |
| Anthropic's Claude Fable 5 on Google Cloud | `us (US multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Fable 5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Fable 5 on Google Cloud | `global endpoint` | - QPM：2,000 - 輸入 TPM：20,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,000,000 | 1,000,000 |
| Anthropic's Claude Opus 4.8 on Google Cloud | `us (US multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 4.8 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,000 - 輸入 TPM：10,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,000,000 | 1,000,000 |
| Anthropic's Claude Opus 4.8 on Google Cloud | `global endpoint` | - QPM：2,000 - 輸入 TPM：20,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：2,000,000 | 1,000,000 |
| Anthropic's Claude Opus 4.7 on Google Cloud | `us (US multi-region)` | - QPM：400 - 輸入 TPM：4,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：400,000 | 1,000,000 |
| Anthropic's Claude Opus 4.7 on Google Cloud | `eu (Europe multi-region)` | - QPM：400 - 輸入 TPM：4,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：400,000 | 1,000,000 |
| Anthropic's Claude Opus 4.7 on Google Cloud | `global endpoint` | - QPM：800 - 輸入 TPM：8,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：800,000 | 1,000,000 |
| Anthropic's Claude Opus 4.6 on Google Cloud | `us-east5` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 1,000,000 |
| Anthropic's Claude Opus 4.6 on Google Cloud | `europe-west1` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 1,000,000 |
| Anthropic's Claude Opus 4.6 on Google Cloud | `asia-southeast1` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 1,000,000 |
| Anthropic's Claude Opus 4.6 on Google Cloud | `global endpoint` | - QPM：400 - 輸入 TPM：4,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：400,000 | 1,000,000 |
| Anthropic's Claude Sonnet 4.6 on Google Cloud | `us-east5` | - QPM：1500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 |
| Anthropic's Claude Sonnet 4.6 on Google Cloud | `europe-west1` | - QPM：1800 - 輸入 TPM：1,800,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：180,000 | 1,000,000 |
| Anthropic's Claude Sonnet 4.6 on Google Cloud | `asia-southeast1` | - QPM：1500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 |
| Anthropic's Claude Sonnet 4.6 on Google Cloud | `global endpoint` | - QPM：1500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 |
| Anthropic's Claude Opus 4.5 on Google Cloud | `us-east5` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 200,000 |
| Anthropic's Claude Opus 4.5 on Google Cloud | `europe-west1` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 200,000 |
| Anthropic's Claude Opus 4.5 on Google Cloud | `asia-southeast1` | - QPM：200 - 輸入 TPM：2,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：200,000 | 200,000 |
| Anthropic's Claude Opus 4.5 on Google Cloud | `global endpoint` | - QPM：400 - 輸入 TPM：4,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：400,000 | 200,000 |
| Anthropic's Claude Sonnet 4.5 on Google Cloud | `us-east5` | - QPM：1,500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 (beta), 200,000 (GA) |
| Anthropic's Claude Sonnet 4.5 on Google Cloud | `europe-west1` | - QPM：1,800 - 輸入 TPM：1,800,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：180,000 | 1,000,000 (beta), 200,000 (GA) |
| Anthropic's Claude Sonnet 4.5 on Google Cloud | `asia-southeast1` | - QPM：1,500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 (beta), 200,000 (GA) |
| Anthropic's Claude Sonnet 4.5 on Google Cloud | `global endpoint` | - QPM：1,500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 1,000,000 (beta), 200,000 (GA) |
| Claude 3.7 Sonnet on Google Cloud | `us-east5` | - QPM：55 - TPM：500,000 （[未快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) 輸入與輸出） | 200,000 |
| Claude 3.7 Sonnet on Google Cloud | `europe-west1` | - QPM：40 - TPM：300,000 （[未快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) 輸入與輸出） | 200,000 |
| Claude 3.7 Sonnet on Google Cloud | `global endpoint` | - QPM：35 - TPM：300,000 （[未快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) 輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet v2 on Google Cloud | `us-east5` | - QPM：90 - TPM：540,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet v2 on Google Cloud | `europe-west1` | - QPM：55 - TPM：330,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet v2 on Google Cloud | `global endpoint` | - QPM：25 - TPM：140,000 （輸入與輸出） | 200,000 |
| Anthropic's Claude Haiku 5.5 on Google Cloud | `us (US multi-region)` | - QPM：1,500 - 輸入 TPM：15,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,500,000 | 1,000,000 |
| Anthropic's Claude Haiku 5.5 on Google Cloud | `eu (Europe multi-region)` | - QPM：1,500 - 輸入 TPM：15,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：1,500,000 | 1,000,000 |
| Anthropic's Claude Haiku 5.5 on Google Cloud | `global endpoint` | - QPM：3,000 - 輸入 TPM：30,000,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：3,000,000 | 1,000,000 |
| Anthropic's Claude Haiku 4.5 on Google Cloud | `us-east5` | - QPM：1,500 - 輸入 TPM：1,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：150,000 | 200,000 |
| Anthropic's Claude Haiku 4.5 on Google Cloud | `europe-west1` | - QPM：1,800 - 輸入 TPM：1,800,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：180,000 | 200,000 |
| Anthropic's Claude Haiku 4.5 on Google Cloud | `global endpoint` | - QPM：2,500 - 輸入 TPM：2,500,000 [未快取與快取寫入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#input) - 輸出 TPM：250,000 | 200,000 |
| Claude 3.5 Haiku on Google Cloud | `us-east5` | - QPM：80 - TPM：350,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Haiku on Google Cloud | `europe-west1` | - QPM：90 - TPM：400,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet on Google Cloud | `us-east5` | - QPM：80 - TPM：350,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet on Google Cloud | `europe-west1` | - QPM：130 - TPM：600,000 （輸入與輸出） | 200,000 |
| Claude 3.5 Sonnet on Google Cloud | `asia-southeast1` | - QPM：35 - TPM：150,000 （輸入與輸出） | 200,000 |
| Claude 3 Opus on Google Cloud | `us-east5` | - QPM：20 - TPM：105,000 （輸入與輸出） | 200,000 |
| Claude 3 Haiku on Google Cloud | `us-east5` | - QPM：245 - TPM：600,000 （輸入與輸出） | 200,000 |
| Claude 3 Haiku on Google Cloud | `europe-west1` | - QPM：75 - TPM：181,000 （輸入與輸出） | 200,000 |
| Claude 3 Haiku on Google Cloud | `asia-southeast1` | - QPM：70 - TPM：174,000 （輸入與輸出） | 200,000 |

如果您想提高 Agent Platform 的任何配額，可以使用 Google Cloud 控制台申請提高配額。如需瞭解配額的更多資訊，請參閱 [Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。
