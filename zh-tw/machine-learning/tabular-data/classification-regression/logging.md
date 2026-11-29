---
title: "記錄檔"
original_title: "Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明如何使用 Cloud Logging 查看 Gemini Enterprise Agent Platform 模型的詳細資訊。使用 Logging，您可以看到：

- 最終模型的超參數，以鍵值組的形式呈現。
- 模型訓練與調校期間使用的超參數與物件值，以及一個目標值。

根據預設，記錄會在 30 天後刪除。

本文件涵蓋下列主題：

1. [查看訓練記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#training-logs)。
2. [記錄欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#log-fields)。

> [!NOTE]
> **注意：**模型架構記錄是 Cloud Logging 服務的一部分。如需 Cloud Logging 的一般資訊，請參閱 [Cloud Logging](https://docs.cloud.google.com/logging/docs.md.txt) 文件。

## 開始之前

如要查看模型的超參數記錄，您必須先[訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model.md.txt)。

如要執行這項工作，您必須具備下列[權限](https://docs.cloud.google.com/iam/docs/overview.md.txt#permissions)：

- 專案上的 `logging.logServiceIndexes.list`
- 專案上的 `logging.logServices.list`

## 查看訓練記錄

您可以使用 Google Cloud 控制台，存取最終模型的超參數記錄，以及調校試驗的超參數記錄。

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform「模型」頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 在「區域」下拉式選單中，選取模型所在的區域。

3. 從模型清單中選取您的模型。

4. 選取模型的版本編號。

5. 開啟「版本詳細資料」分頁。

6. 如要查看最終模型的超參數記錄，請前往「模型超參數」列並按一下「模型」。

   1. 只有一個記錄項目。如下所示展開承載內容。詳情請參閱[記錄欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#log-fields)。

      ![已展開的模型記錄](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/images/model-logs-expanded.png)
7. 如要查看調校試驗的超參數記錄，請前往「模型超參數」列並按一下「試驗」。

   1. 每個調校試驗各有一個項目。如下所示展開承載內容。詳情請參閱[記錄欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#log-fields)。

      ![已展開的試驗記錄](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/images/trials-logs-expanded.png)

## 記錄欄位

活動記錄的結構如 [LogEntry](https://docs.cloud.google.com/logging/docs/exported_logs#the_logentry_type) 類型文件所述。

Gemini Enterprise Agent Platform 模型記錄包含下列欄位（以及其他欄位）：

- `labels`：`log_type` 欄位設為 `automl_tables`。
- `jsonPayload`：記錄項目的具體詳細資訊，以 JSON 物件格式提供。詳情請參閱[最終模型超參數記錄的承載內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#final-payload)或[調校試驗超參數記錄的承載內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#trial-payload)。
- `timestamp`：建立模型或執行試驗的日期與時間。

### 最終模型超參數記錄的承載內容

最終模型超參數記錄的 `jsonPayload` 欄位包含一個 `modelParameters` 欄位。此欄位針對每個對最終集成模型有所貢獻的模型各有一筆記錄。每筆記錄都有一個 `hyperparameters` 欄位，其內容取決於模型類型。詳情請參閱[超參數清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#hps)。

### 調校試驗超參數記錄的承載內容

調校試驗超參數記錄的 `jsonPayload` 欄位包含下列欄位：

| 欄位 | 類型 | 說明 |
|---|---|---|
| `modelStructure` | JSON | Agent Platform 模型結構的說明。此欄位包含一個 `modelParameters` 欄位。`modelParameters` 欄位有一個 `hyperparameters` 欄位，其內容取決於模型類型。詳情請參閱[超參數清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging.md.txt#hps)。 |
| `trainingObjectivePoint` | JSON | 用於模型訓練的最佳化目標。此項目包含時間戳記，以及記錄項目建立當時的目標值。 |

### 超參數清單

記錄中提供的超參數資料會因模型類型而異。以下各節說明每種模型類型的超參數。

#### 梯度提升決策樹模型

- 樹狀結構 L1 正則化
- 樹狀結構 L2 正則化
- 樹狀結構最大深度
- 模型類型：`GBDT`
- 樹木數量
- 樹狀結構複雜度

#### 前饋神經網路模型

- Dropout 比率
- 啟用 batchNorm（`True` 或 `False`）
- 啟用 embedding L1（`True` 或 `False`）
- 啟用 embedding L2（`True` 或 `False`）
- 啟用 L1（`True` 或 `False`）
- 啟用 L2（`True` 或 `False`）
- 啟用 layerNorm（`True` 或 `False`）
- 啟用數值 embedding（`True` 或 `False`）
- 隱藏層大小
- 模型類型：`nn`
- 正規化數值資料欄（`True` 或 `False`）
- 交叉層數量
- 隱藏層數量
- 跳接類型（`dense`、`disable`、`concat` 或 `slice_or_padding`）

## 後續步驟

一旦您準備好使用分類或迴歸模型進行推論，您有兩種選擇：

- [使用模型進行線上（即時）推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)。
- [直接從模型取得批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt)。

此外，您還可以：

- [評估模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model.md.txt)。
- [查看 Cloud Logging 的一般資訊](https://docs.cloud.google.com/logging/docs.md.txt)。
- 您可以將記錄匯出至 BigQuery、Cloud Storage 或 Pub/Sub。請參閱 Logging 文件中的[將記錄導向支援的目的地](https://docs.cloud.google.com/logging/docs/export/configure_export_v2.md.txt)，瞭解如何匯出活動記錄。
