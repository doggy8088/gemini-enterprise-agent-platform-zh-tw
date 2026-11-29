---
title: "升級"
original_title: "Upgrade"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform Workbench 執行個體是已啟用 JupyterLab 筆記本環境、可隨時使用的
[Deep Learning VM Images](https://docs.cloud.google.com/ai-platform/deep-learning-vm/docs/introduction)
執行個體。本頁說明如何升級
Agent Platform Workbench 執行個體的環境。

## 升級的原因

基於下列任何原因，您可能想要升級
Agent Platform Workbench 執行個體的環境：

- 使用只有較新版本
  環境才提供的全新功能。

- 受惠於較新版本環境中
  已實作的架構更新、套件更新和錯誤修正。

## 升級方法

升級 Agent Platform Workbench 執行個體有兩種方式：

- **自動升級**：建立
  Agent Platform Workbench 執行個體時啟用自動升級。在您指定的
  週期性時間段內，Agent Platform Workbench 會檢查
  執行個體是否可以升級，如果可以，
  Agent Platform Workbench 就會升級執行個體。

- **手動升級** ：如果
  現有的 Agent Platform Workbench 執行個體
  符合[升級需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade.md.txt#requirements)，
  您可以手動升級執行個體。

## 需求與限制

Agent Platform Workbench 的回溯相容性
無法保證。升級 Agent Platform Workbench 執行個體之前，請先[備份
您的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#copy-user-data)。

如要判斷是否可以升級
特定 Agent Platform Workbench 執行個體，
請參閱下列需求與限制：

- 必須在執行個體的
  Google Cloud 專案中[啟用 Notebooks API](https://console.cloud.google.com/apis/library/notebooks.googleapis.com)。
  詳情請參閱
  [列出已啟用的服務](https://docs.cloud.google.com/service-usage/docs/list-services.md.txt#enabled)與
  [啟用 API](https://docs.cloud.google.com/endpoints/docs/openapi/enable-api.md.txt#enabling_an_api)。

- 如果您的 Agent Platform Workbench 執行個體是以容器為基礎，
  Agent Platform Workbench 會升級 OS。映像檔版本取決於
  Dockerfile 提取的特定映像檔。

  如要確保升級使用最新版本的
  映像檔，建議在
  Dockerfile 中使用 `latest` 標記。

如果升級執行個體對您而言並非可行選項，
請考慮[將資料遷移至
新的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate)。

## 升級的運作方式

可升級的 Agent Platform Workbench 執行個體
採用雙磁碟設計，一個開機磁碟和一個資料磁碟。
升級程序會將開機磁碟
升級至新映像檔，同時保留資料磁碟上的資料。

### 哪些元件會升級或保留？

下表列出
Agent Platform Workbench 執行個體中
哪些元件會升級、哪些會保留。

| 元件 | 升級結果 |
|---|---|
| 機器學習架構 | 已升級 |
| 機器學習資料 | 已保留 |
| 預先安裝的相依元件 | 已升級 |
| 使用者安裝的程式庫 | 根據預設，必須重新安裝（請參閱[使用者安裝的程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade.md.txt#user-installed-libraries)） |
| `/home/jupyter` 目錄中的本機檔案 | 已保留 |
| 任何其他 `/home/` 目錄中的本機檔案 | 未保留 |
| 預先安裝的作業系統套件 | 已升級 |
| 使用者安裝的作業系統套件 | 未保留 |
| GPU 驅動程式 | 已升級 |
| 筆記本 | 已保留 |
| 使用者設定 | 已保留 |

#### 使用者安裝的程式庫

根據預設，Agent Platform Workbench 執行個體會將
pip 和 Conda 程式庫儲存在開機磁碟中，而開機磁碟會在升級期間遭到取代。
安裝 pip 程式庫時，您可以加入 `--user` 旗標，
將程式庫安裝在 `/home/jupyter/` 目錄中，
該目錄中的程式庫會在升級期間保留。

根據預設，如果您在從自訂容器建立的核心中安裝 pip 或 Conda 程式庫，這些程式庫只會在核心執行期間持續存在。
每次重新啟動核心時，都必須重新安裝這些程式庫。如要在自訂容器中安裝持續存在的程式庫，
請將程式庫安裝步驟加入 Dockerfile。在從自訂容器建立的核心中安裝
pip 程式庫時，您可以加入
`--user` 旗標，讓程式庫持續存在，直到執行個體重新啟動為止。

### 環境版本

您的 Agent Platform Workbench 執行個體有一個環境
版本號碼，您可以
透過下列方式確認：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在執行個體清單中，於「**版本**」欄位中找出
   執行個體環境的版本號碼。

Agent Platform Workbench 會定期更新環境（請參閱
[版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)），但每個
已發布的版本並非所有環境都會更新。
只有在執行個體所依據的 VM 映像檔有較新的環境版本時，
Agent Platform Workbench 才會升級執行個體。

如需瞭解如何使用特定版本建立
Agent Platform Workbench 執行個體，請參閱
[建立特定版本的
Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version)。

## 開始之前

升級之前，請完成下列步驟。

1. 查看[版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)，瞭解
   較新版本的更新內容。

2. [備份
   您的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#copy-user-data)
   以作為備份。

## 自動升級

Agent Platform Workbench 可以自動升級正在
執行的執行個體。如果執行個體已停止，即使您在建立執行個體時已啟用自動升級，
執行個體也不會自動升級。

啟用自動環境升級時，您要指定
週期性時間段，Agent Platform Workbench 會在該時間段內檢查
執行個體是否可以升級，如果可以，就升級執行個體。

您指定的時間段會儲存為 `notebook-upgrade-schedule`
中繼資料項目，格式為 [unix-cron
格式](https://man7.org/linux/man-pages/man5/crontab.5.html)，格林威治標準時間 (GMT)。

如要檢查執行個體是否可以升級，
Agent Platform Workbench 會使用 API 方法
[`checkUpgradability`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/checkUpgradability.md.txt)。
此方法會檢查執行個體開機磁碟上的映像檔是否有較新版本。

如果執行個體可以升級，Agent Platform Workbench 會使用
內部升級方法升級執行個體。

### 建立已啟用自動升級的 Agent Platform Workbench 執行個體

如要建立已啟用自動升級的 Agent Platform Workbench 執行個體，
請在建立執行個體時勾選「**啟用環境自動升級**」核取方塊，並設定
排程。

您可以透過 Google Cloud 控制台指定自動升級。

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下「**建立新的**」。

3. 在「**新增執行個體**」對話方塊中，按一下「**進階選項**」。

4. 在「**建立執行個體**」對話方塊中，
   在「**詳細資料**」部分中，
   為新執行個體提供下列資訊：

   - **名稱**：為新執行個體提供名稱。
   - **區域**和**可用區** ：為新執行個體選取區域和可用區。為獲得最佳網路效能，請選取地理位置最接近您的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances)。
5. 在「**系統健康狀態**」部分中，選取
   「**環境自動升級**」。

6. 選擇要每**週**或每**月**升級筆記本。

7. 在「**星期**」欄位中，選取您要的選項。

8. 在「**小時**」欄位中，選擇一天中的某個小時。

9. 完成執行個體建立對話方塊的其餘部分，
   然後按一下「**建立**」。

### 編輯自動升級排程

如要在建立 Agent Platform Workbench 執行個體後編輯自動升級排程，請完成下列步驟：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下需要變更排程的執行個體名稱。

3. 在「**執行個體詳細資料**」頁面上，
   在「**環境自動升級**」部分中，編輯排程。

4. 按一下「**提交**」以儲存變更。

## 手動升級

您可以手動升級符合[需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade.md.txt#requirements)的 Agent Platform Workbench 執行個體。

### 檢查執行個體環境是否有較新版本

如要檢查執行個體環境是否有較新版本可用，
請從 Google Cloud 控制台存取執行個體。

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下您要檢查是否有較新環境版本可用的
   執行個體名稱。

3. 在「**執行個體詳細資料**」頁面上，於「**VM 詳細資料**」旁邊，按一下
   「**在 Compute Engine 中查看**」。

   如果有較新的環境版本可用，就會出現「This instance needs
   to be upgraded」訊息。

### 將執行個體環境升級至較新版本

您可以在 Google Cloud 控制台中手動升級 Agent Platform Workbench 執行個體。

> [!NOTE]
> **注意：**升級可能會影響執行中的使用者作業。

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 如果執行個體未執行，請[啟動
   執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart#start_your_instance)。
   只有在執行個體執行時，
   Agent Platform Workbench 才能升級執行個體。

3. 按一下您要升級的執行個體名稱。

4. 在「**執行個體詳細資料**」頁面上，按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/upgrade.png)「**升級**」。

5. 繼續之前，請確認您已[備份執行個體上的
   資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#copy-user-data)。

6. 備份資料後，按一下「**升級**」。
   Agent Platform Workbench 會升級並啟動執行個體。

## 還原升級

如要還原升級，請完成下列步驟：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下您要還原的執行個體名稱。

3. 在「**執行個體詳細資料**」頁面上，於「**升級記錄**」下方，
   按一下「**還原**」。

4. Agent Platform Workbench 會將執行個體還原至先前版本。
