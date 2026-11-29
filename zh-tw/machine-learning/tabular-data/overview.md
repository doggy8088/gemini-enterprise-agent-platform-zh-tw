---
title: "表格資料總覽"
original_title: "Tabular data overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform 讓您可以透過低複雜度的流程與介面，
使用表格資料執行機器學習。您可以針對表格資料問題建立下列模型類型：

- **二元分類**模型會預測二元結果（兩種分類之一）。這類模型適用於是或否的問題。舉例來說，您可能想建立二元分類模型，預測客戶是否會購買訂閱方案。一般而言，二元分類問題所需的資料比其他模型類型少。
- **多類別分類**模型會從三個以上的離散分類中預測一個分類。這類模型適用於分類。舉例來說，假設您是零售商，您可能想建立多類別分類模型，將客戶區分為不同的客群。
- **迴歸**模型會預測連續值。舉例來說，假設您是零售商，您可能想建立迴歸模型，預測客戶下個月會花費多少。
- **預測**模型會預測一連串的值。舉例來說，假設您是零售商，您可能想預測未來 3 個月內產品的每日需求，以便事先適當備貨。

如需瞭解使用表格資料進行機器學習的入門知識，請參閱
[表格資料簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular101.md.txt)。如需
進一步瞭解 Agent Platform 解決方案，請參閱
[Agent Platform 分類與迴歸解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#classification-regression)
與 [Agent Platform 預測解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#forecasting)。

## 公平性說明

Google 致力於遵循
[負責任的 AI 作法](https://ai.google/responsibilities/responsible-ai-practices/)並取得進展。
為此，我們的 ML 產品（包括 AutoML）皆圍繞公平性與[以人為本的機器學習](https://medium.com/google-design/human-centered-machine-learning-a770d10562cd)等核心
原則設計。

## Agent Platform 分類與迴歸解決方案

Agent Platform 為分類與迴歸提供下列解決方案：

- [端到端 AutoML 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#workflow-automl)
- [使用 AutoML 進行分類與迴歸](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#cr-automl)

### 端到端 AutoML 表格工作流程


端到端 AutoML 表格工作流程是完整的 AutoML
管線，適用於分類與迴歸工作。它與
[AutoML API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview.md.txt) 相似，
但可讓您選擇要控制的部分與要自動化的部分。您不再是擁有
整個管線的控制項，而是擁有管線中每個步驟的控制項。
這些管線控制項包括：

- 資料切分
- 特徵工程
- 架構搜尋
- 模型訓練
- 模型集成
- 模型蒸餾

<br />

#### 優點


- 支援**大型資料集**，大小可達數 TB，最多可有 1000 個欄位。
- 可讓您透過限制架構類型的搜尋範圍或略過架構搜尋，**提高穩定性並縮短訓練時間**。
- 可讓您透過手動選擇用於訓練與架構搜尋的硬體，**提高訓練速度**。
- 可讓您透過蒸餾或變更集成大小，**縮小模型大小並改善延遲**。
- 每個 AutoML 元件都可以在功能強大的管線圖形介面中檢視，讓您查看轉換後的資料表、已評估的模型架構，以及更多詳細資訊。
- 每個 AutoML 元件都具備更大的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

如需進一步瞭解表格工作流程，請參閱[Agent Platform 上的表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt)。
如需進一步瞭解端到端 AutoML 表格工作流程，請參閱[端到端 AutoML 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl.md.txt)。

### 使用 AutoML 進行分類與迴歸

Agent Platform 為端到端分類或迴歸工作提供整合式全代管管線。Agent Platform 會搜尋
最佳超參數組合，使用多組超參數訓練多個模型，然後
從表現最佳的模型集成中建立單一最終模型。Agent Platform 會針對模型類型考量[神經網路](https://developers.google.com/machine-learning/glossary#neural_network)
與提升樹。

#### 優點

- Agent Platform 會為您選擇模型類型、模型參數與硬體。

如需進一步瞭解，請參閱
[分類與迴歸總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview.md.txt)。

## Agent Platform 預測解決方案

Agent Platform 為預測提供下列解決方案：

- [預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#workflow-forecasting)
- [使用 AutoML 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#f-automl)
- [使用 BigQuery ML ARIMA_PLUS 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#arima)
- [使用 Prophet 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt#prophet)

### 預測表格工作流程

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


預測表格工作流程是適用於預測工作的完整管線。它與
[AutoML API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt) 相似，
但可讓您選擇要控制的部分與要自動化的部分。您不再是擁有
整個管線的控制項，而是擁有管線中每個步驟的控制項。
這些管線控制項包括：

- 資料切分
- 特徵工程
- 架構搜尋
- 模型訓練
- 模型集成

<br />

#### 優點


- 支援**大型資料集**，大小可達 1TB，最多可有 200 個欄位。
- 可讓您透過限制架構類型的搜尋範圍或略過架構搜尋，**提高穩定性並縮短訓練時間**。
- 可讓您透過手動選擇用於訓練與架構搜尋的硬體，**提高訓練速度**。
- 可讓您透過變更集成大小，**縮小模型大小並改善延遲**。
- 每個元件都可以在功能強大的管線圖形介面中檢視，讓您查看轉換後的資料表、已評估的模型架構，以及更多詳細資訊。
- 每個元件都具備更大的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

如需進一步瞭解表格工作流程，請參閱[Agent Platform 上的表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt)。
如需進一步瞭解預測表格工作流程，請參閱[預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt)。

### 使用 AutoML 進行預測

Agent Platform 為端到端預測工作提供整合式全代管管線。Agent Platform 會搜尋最佳超參數
組合，使用多組超參數訓練多個模型，然後
從表現最佳的模型集成中建立單一最終模型。您可以
在模型訓練方法中選擇 [Time series Dense Encoder (TiDE)](https://arxiv.org/abs/2304.08424)、
[Temporal Fusion Transformer (TFT)](https://ai.googleblog.com/2021/12/interpretable-deep-learning-for-time.html)、[AutoML (L2L)](https://ai.googleblog.com/2020/12/using-automl-for-time-series-forecasting.html)
與 Seq2Seq+。Agent Platform 針對模型類型僅考量
[神經網路](https://developers.google.com/machine-learning/glossary#neural_network)。

#### 優點

- Agent Platform 會為您選擇模型參數與硬體。

如需進一步瞭解，請參閱
[預測總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)。

### 使用 BigQuery ML ARIMA_PLUS 進行預測


[BigQuery
ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series)
是單變量預測模型。做為統計模型，它的訓練速度比
[以神經網路為基礎的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)快。
如果您需要對模型訓練進行多次快速反覆運算，或需要一個便宜的
基準來衡量其他模型，建議您訓練 BigQuery ML ARIMA_PLUS 模型。

與 [Prophet](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt) 相同，
BigQuery ML ARIMA_PLUS 會嘗試將每個時間序列分解為
趨勢、季節性與假日，再使用這些模型推論結果的彙總產生預測。不過，兩者有許多差異，其中之一是
BQML ARIMA+ 使用 ARIMA 為趨勢成分建模，而 Prophet 則嘗試
使用分段邏輯或線性模型擬合曲線。

Google Cloud 提供用於訓練 BigQuery ML ARIMA_PLUS 模型的管線，以及用於從 BigQuery ML ARIMA_PLUS 模型取得批次推論的管線。
這兩種管線都是
[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 的執行個體，來自
[Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt) (GCPC)。

#### 優點

- BigQuery 會為您選擇模型參數與硬體。
- 模型訓練提供低成本基準，可用於比較其他模型。

如需進一步瞭解，請參閱
[使用 ARIMA+ 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview.md.txt)。

### 使用 Prophet 進行預測


Prophet 是由 Meta 維護的預測模型。演算法詳細資訊請參閱 [Prophet 論文](https://peerj.com/preprints/3190/)，
如需進一步瞭解程式庫，請參閱[文件](https://facebook.github.io/prophet/docs/quick_start.html)。

與 [BigQuery ML ARIMA_PLUS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview.md.txt) 相同，
Prophet 會嘗試將每個時間序列分解為趨勢、季節性與假日，
再使用這些模型推論結果的彙總產生預測。不過，有一個
重要差異：BQML ARIMA+ 使用 ARIMA 為趨勢成分建模，
而 Prophet 則嘗試使用分段邏輯或線性模型擬合曲線。

Google Cloud 提供用於訓練 Prophet 模型的管線，以及用於從 Prophet 模型取得批次推論的管線。這兩種管線都是
[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 的執行個體，來自
[Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt) (GCPC)。

將 Prophet 與 Agent Platform 整合後，您可以執行下列操作：

- 使用 Agent Platform 的[資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)與[視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#forecast-window)。
- 從 BigQuery 資料表或存放在 Cloud Storage 中的 CSV 讀取資料。Agent Platform 預期每一列都與 [Agent Platform 預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt)具有相同的格式。

雖然 Prophet 是多變量模型，但 Agent Platform 僅支援
其單變量版本。

#### 優點

- 您可以透過選擇用於訓練的硬體來提高訓練速度。

如需進一步瞭解，請參閱
[使用 Prophet 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt)。

## 後續步驟

- 瞭解[使用表格資料進行機器學習](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular101.md.txt)。
- 瞭解[使用 AutoML 進行分類與迴歸](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview.md.txt)。
- 瞭解[使用 AutoML 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)。
- 瞭解[使用 Prophet 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt)。
- 瞭解[使用 BigQuery ML ARIMA_PLUS 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview.md.txt)。
- 瞭解[表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt)。
