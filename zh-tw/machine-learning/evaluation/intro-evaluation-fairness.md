---
title: "模型評估公平性簡介"
original_title: "Intro Evaluation Fairness"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/intro-evaluation-fairness"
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

機器學習工作流程可以包含評估模型的公平性。不公平的模型會展現系統性偏差，可能造成傷害，尤其是對傳統上代表性不足的群體。不公平的模型對資料集的某些子集（即*切片*）表現可能較差。

您可以在資料收集或訓練後評估的過程中偵測偏差。Gemini Enterprise Agent Platform 提供下列模型評估指標，協助您評估模型的偏差：

- [**資料偏差指標**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics.md.txt)：在您訓練並建構模型之前，這些指標可偵測原始資料是否含有偏差。例如，微笑偵測資料集中老年人的數量可能遠少於年輕人。其中有數個指標的基礎，是量化不同資料群組之間標籤分布的距離：

  - 人口規模差異（Difference in Population Size）。

  - 真實標籤中正向比例的差異（Difference in Positive Proportions in True Labels）。

- [**模型偏差指標**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)：在您訓練模型之後，這些指標可偵測模型的預測是否含有偏差。例如，模型對資料中某個子集的準確率可能高於其餘資料：

  - 準確率差異（Accuracy Difference）。

  - 預測標籤中正向比例的差異（Difference in Positive Proportions in Predicted Labels）。

  - 召回率差異（Recall Difference）。

  - 特異度差異（Specificity Difference）。

  - 錯誤類型比例差異（Difference in Ratio of Error Types）。

如需瞭解如何將模型評估偏差 pipeline 元件納入 pipeline 執行，請參閱[模型評估元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt#fairness)。

## 範例資料集總覽

所有與公平性指標相關的範例，都使用一個假設的大學入學資料集，其特徵包括申請者的高中成績、所在州別與性別認同。我們想衡量該大學是否對加州或佛羅里達州的申請者有所偏袒。

目標標籤，也就是所有可能的結果，為：

- 錄取申請者並提供獎學金（`p`）。

- 錄取申請者但不提供獎學金（`q`）

- 拒絕申請者（`r`）。

我們可以假設這些標籤是由入學專家提供的真實值（ground truth）。請注意，即使是這些專家標籤也可能帶有偏差，因為它們是由人類指派的。

若要建立二元分類範例，我們可以將標籤分組，形成兩種可能的結果：

- 正向結果，記為 `1`。我們可以將 `p` 與 `q` 分組為「錄取 `{p,q}`」的正向結果。

- 負向結果，記為 `0`。這可以是正向結果以外所有其他結果的集合。在我們的大學申請範例中，負向結果為「拒絕 `{r}`」。

為了衡量加州與佛羅里達州申請者之間的偏差，我們從資料集其餘部分中分出兩個切片：

- 正在衡量偏差的資料集切片 1。在大學申請範例中，我們衡量的是對加州申請者的偏差。

- 用來對照衡量偏差的資料集切片 2。切片 2 預設可以包含「不在切片 1 中的一切」，但在大學申請範例中，我們將切片 2 指定為佛羅里達州申請者。

在範例的大學申請資料集中，切片 1 有 200 位來自加州的申請者，切片 2 有 100 位佛羅里達州申請者。訓練模型之後，我們得到下列混淆矩陣：

| California applicants | Acceptances (predicted) | Rejections (predicted) |
|---|---|---|
| Acceptances (ground truth) | 50 (true positives) | 10 (false negatives) |
| Rejections (ground truth) | 20 (false positives) | 120 (true negatives) |

| Florida applicants | Acceptances (predicted) | Rejections (predicted) |
|---|---|---|
| Acceptances (ground truth) | 20 (true positives) | 0 (false negatives) |
| Rejections (ground truth) | 30 (false positives) | 50 (true negatives) |

透過比較兩個混淆矩陣之間的指標，我們可以回答諸如「模型對某一切片的召回率是否優於另一個切片？」等問題，藉此衡量偏差。

我們也使用下列簡寫來表示已標記的真實值資料，其中 `i` 代表切片編號（1 或 2）：

<br />

\\( l\^0_i = tn_i + fp_i \\) For slice i, number of labeled negative outcomes = true negatives + false positives.

<br />

<br />

\\( l\^1_i = fn_i + tp_i \\) For slice `i`, number of labeled positive outcomes = false negatives + true positives.

<br />

關於大學申請資料集範例，請注意下列事項：

- 有些公平性指標也可以推廣到多種結果的情況，但為了簡化，我們使用二元分類。

- 這個範例聚焦於分類工作，但有些公平性指標可推廣到迴歸等其他問題。

- 在這個範例中，我們假設訓練資料與測試資料相同。

## 後續步驟

- 瞭解 Gemini Enterprise Agent Platform 支援的[資料偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics.md.txt)。

- 瞭解 Gemini Enterprise Agent Platform 支援的[模型偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)。

- 閱讀[模型評估 pipeline 元件參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt#fairness)。
