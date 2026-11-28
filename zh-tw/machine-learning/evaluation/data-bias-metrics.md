---
title: "資料偏差指標"
original_title: "Data Bias Metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics"
lastmod: "2026-11-20T00:25:30+00:00"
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

本頁說明可用來偵測*資料偏差*的評估指標；資料偏差甚至在您訓練模型之前，就可能出現在原始資料與真實值（ground truth）中。本頁的範例與符號採用一個假設的大學申請資料集，詳細說明見[模型評估公平性簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/intro-evaluation-fairness)。

如需由訓練後資料產生的指標說明，請參閱[模型偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)。

## 總覽

在範例的大學申請資料集中，切片 1 有 200 位來自加州的申請者，切片 2 有 100 位佛羅里達州申請者，標記如下：

| Slice | Reject | Accept |
|---|---|---|
| California | 140 | 60 |
| Florida | 80 | 20 |

多數指標的正負號通常可解讀如下：

- 正值：表示可能存在偏向切片 1 而非切片 2 的偏差。

- 零值：表示切片 1 與切片 2 之間沒有偏差。

- 負值：表示可能存在偏向切片 2 而非切片 1 的偏差。

若某個指標不適用上述解讀，我們會特別註明。

## 人口規模差異（Difference in Population Size）

*人口規模差異（Difference in Population Size）*衡量切片 1 與切片 2 的範例數量差異，並以兩個切片的總人口數正規化：
$$ \\frac{n_1-n_2}{n_1+n_2} $$

（切片 1 的總人口數 - 切片 2 的總人口數）/
（切片 1 與切片 2 的人口數總和）

**在我們的範例資料集中**：

（200 位加州申請者 - 100 位佛羅里達州申請者）/ 300 位申請者總數 = 100/300 = 0.33。

人口規模差異為正值，表示加州申請者的數量不成比例地多於佛羅里達州申請者。這個正值本身未必代表偏差，但當模型以這份資料訓練時，可能會學到對加州申請者表現較佳。

## 真實標籤中正向比例的差異（DPPTL）

*真實標籤中正向比例的差異（Difference in Positive Proportions in True Labels）*衡量資料集是否對某一切片不成比例地給予更多正向的真實標籤。這個指標計算切片 1 與切片 2 之間真實標籤中正向比例的差異；某一切片的真實標籤中正向比例為（標記為正向的結果 / 總人口數）。這個指標也稱為*標籤不平衡（Label Imbalance）*：

> [!NOTE]
> **注意：**這個指標類似於[模型偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)中的*預測標籤中正向比例的差異*，差別在於後者聚焦於預測的正向結果，而非標記的正向結果。

$$ \\frac{l\^1_1}{n_1} - \\frac{l\^1_2}{n_2} $$

（切片 1 標記為正向的結果數 / 切片 1 的總人口數）-
（切片 2 標記為正向的結果數 / 切片 2 的總人口數）

**在我們的範例資料集中**：

（60 位獲錄取的加州申請者 / 200 位加州申請者）-（20 位獲錄取的佛羅里達州申請者 / 100 位佛羅里達州申請者）= 60/200 - 20/100 = 0.1。

DPPTL 為正值，表示與佛羅里達州申請者相比，這份資料集對加州申請者給予不成比例地較多的正向結果。這個正值本身未必代表偏差，但當模型以這份資料訓練時，可能會學到對加州申請者預測出不成比例地較多的正向結果。

## 後續步驟

- 瞭解 Gemini Enterprise Agent Platform 支援的[模型偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)。

- 閱讀[模型評估 pipeline 元件參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt#fairness)。
