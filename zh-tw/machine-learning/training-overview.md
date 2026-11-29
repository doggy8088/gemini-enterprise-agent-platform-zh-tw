---
title: "訓練總覽"
original_title: "Training Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview"
lastmod: "2026-11-20T00:25:16+00:00"
---
本頁概述在 Agent Platform 上訓練及使用自己的機器學習 (ML) 模型的流程。Agent Platform 提供一系列訓練方法，從全自動到全自訂，可滿足您的需求。

- **AutoML**：運用 Google 的自動化 ML 功能，以最少的技術工作量建立高品質模型。
- **Agent Platform 訓練叢集**：在全代管的隨選環境中執行自訂訓練程式碼，不必擔心基礎架構。
- **Agent Platform 訓練叢集**：在專屬於您的加速器專用叢集上執行大規模高效能訓練工作。
- **Ray on Agent Platform**：使用在代管服務上執行的開放原始碼 Ray 架構，擴充 Python 應用程式與 ML 工作負載。

如需決定使用哪種方法，請參閱[選擇訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)。

## AutoML

Gemini Enterprise Agent Platform 上的 AutoML 可讓您根據提供的訓練資料建立無須撰寫程式碼的 ML 模型。AutoML 可以自動執行資料準備、模型選擇、超參數調整與部署等工作，適用於各種資料類型與預測工作，讓更多使用者都能使用 ML。

### 可使用 AutoML 建立的模型類型

您可以建立的模型類型取決於您擁有的資料類型。Gemini Enterprise Agent Platform 針對下列資料類型與模型目標提供 AutoML 解決方案：

| 資料類型 | 支援的目標 |
|---|---|
| 圖片資料 | 分類、物件偵測。 |
| 表格型資料 | 分類／迴歸、預測。 |

如要進一步瞭解 AutoML，請參閱[AutoML 訓練總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt)。

## 在 Agent Platform 上執行自訂訓練程式碼

如果 AutoML 無法滿足您的需求，您可以提供自己的訓練程式碼，並在 Agent Platform 的代管基礎架構上執行。這讓您能完全掌控模型的架構與訓練邏輯，並使用任何您選擇的 ML 架構。

Agent Platform 提供兩種主要模式來執行您的自訂訓練程式碼：無伺服器隨選環境，或專用的預留叢集。

### Agent Platform 訓練叢集

無伺服器訓練是一項全代管服務，可讓您執行自訂訓練應用程式，而無須佈建或管理任何基礎架構。您可以將程式碼封裝在容器中、定義機器規格（包括 CPU 與 GPU），並以 `CustomJob` 的形式提交。

Agent Platform 會處理其餘事項：

- 在工作執行期間佈建運算資源。
- 執行訓練程式碼。
- 在工作完成後刪除資源。

這種隨用隨付的隨選模式非常適合用於實驗、快速建立原型，以及不需要保證即時容量的正式環境工作。

如要瞭解詳情，請參閱[建立無伺服器訓練自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)

### Agent Platform 訓練叢集

對於大規模、高效能且關鍵任務的訓練，您可以預留專用的加速器叢集。這可提供有保證的容量並消除佇列，確保您的工作立即開始。

雖然您可以獨占使用這些資源，但 Agent Platform 仍會處理管理叢集的營運負擔，包括硬體維護與作業系統修補程式。這種「代管式伺服器」方法讓您享有專用叢集的強大功能，卻不必承擔管理複雜度。

## Ray on Gemini Enterprise Agent Platform

Ray on Gemini Enterprise Agent Platform 是一項服務，可讓您使用開放原始碼 Ray 架構來擴充 AI 與 Python 應用程式，直接在 Agent Platform 內執行。Ray 旨在為 ML 工作流程提供分散式運算與平行處理的基礎架構。

Ray on Gemini Enterprise Agent Platform 提供代管環境，可使用 Ray 架構執行分散式應用程式，具備擴充性並可與 Google Cloud 服務整合。

如要進一步瞭解 Ray on Gemini Enterprise Agent Platform，請參閱[Ray on Gemini Enterprise Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)。