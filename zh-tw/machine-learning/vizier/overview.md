---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

Agent Platform Vizier 是一款用於最佳化任何具有可設定參數的系統的工具，這類系統在評估任何一組參數設定時都是一項昂貴的工作。當機器學習模型有許多不同的超參數時，手動調整可能既困難又耗時。Agent Platform Vizier 會為您調整超參數，以最佳化模型的輸出。

*黑箱最佳化*是指最佳化符合下列任一條件的系統：

- 沒有已知的[目標函式](https://developers.google.com/machine-learning/glossary#objective-function)可供評估。

- 使用目標函式來評估的成本過高，通常是因為系統過於複雜。

## Agent Platform Vizier 的其他功能

Agent Platform Vizier 不僅能最佳化機器學習模型的超參數，還能執行其他最佳化工作。

### 調整參數

您可以使用 Agent Platform Vizier 有效地調整函式中的參數。例如，使用 Agent Platform Vizier 來決定新聞網站「訂閱」按鈕上背景顏色、字型大小和連結顏色的最有效組合。如需更多範例，請參閱[使用案例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt#use-cases)。

[瞭解超參數與參數之間的差異](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)。

### 最佳化任何可評估的系統

Agent Platform Vizier 適用於任何您可以評估的系統，包括無法以封閉形式解析函式表示的系統。例如，使用 Agent Platform Vizier 為 TensorFlow 模型找出最佳的神經網路深度、寬度和學習速率。

## Agent Platform Vizier 的運作方式

下列各節定義了您可以搭配 Agent Platform Vizier 使用的術語、行為和可用值，以最佳化您的機器學習模型或函式。首先，請決定[研究設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies)。

### 研究設定

*研究設定*是您要解決的最佳化問題的定義，其中包括您想要最佳化的結果，以及會影響該結果的超參數或參數。

### 研究與試驗

*研究*是研究設定的實作。研究會使用研究設定的目標（指標）和輸入值（超參數或參數）來進行稱為試驗的實驗。*試驗*是一組特定的輸入值，會根據您的目標產生可量測的結果。

Agent Platform Vizier 會為每次試驗建議要使用的輸入值，但不會代您執行試驗。

研究會持續進行，直到達到設定的試驗次數上限，或由您中斷研究。試驗會持續進行，直到您指出試驗已完成或不可行為止。

### 量測值

*量測值*是試驗的量測結果。每個量測值可以包含一或多個指標，而每次試驗可以包含一段時間內取得的一或多個量測值。您可以在試驗完成前的任何時間點，為試驗新增量測值。

### 搜尋演算法

如果您未指定演算法，Agent Platform Vizier 會使用預設演算法。預設演算法會套用貝氏最佳化，透過在參數空間中進行更有效的搜尋來得出最佳解。

可用的值如下：

- `ALGORITHM_UNSPECIFIED`：與未指定演算法相同。Agent Platform 會在高斯過程賭博機演算法、線性組合搜尋或其變體之間選擇最佳的搜尋演算法。

- `GRID_SEARCH`：在可行空間內進行網格搜尋。如果您想指定的試驗數量大於可行空間中的點數，這個選項會很有用。在這種情況下，如果您未指定網格搜尋，預設演算法可能會產生重複的建議。若要使用網格搜尋，所有參數都必須是 `INTEGER`、`CATEGORICAL` 或 `DISCRETE` 類型。

- `RANDOM_SEARCH`：在可行空間內進行隨機搜尋。

## Agent Platform Vizier 與自訂訓練的差異

Agent Platform Vizier 是一項獨立服務，用於最佳化具有許多參數的複雜模型。它可同時用於機器學習和非機器學習的使用案例，也可搭配訓練工作或其他系統（甚至多雲環境）使用。[自訂訓練的超參數調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)是一項內建功能，會使用 Agent Platform Vizier 來處理訓練工作，有助於為機器學習模型找出最佳的超參數設定。

## 使用案例

在下列情境中，Agent Platform Vizier 有助於調整超參數以最佳化模型，或調整參數以最佳化結果：

- 最佳化神經網路推薦引擎的學習速率、批次大小和其他超參數。

- 透過測試使用者介面元素的不同排列方式來最佳化應用程式的可用性。

- 透過找出理想的緩衝區大小和執行緒數量，盡可能減少工作的運算資源用量。

- 最佳化食譜中各種食材的用量，以製作出最美味的版本。

## 後續步驟

- 如要進一步瞭解 Agent Platform Vizier 如何調整多目標函式，請參閱 [Random Hypervolume Scalarizations for Provable Multi-Objective Black Box Optimization](https://arxiv.org/abs/2006.04655)。
