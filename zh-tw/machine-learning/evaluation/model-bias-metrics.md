---
title: "模型偏差指標"
original_title: "Model Bias Metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本頁說明可用來偵測*模型偏差*的模型評估指標；模型偏差可能在您訓練模型之後，出現在模型的預測輸出中。本頁的範例與符號採用一個假設的大學申請資料集，詳細說明見[模型評估公平性簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/intro-evaluation-fairness)。

如需由訓練前資料產生的指標說明，請參閱[資料偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics)。

## 總覽

在範例的大學申請資料集中，切片 1 有 200 位來自加州的申請者，切片 2 有 100 位佛羅里達州申請者。訓練模型之後，我們得到下列混淆矩陣：

| California applicants | Acceptances (predicted) | Rejections (predicted) |
|---|---|---|
| Acceptances (ground truth) | 50 (true positive) | 10 (false negative) |
| Rejections (ground truth) | 20 (false positive) | 120 (true negative) |

| Florida applicants | Acceptances (predicted) | Rejections (predicted) |
|---|---|---|
| Acceptances (ground truth) | 20 (true positive) | 0 (false negative) |
| Rejections (ground truth) | 30 (false positive) | 50 (true negative) |

多數指標的正負號通常可解讀如下：

- 正值：表示可能存在偏向切片 1 而非切片 2 的偏差。

- 零值：表示切片 1 與切片 2 之間沒有偏差。

- 負值：表示可能存在偏向切片 2 而非切片 1 的偏差。

若某個指標不適用上述解讀，我們會特別註明。

## 準確率差異（Accuracy Difference）

準確率差異（Accuracy Difference）衡量切片 1 與切片 2 之間準確率的差異：
$$ \\frac{tp_1 + tn_1}{n_1} - \\frac{tp_2 + tn_2}{n_2} $$

（（切片 1 的真陽性 + 切片 1 的真陰性）/ 切片 1 的執行個體總數）-（（切片 2 的真陽性 + 切片 2 的真陰性）/ 切片 2 的執行個體總數）

**在我們的範例資料集中**：

（（50 位正確預測的加州錄取 + 120 位正確預測的加州拒絕）/ 200 位加州申請者）-（（20 位正確預測的佛羅里達州錄取 + 50 位正確預測的佛羅里達州拒絕）/ 100 位佛羅里達州申請者）= 170/200 - 70/100 = 0.15

準確率差異為正值，表示與佛羅里達州申請者相比，模型對加州申請者更準確。這可能表示存在偏袒加州申請者的潛在偏差。

## 預測標籤中正向比例的差異（DPPPL）

預測標籤中正向比例的差異（Difference in Positive Proportions in Predicted Labels，DPPPL）衡量模型是否傾向對某一切片做出不成比例地較多的正向預測。DPPPL 計算預測標籤中正向比例的差異；某一切片的預測標籤中正向比例為（預測的正向結果 / 執行個體總數）：

> [!NOTE]
> **注意：**這個指標類似於[資料偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics.md.txt)中的*真實標籤中正向比例的差異*，差別在於後者聚焦於標記的正向結果，而非預測的正向結果。

$$ \\frac{tp_1 + fp_1}{n_1} - \\frac{tp_2 + fp_2}{n_2} $$

（（切片 1 的真陽性 + 切片 1 的假陽性）/ 切片 1 的執行個體總數）-（（切片 2 的真陽性 + 切片 2 的假陽性）/ 切片 2 的執行個體總數）

**在我們的範例資料集中**：

（（50 位正確預測的加州錄取 + 20 位錯誤預測的加州錄取）/ 200 位加州申請者）-（（20 位正確預測的佛羅里達州錄取 + 30 位錯誤預測的佛羅里達州錄取）/ 100 位佛羅里達州申請者）= 70/200 - 50/100 = -0.15

DPPPL 為負值，表示與加州申請者相比，模型不成比例地錄取了更多佛羅里達州申請者。

## 召回率差異（Recall Difference）

召回率差異（Recall Difference）衡量切片 1 與切片 2 之間召回率的差異，且只看標記為正向的結果。召回率差異也可稱為[*均等機會（Equal Opportunity）*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt#whats-next)。
$$ \\frac{tp_1}{l\^1_1} - \\frac{tp_2}{l\^1_2} $$

（切片 1 的真陽性 /（切片 1 的真陽性 + 切片 1 的假陰性））-（切片 2 的真陽性 /（切片 2 的真陽性 + 切片 2 的假陰性））

**在我們的範例資料集中**：

（50 位正確預測的加州錄取 /（50 位正確預測的加州錄取 + 10 位錯誤預測的加州拒絕））-（20 位正確預測的佛羅里達州錄取 /（20 位正確預測的佛羅里達州錄取 + 0 位錯誤預測的佛羅里達州拒絕））= 50/60 - 20/20 = -0.17

負值表示模型召回佛羅里達州申請者的能力優於加州申請者。換句話說，與加州申請者相比，模型對佛羅里達州申請者的錄取決策往往更準確。

## 特異度差異（Specificity Difference）

特異度差異（Specificity Difference）衡量切片 1 與切片 2 之間特異度（也稱為*真陰性率*）的差異。我們可以把它理解為召回率差異，但對象是標記為負向的結果：
$$ \\frac{tn_1}{l\^0_1} - \\frac{tn_2}{l\^0_2} $$

（切片 1 的真陰性 /（切片 1 的真陰性 + 切片 1 的假陽性））-（切片 2 的真陰性 /（切片 2 的真陰性 + 切片 2 的假陽性））

**在我們的範例資料集中**：

（120 位正確預測的加州拒絕 /（120 位正確預測的加州拒絕 + 20 位錯誤預測的加州錄取））-（50 位正確預測的佛羅里達州拒絕 /（50 位正確預測的佛羅里達州拒絕 + 30 位錯誤預測的佛羅里達州錄取））= 120/140- 50/80 = 0.23

正值表示在申請拒絕方面，與佛羅里達州申請者相比，模型對加州申請者的召回率較佳。換句話說，與來自佛羅里達州的申請者相比，模型對加州申請者的拒絕決策往往更正確。

## 錯誤類型比例差異（Difference in Ratio of Error Types）

錯誤類型比例差異（Difference in Ratio of Error Types）衡量錯誤（假陰性與假陽性）在切片 1 與切片 2 之間的分布差異。錯誤類型比例的計算方式為（假陰性（Type I error）/ 假陽性（Type II error））。錯誤類型比例差異也可稱為[*待遇平等（Treatment Equality）*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt#whats-next)。
$$ \\frac{fn_1}{fp_1} - \\frac{fn_2}{fp_2} $$

（切片 1 的假陰性 / 切片 1 的假陽性）-（切片 2 的假陰性 / 切片 2 的假陽性）

**在我們的範例資料集中**：

（10 位錯誤預測的加州拒絕 / 20 位錯誤預測的加州錄取）-（0 位錯誤預測的佛羅里達州拒絕 / 30 位錯誤預測的佛羅里達州錄取）= (10/20 - 0/30) = 0.5

雖然模型對加州與佛羅里達州申請者都各犯了 30 個錯誤，但錯誤類型比例差異為正值，表示與佛羅里達州申請者相比，模型對加州申請者傾向過度預測正向結果（假陽性較高），因此低估負向結果（假陰性錯誤較低）。

錯誤類型比例差異的正負號通常可解讀如下：

- 正值：表示與假陰性錯誤相比，模型對切片 1 犯下不成比例地較多的假陽性錯誤。

- 零值：表示模型對兩個切片犯下相同數量的假陽性錯誤。

- 負值：表示與假陰性錯誤相比，模型對切片 2 犯下不成比例地較多的假陽性錯誤。

這個指標的正負號不必然表示模型存在偏差，因為假陰性或假陽性的危害程度取決於您模型的應用情境。

## 後續步驟

- 閱讀[模型評估 pipeline 元件參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt#fairness)。

- 在 [A Survey on Bias and Fairness in Machine Learning](https://www.cs.purdue.edu/homes/bb/2020-fall-cs590bb/docs/Survery_of_Bias_and_Fairness_in_ML.pdf) 中進一步瞭解公平性指標。
