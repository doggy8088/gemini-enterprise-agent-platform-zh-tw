---
title: "框架支援政策"
original_title: "Framework Support Policy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 會發布容器與虛擬機器映像檔，以簡化
機器學習（ML）工作負載的設定。這些映像檔包含
作業系統、ML 框架、驅動程式與其他程式庫。我們會定期發布
新版映像檔，納入新的修補程式、安全性更新與
功能。Gemini Enterprise Agent Platform 提供的每個映像檔，都支援
特定次要版本的 ML 框架。

這讓您有時間在從某個框架版本轉換到另一個版本時
更新並測試程式碼。無論是主要版本還是次要版本更新，
切換到新的框架版本時，您都應該徹底測試
工作與模型。

對於所有服務，請訂閱 [Gemini Enterprise Agent Platform 版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes.md.txt) 頁面，
以便接收容器、映像檔與
框架新版發布的公告。

如需支援的框架版本清單，請參閱[支援的框架
清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks)。

## 共同責任

在 Gemini Enterprise Agent Platform 上保護您的工作負載安全是共同責任。雖然
Gemini Enterprise Agent Platform 會定期發布新版映像檔以處理
安全性漏洞，但您仍須負責下列工作：

- 手動升級到最新版本。

- 確保您已正確設定服務，使其使用最新版本。

詳情請參閱[共同責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility.md.txt)。

## 框架版本支援政策

在某個 ML 框架版本的支援期間內，我們會定期發布新版
映像檔。更新可能包含下列內容：

- 支援框架的修補更新。舉例來說，如果我們支援
  TensorFlow 2.7，而 TensorFlow 發布 2.7.1 以
  處理錯誤，我們就會發布新的映像檔版本。

- 支援框架的安全性更新。

- 映像檔上安裝的其他套件與軟體的非破壞性更新。

- 已達到支援終止的相依性更新。舉例來說，如果某個
  映像檔安裝了 Python 3.7 且其已達到支援終止日期，我們會
  發布新的映像檔版本。如果相依性的變更可能造成
  破壞性變更，我們會更新[支援的框架清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt)，
  標示相依性的變更。

映像檔版本一經發布即不可變更、不會再變動。您應該
一律使用最新的映像檔版本，因為較早的版本可能有安全性
漏洞或其他重大錯誤。

### 支援政策時程

每個框架版本的支援期間依循下列時程：

- **修補與支援終止日期：** 在此日期之後，Gemini Enterprise Agent Platform 不再
  為該框架版本發布新的映像檔版本。已部署至 Gemini Enterprise Agent Platform 的現有
  資源會繼續運作。
  在此日期之後，我們建議您規劃切換到較新的框架
  版本。

  如要獲得 Gemini Enterprise Agent Platform 的疑難排解支援，您可能會被要求
  升級到支援期間內的框架版本。
  - 對於使用預先建置容器進行的線上預測，若發生安全性漏洞，Gemini Enterprise Agent Platform 可能會刪除使用超出支援範圍框架版本的現有端點。
- **供應終止（EOA）日期：** 在此日期之後，您無法再使用
  該框架版本的映像檔。服務可能會封鎖使用這些映像檔建立新
  資源，且這些映像檔也不再提供
  下載。

  - **自訂訓練工作（`CustomJob`、`TrainingPipeline`）：**

    - **工作提交與執行：** 參照的映像檔已超過其 EOA 日期，現有工作仍可能繼續執行，但不受支援，且不保證與未來的平台更新保持相容。
    - **維護與漏洞：** 訓練映像檔在 EOA 日期之後，不會再套用修補程式、錯誤修正或執行階段安全性更新（包括基礎作業系統或 Python 環境的更新）。
    - **後繼版本：** EOA 日期並不保證會為該框架發布更新的預先建置訓練映像檔。如果某個映像檔達到 EOA 時，沒有使用中或已規劃的後繼版本（例如 scikit-learn 與 XGBoost 的預先建置訓練映像檔），您必須使用 [`container_spec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt#migrate-to-custom-container)，將工作負載遷移至[自訂
      容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
  - **線上預測端點：** 在此日期之後，您無法再使用
    此版本建立新端點，且 Agent Platform 可能會
    刪除使用此版本的現有端點。

  對於開放原始碼 PyPI 套件形式的管道框架（例如 Kubeflow Pipelines SDK 與 TensorFlow Extended SDK），不存在供應終止日期。

## 框架支援政策涵蓋的服務

如果您使用下列服務，應留意可能需要您更新容器映像檔或框架的新版發布：

- [自訂訓練的預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)

- [預測與說明的預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)

- [Ray on Agent Platform 的預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#ray)

- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt#version-pipeline)

  - 如需管道 SDK 的版本支援時程，請參閱「支援的框架清單」中的[管道支援的
    框架](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks#pipelines)。

對於所有服務，請訂閱 [Gemini Enterprise Agent Platform 版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes.md.txt) 頁面，
以便接收容器、映像檔與
框架新版發布的公告。

## 後續步驟

- 查看[支援的框架版本清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt)。
