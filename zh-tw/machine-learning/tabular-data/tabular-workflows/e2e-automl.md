---
title: "端到端 AutoML 表格工作流程"
original_title: "Tabular Workflow for End-to-End AutoML"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl"
lastmod: "2026-11-20T00:25:16+00:00"
---

本文件提供端到端 AutoML
[管線與元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl.md.txt#components)的總覽。如需瞭解如何使用端到端 AutoML 訓練模型，
請參閱[使用端到端 AutoML 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt)。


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

## 優點

以下列出端到端 AutoML 表格工作流程的一些優點：


- 支援**大型資料集**，大小可達數 TB，最多可有 1000 個欄位。
- 可讓您透過限制架構類型的搜尋範圍或略過架構搜尋，**提高穩定性並縮短訓練時間**。
- 可讓您透過手動選擇用於訓練與架構搜尋的硬體，**提高訓練速度**。
- 可讓您透過蒸餾或變更集成大小，**縮小模型大小並改善延遲**。
- 每個 AutoML 元件都可以在功能強大的管線圖形介面中檢視，讓您查看轉換後的資料表、已評估的模型架構，以及更多詳細資訊。
- 每個 AutoML 元件都具備更大的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

## Gemini Enterprise Agent Platform Pipelines 上的端到端 AutoML

端到端 AutoML 表格工作流程是 Gemini Enterprise Agent Platform Pipelines 的受管執行個體。


[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 是無伺服器
服務，可執行 Kubeflow 管線。您可以使用管線來自動執行
及監控機器學習與資料準備工作。管線中的每個步驟都會執行
管線工作流程的一部分。舉例來說，
管線可以包含切分資料、轉換資料類型，以及訓練模型等步驟。由於步驟
是管線元件的執行個體，因此步驟具有輸入、輸出與
容器映像檔。步驟輸入可以從管線的輸入設定，也可以
取決於同一管線內其他步驟的輸出。這些相依性
會將管線的工作流程定義為有向無環圖。

## 管線與元件總覽

下圖顯示端到端 AutoML 表格工作流程的建模管線：

![端到端 AutoML Tables 的管線](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/e2e-automl-pipeline.svg)   

管線元件如下：

1. **split-materialized-data**：將具體化資料切分為訓練集、評估集與測試集。

   <br />

   輸入：
   - 具體化資料 `materialized_data`。

   輸出：
   - 具體化訓練切分 `materialized_train_split`。
   - 具體化評估切分 `materialized_eval_split`。
   - 具體化測試集 `materialized_test_split`。
2. **merge-materialized-splits** - 合併具體化評估切分與具體化訓練切分。
3. **automl-tabular-stage-1-tuner** - 執行模型架構搜尋並調整超參數。

   - 架構由一組超參數定義。
   - 超參數包括模型類型與模型參數。
   - 考量的模型類型為神經網路與提升樹。
   - 系統會為每個考量的架構訓練一個模型。
4. **automl-tabular-cv-trainer** - 透過在輸入資料的不同折數上訓練模型，對架構進行交叉驗證。

   - 考量的架構是上一個步驟中表現最佳的架構。
   - 系統會選取大約十個最佳架構。確切數量由訓練預算定義。
5. **automl-tabular-ensemble** - 將最佳架構集成為最終模型。

   - 下圖說明使用裝袋法的 K 折交叉驗證：

   ![裝袋集成](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/e2e-automl-bagging-ensemble.png)   
6. **condition-is-distill** - **選用**。建立集成模型的較小版本。

   - 較小的模型可降低推論的延遲與成本。
7. **automl-tabular-infra-validator** - 驗證訓練的模型是否為有效模型。

8. **model-upload** - 上傳模型。

9. **condition-is-evaluation** - **選用**。使用測試集計算評估指標。

## 後續步驟

- [使用端到端
  AutoML 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train)。
