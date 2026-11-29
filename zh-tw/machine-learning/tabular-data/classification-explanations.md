---
title: "分類說明"
original_title: "Classification explanations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations"
lastmod: "2026-11-20T00:25:38+00:00"
---

## 簡介


本頁簡要說明 Agent Platform 提供的特徵歸因方法，提供概念性的總覽。

<br />

全域特徵重要性（模型特徵歸因）顯示每個特徵對模型的影響程度。數值以每個特徵的百分比表示：百分比越高，該特徵對模型訓練的影響越大。如要查看模型的全域特徵重要性，請檢查[評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model.md.txt)。

時間序列模型的局部特徵歸因，指出資料中的每個特徵對預測結果的貢獻程度。請運用這項資訊驗證模型是否如預期運作、辨識模型中的偏誤，並從中獲得改善模型與訓練資料的想法。請求推論時，您會依模型取得相應的預測值；請求*說明*時，您會同時取得推論結果與特徵歸因資訊。

以下列範例說明：有一個深度神經網路經過訓練，會根據天氣資料與先前的共乘資料預測單車騎乘的持續時間。如果您只向這個模型請求推論，得到的會是以分鐘為單位的預測單車騎乘時間；如果您請求*說明*，除了預測的單車行程時間之外，還會取得說明請求中每個特徵的歸因分數。歸因分數顯示該特徵對推論值變化的影響程度，是相對於您指定的基準值而言。請選擇對模型有意義的基準，在這個例子中，就是單車騎乘時間的中位數。

您可以繪製特徵歸因分數圖表，查看哪些特徵對推論結果的貢獻最大：

![單次預測單車騎乘時間的特徵歸因圖表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/explainable-ai/images/expl_bike.png)

執行[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)工作或[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt)工作時，可產生並查詢局部特徵歸因。

## 優點


如果您檢查特定執行個體，並彙總整個訓練資料集的特徵歸因，就能更深入了解模型的運作方式。請參考以下優點：

- **偵錯模型**：特徵歸因有助於偵測資料中的問題，而標準模型評估技術通常無法發現這些問題。

- **最佳化模型**：您可以找出並移除較不重要的特徵，進而得到更有效率的模型。

<br />

## 概念上的限制


請參考特徵歸因的以下限制：

- 特徵歸因，包括 AutoML 的局部特徵重要性，都是針對個別推論而定。
  檢查個別推論的特徵歸因或許能帶來不錯的洞見，但這些洞見未必能推廣到該個別執行個體所屬的整個類別，或整個模型。

  如要取得更具推廣性的 AutoML 模型洞見，請參閱模型特徵重要性。如要取得更具推廣性的其他模型洞見，請彙總資料集子集或整個資料集的歸因。
- 每個歸因只顯示該特徵對該特定範例推論的影響程度。單一歸因未必能反映模型的整體行為。如要了解模型在整個資料集上的近似行為，請彙總整個資料集的歸因。

- 特徵歸因雖然有助於模型偵錯，但不一定能清楚指出問題源自模型，還是源自訓練模型的資料。請運用您的最佳判斷，並診斷常見的資料問題，以縮小可能原因的範圍。

- 歸因完全取決於用來訓練模型的模型與資料。歸因只能揭示模型在資料中發現的模式，無法偵測資料中的任何根本關係。某個特徵有或沒有強烈的歸因，並不表示該特徵與目標之間有或沒有關係。歸因只是顯示模型在推論時有使用或沒有使用該特徵。

- 僅憑歸因無法判斷模型是否公平、無偏誤或品質健全。除了歸因之外，請仔細評估訓練資料與評估指標。

如需進一步了解相關限制，請參閱
\[AI Explanations Whitepaper\]。

<br />

## 改善特徵歸因


以下因素對特徵歸因的影響最大：

- 歸因方法會近似 Shapley 值。您可以增加取樣 Shapley 方法的路徑數量，來提高近似值的精確度。因此，歸因可能會大幅改變。
- 歸因只表示特徵對推論值變化的影響程度，是相對於基準值而言。請務必選擇有意義的基準，與您向模型提出的問題相關。切換基準時，歸因值及其詮釋可能會大幅改變。

<br />

## 演算法


Gemini Enterprise Agent Platform 使用 *Shapley Values*（夏普利值）提供特徵歸因，這是一種合作賽局理論演算法，會根據特定結果為賽局中的每位玩家分配功勞。套用到機器學習模型時，表示每個模型特徵都被視為賽局中的一名「玩家」，並按特定推論結果的比例分配功勞。針對結構化資料模型，Agent Platform 使用一種取樣近似法來逼近精確的 Shapley Values，稱為 *Sampled Shapley*（取樣夏普利值）。

如需深入了解取樣 Shapley 方法的運作方式，請閱讀論文
\[Bounding the Estimation Error of Sampling-based Shapley Value Approximation\]\[sampled-shapley-paper\]。

<br />

## 後續步驟


以下資源提供更多有用的教材：

- [Interpretable Machine Learning: Shapley values](https://christophm.github.io/interpretable-ml-book/shapley.html)
- [Introduction to Shapley values](https://www.kaggle.com/dansbecker/shap-values#Introduction)

<br />
