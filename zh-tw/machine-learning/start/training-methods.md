---
title: "訓練方法"
original_title: "Training methods"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods"
lastmod: "2026-11-20T00:25:16+00:00"
---

本文件說明 Google Cloud 上提供的訓練方法之間的主要差異。您的選擇取決於團隊的專業能力、您需要的控制程度，以及您的基礎架構偏好。。

- 使用 [AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt) 時，您只需具備最少的技術
  投入即可建立並訓練模型。您可以使用 AutoML 快速建立模型原型，並
  在投入開發之前探索新的資料集。舉例來說，您可以使用
  它來瞭解哪些特徵最適合特定的資料集。

- 使用[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)時，您可以建立針對目標成果最佳化的訓練
  應用程式。您可以完全掌控訓練應用程式的功能，從單一節點工作到大規模
  多節點分散式訓練。也就是說，您可以針對任何目標、
  使用任何演算法、開發自己的損失函式或指標，或進行任何
  其他自訂。

  - [Gemini Enterprise Agent Platform 無伺服器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)：這是一種
    無伺服器方法，您提交
    訓練工作，Google Cloud 會為您佈建、管理和釋放
    運算資源。這非常適合用於實驗，以及不需要保證容量的工作。

  - [Gemini Enterprise Agent Platform 訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview.md.txt)
    是自訂訓練中的一項功能，
    專為大規模高效能訓練工作而設計。它可讓您
    預留專屬的強大運算資源叢集（例如 A100 或
    H100 GPU）供您獨家使用，保證關鍵任務與長時間執行訓練工作的容量與效能。

- 使用 [Ray on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt) 時，您可以在
  Google Cloud 基礎架構上使用 [Ray](https://docs.ray.io/en/latest/) 的分散式運算
  架構。Ray on Gemini Enterprise Agent Platform 提供
  代管環境，具備可設定的運算資源、與
  Vertex AI Inference 和 BigQuery 等服務的整合，以及
  用於開發與執行分散式工作負載的彈性網路選項。

- 使用 [BigQuery](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/bqml.md.txt) 時，您可以直接使用
  BigQuery 中的資料來訓練模型
  。使用 SQL 指令，您可以快速建立模型，並
  使用它來取得批次推論。

如要比較各項服務的不同功能與所需的專業能力，
請參閱下表。

|   | **AutoML** | **無伺服器訓練** | **訓練叢集** | **Ray on Agent Platform** | **BigQuery ML** |
|---|---|---|---|---|---|
| **所需的資料科學專業能力** | 不需要 | 需要，以開發訓練應用程式並處理資料準備工作。 | 需要，以開發訓練應用程式並處理資料準備工作。 | 具備 ML 概念與資料工作流程的基礎知識會有所幫助。 | 不需要 |
| **所需的程式設計能力** | 不需要。AutoML 不需要寫程式碼。 | 需要，以開發訓練應用程式。 | 需要，以開發訓練應用程式。 | 需要。 | 需要。 |
| **訓練模型的時間** | 較短。所需的資料準備工作較少，也不需要開發工作。 | 較長。涉及程式碼開發，以及每項工作的隨選資源佈建時間。 | 較長。涉及程式碼開發，但工作啟動速度較快，因為資源已預留，省去了排隊與佈建時間。 | 訓練時間取決於程式碼邏輯（資料準備與訓練）以及佈建資源的時間。 | 較短。由於 BigQuery ML 利用 BigQuery 運算引擎進行訓練、評估與推論，因此模型開發速度很快。 |
| **機器學習目標的限制** | 有。您必須以 AutoML 預先定義的目標之一為目標。 | 無 | 無 | 無 | 有 |
| **可使用超參數調校手動最佳化模型效能** | 不可。AutoML 會執行部分自動調校，但您無法修改這些值。 | 可以。您可以在每次訓練執行期間調校模型，以進行實驗與比較。 | 可以。您可以在每次訓練執行期間調校模型，以進行實驗與比較。 | 可以。您提供自訂訓練程式碼，可完全掌控超參數值。 | 可以。BigQuery ML 在訓練模型時支援超參數調校。 |
| **可控制訓練環境的各個層面** | 有限。您可以指定訓練時數的預算並啟用提早停止。 | 可以。您可以為每項工作指定 Compute Engine 機器類型、磁碟大小與容器映像檔。 | 可以。您可以完全掌控，預留特定的高效能機器類型（例如 H100）、磁碟設定與網路設定供您獨家使用，保證容量。 | 可以。您可以大幅掌控，包括自訂 Docker 映像檔、前端與工作站節點的機器類型，以及加速器 (GPU) 的數量與類型。 | 不可 |
| **資料大小的限制** | 有。資料大小限制因資料集類型而異。 | 無 | 無 | 無。不過，BigQuery 讀取的查詢回應大小上限為 10 GB。 | 有。BigQuery ML 會依各專案強制執行適當的配額。詳情請參閱[配額與限制。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt) |

## 後續步驟

- 選擇[入門教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials.md.txt)，開始使用 Vertex AI Training。
- 進一步瞭解[訓練 AutoML 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl)。
- 瞭解 [Gemini Enterprise Agent Platform 無伺服器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。
- 瞭解 [Gemini Enterprise Agent Platform 訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview.md.txt)。
- 進一步瞭解 [Ray on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)。
