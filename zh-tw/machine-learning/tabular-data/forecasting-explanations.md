---
title: "預測說明"
original_title: "Forecasting explanations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations"
lastmod: "2026-11-20T00:24:58+00:00"
---

## 簡介


本頁簡要說明 Agent Platform 提供的特徵歸因方法，提供概念性的總覽。

<br />

全域特徵重要性（模型特徵歸因）顯示每個
特徵對模型的影響。這些值是每個特徵的百分比：百分比越高，該特徵對模型訓練的影響就越大。例如，在檢視模型的全域特徵重要性後，您可能會得出下列結論：「模型認為，上個月的銷售額通常是下個月銷售額最強的預測因子。顧客數量與促銷活動等因素也很重要，但不如銷售數字重要。」

如要查看模型的全域特徵重要性，請檢視
[評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt)。

時間序列模型的本機特徵歸因會指出模型中每個特徵對推論的貢獻程度。它們衡量某個特徵相對於輸入基準值，對推論的貢獻。對於銷售額這類數值特徵，基準輸入是銷售額的中位數。對於產品名稱這類類別特徵，基準輸入是最常見的產品名稱。所有歸因的總和**不是**推論。總和表示推論與基準 *推論*（也就是所有輸入皆為基準輸入）之間的差異程度。

特徵歸因是根據針對 *counterfactuals* 所做的預測來決定的。預測範例如下：*如果將 `2020-11-21` 當天 `TRUE` 的廣告值，替換為最常見的值 `FALSE`，預測會是什麼？* 所需的 counterfactuals 數量會隨著資料欄數與路徑數（由服務產生）而擴增。產生的推論數量可能比一般推論任務大上數個數量級，預期的執行時間也會相應增加。

您可以使用 [Forecasting with AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)
或 [Tabular Workflow for Forecasting](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt) 來
產生並查詢本機特徵歸因。Forecasting with AutoML 僅支援
[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt)。
Tabular Workflow for Forecasting 同時支援
[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-batch-predictions.md.txt)
與 [線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-online-predictions.md.txt)。

## 優點


如果您檢查特定執行個體，並彙總整個訓練資料集的特徵歸因，就能更深入地瞭解模型的運作方式。請考量下列優點：

- **模型除錯**：特徵歸因有助於偵測標準模型評估技術通常會忽略的資料問題。

- **模型最佳化**：您可以找出並移除較不重要的特徵，進而產生更有效率的模型。

<br />

## 概念上的限制


請考量特徵歸因的下列限制：

- 特徵歸因，包括 AutoML 的本機特徵重要性，都是針對個別推論。
  檢查個別推論的特徵歸因或許能提供很好的深入分析，但這種深入分析可能無法泛化到該個別執行個體的整個類別，或整個模型。

  如要取得更具泛化性的深入分析（針對 AutoML 模型），請參閱模型特徵重要性。如要取得更具泛化性的深入分析（針對其他模型），
  請彙總資料集子集或整個資料集的歸因。
- 每個歸因只顯示該特徵對該特定範例的推論影響程度。單一歸因可能無法反映模型的整體行為。如要瞭解整個資料集上近似的模型行為，請彙總整個資料集的歸因。

- 雖然特徵歸因有助於模型除錯，但它們並不一定能清楚指出問題是出在模型，還是出在模型訓練所用的資料。請運用您的最佳判斷，並診斷常見的資料問題，以縮小潛在原因的範圍。

- 歸因完全取決於用來訓練模型的模型與資料。它們只能揭示模型在資料中發現的模式，無法偵測資料中的任何基本關係。某個特徵有或沒有強烈的歸因，並不表示該特徵與目標之間有或沒有關係。歸因只是顯示模型在推論中有或沒有使用該特徵。

- 僅憑歸因無法判斷您的模型是否公平、無偏見或品質良好。除了歸因之外，也請仔細評估您的訓練資料與評估指標。

如需進一步瞭解相關限制，請參閱
\[AI Explanations Whitepaper\]。

<br />

## 改善特徵歸因


下列因素對特徵歸因的影響最大：

- 歸因方法會近似 Shapley 值。您可以增加採樣 Shapley 方法的路徑數，提高近似的精確度。因此，歸因可能會大幅改變。
- 歸因只表示特徵對推論值變化（相對於基準值）的影響程度。請務必選擇有意義的基準值，並與您向模型提出的問題相關。隨著基準值的切換，歸因值及其詮釋可能會大幅改變。

<br />

請在「說明參數與中繼資料」中查看路徑數與基準值。

## 查看說明中繼資料與參數

「說明參數與中繼資料」包含下列項目：

- **static_value**：用來產生說明的*基準值*。
- **pathCount**：*路徑*的數量，是產生特徵歸因所需時間的影響因素。
- **historical_values**、**prediction_values**：預測時可用的資料欄。
- **historical_values**：預測時不可用的資料欄。


您可以使用 Agent Platform REST API 查看模型，其中包含說明規格。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：模型儲存所在的區域
- <var translate="no">PROJECT</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var translate="no">MODEL_ID</var>：…的 ID


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出（以已訓練的 AutoML 模型為例）。

#### 回應

```
{
  "name": "projects/PROJECT/locations/LOCATION/models/MODEL_ID",
  "displayName": "MODEL_DISPLAYNAME",
  ...
  "explanationSpec": {
    "parameters": {
      "sampledShapleyAttribution": {
        "pathCount": 6
      },
      "topK": -1
    },
    "metadata": {
      "inputs": {
        "prediction_values": {
          "inputBaselines": [
            [
              {
                "date": "2016-11-17",
                "advertisement": "0",
                "holiday": "0"
              }
            ]
          ]
        },
        "static_value": {
          "inputBaselines": [
            {
              "product": "product_0",
              "store": "store_0"
            }
          ]
        },
        "historical_values": {
          "inputBaselines": [
            [
              {
                "date": "2016-11-17",
                "advertisement": "0",
                "holiday": "0",
                "sales": 371.03544292464909
              }
            ]
          ]
        }
      },
      "outputs": {
        "value": {}
      },
      "featureAttributionsSchemaUri": "..."
    }
  }
}
```

## 演算法


Gemini Enterprise Agent Platform 使用 *Shapley Values*（夏普利值）提供特徵歸因，這是一種合作賽局理論演算法，會針對某個特定結果，將功勞分配給賽局中的每個玩家。套用到機器學習模型時，這表示每個模型特徵都會被視為賽局中的一名「玩家」，並依特定推論的結果按比例分配功勞。對於結構化資料模型，Agent Platform 使用一種稱為 *Sampled Shapley* 的精確 Shapley 值抽樣近似方法。

如需深入瞭解採樣 Shapley 方法的運作方式，請閱讀論文
\[Bounding the Estimation Error of Sampling-based Shapley Value Approximation\]\[sampled-shapley-paper\]。

<br />

## 接下來


下列資源提供更多有用的教材：

- [Interpretable Machine Learning: Shapley values](https://christophm.github.io/interpretable-ml-book/shapley.html)
- [Introduction to Shapley values](https://www.kaggle.com/dansbecker/shap-values#Introduction)

<br />
