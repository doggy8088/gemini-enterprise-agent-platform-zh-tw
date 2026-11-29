---
title: "查看叢集"
original_title: "View clusters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters"
lastmod: "2026-11-20T00:25:09+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的銷售代表以取得存取權。

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API（不支援 Google Cloud CLI）列出及查看專案中的訓練叢集。

查看叢集可讓您確認下列項目：

- 叢集設定
- 叢集與節點狀態
- 登入節點資訊
- 叢集資源用量

如果您要找的是更新叢集的操作說明，請參閱[管理叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取分頁，瞭解如何使用本頁的範例：

### 控制台


當您使用 Google Cloud 控制台存取 Google Cloud 服務和 API 時，無須設定驗證。

### REST


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用的是外部身分識別提供者 (IdP)，必須先[使用同盟身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

### 必要角色


如要取得查看訓練叢集所需的權限，

請要求管理員授予您專案的 [Agent Platform 檢視者](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.viewer) (`roles/aiplatform.viewer`) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含

查看訓練叢集所需的權限。如要查看確切的必要權限，請展開「必要權限」部分：


#### 必要權限

查看訓練叢集需要下列權限：

- 如要查看叢集清單：`aiplatform.modelDevelopmentClusters.list`
- 如要查看單一叢集的詳細資料：`aiplatform.modelDevelopmentClusters.get`


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。

### 控制台可見性

僅憑 IAM 權限並不會讓訓練叢集顯示在 Google Cloud 控制台中。「訓練叢集」頁面只會出現在已註冊 Gemini Enterprise Agent Platform 訓練叢集的專案中。如果您看不到該頁面，請聯絡您的銷售代表。

Google Cloud 控制台還要求專案中已啟用下列 API。如果缺少其中任何一個 API，「訓練叢集」頁面會顯示「啟用 API」按鈕，而不是顯示您的叢集：

- `aiplatform.googleapis.com`
- `compute.googleapis.com`
- `file.googleapis.com`
- `hypercomputecluster.googleapis.com`
- `lustre.googleapis.com`
- `servicenetworking.googleapis.com`
- `storage.googleapis.com`

### API 驗證

本頁的 Agent Platform API 範例使用下列別名，該別名會呼叫 Google Cloud CLI 來產生 access token：

    alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'

## 查看叢集清單

兩種介面都是一次列出一個區域的叢集。在 Google Cloud 控制台中，您可以從清單中選擇區域；使用 Agent Platform API 時，區域是請求網址的一部分。

### 控制台

1. 在 Google Cloud 控制台中，前往「訓練叢集」頁面。

   [前往訓練叢集](https://console.cloud.google.com/agent-platform/training-clusters/clusters)
2. 在「區域」清單中，選取您要查看叢集的區域。

   頁面會列出該區域的叢集。表格的每一欄會說明叢集的一項屬性：

   | 欄 | 說明 |
   |---|---|
   | **ID** | 叢集 ID，在 Agent Platform API 請求中用作 `CLUSTER_ID`。 |
   | **名稱** | 叢集的顯示名稱。 |
   | **狀態** | 叢集的狀態：`Creating`、`Running`、`Updating`、`Stopping` 或 `Error`。 |
   | **節點** | 叢集中的節點數量。 |
   | **建立日期** | 叢集的建立時間。 |
   | **機器類型** | 叢集節點集區使用的機器類型。 |
   | **用量模式** | 叢集容量的取得方式：`Reservation`、`Spot`、`Flex-start` 或 `On-demand`。 |

3. 如要開啟叢集，請按一下「名稱」欄中的叢集名稱。

### REST

如要查看某個區域的叢集清單，請對 `modelDevelopmentClusters` 集合傳送 `GET` 請求：

```
gcurl -X GET https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">REGION</var>：您的叢集所在的區域。

`list` 方法支援下列選用查詢參數來控制分頁：

- `pageSize`（整數，選用）：回應中要傳回的叢集數量上限。即使還有更多項目，服務傳回的數量也可能少於這個值。如果未指定，則使用預設頁面大小。
- `pageToken`（字串，選用）：從上一次 list 呼叫收到的 token。提供這個 token 即可擷取下一頁的結果。

下列範例會請求第一頁的結果，每頁最多五個叢集：

```
gcurl "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?pageSize=5"
```

成功的回應會包含一個 `modelDevelopmentClusters` 陣列，其中最多有五個叢集資源，也可能包含一個 `nextPageToken` 字串。

## 查看叢集的詳細資料

Google Cloud 控制台和 Agent Platform API 都會回報叢集的設定及其目前狀態，包括每個節點的狀態。Cloud Monitoring 資訊主頁僅適用於 Google Cloud 控制台。

### 控制台

1. 在 Google Cloud 控制台中，前往「訓練叢集」頁面。

   [前往訓練叢集](https://console.cloud.google.com/agent-platform/training-clusters/clusters)
2. 在「區域」清單中，選取叢集所在的區域。

3. 在「名稱」欄中，按一下您要查看的叢集名稱。
   「叢集詳細資料」頁面會在「總覽」分頁中開啟。

4. 選取分頁以查看對應的詳細資料：

   - **總覽**：叢集的名稱、說明和位置，以及已設定的運算、網路和編排設定、登入節點和 Slurm 分區。

   - **節點**：兩個表格，說明叢集中的節點。

   - **登入節點** ，欄位為 **狀態** 、 **名稱** 、 **區域** 、 **機器類型** 、 **內部 IP** 、 **外部 IP** 和 **連線** 。使用 **連線** 可在登入節點上開啟 SSH 工作階段。

   - **運算節點** ，欄位為 **狀態** 、 **名稱** 、 **區域** 、 **機器類型** 、 **內部 IP** 和 **分區** 。

   - **可觀測性**：預先建立的 Cloud Monitoring 資訊主頁，涵蓋整個叢集的 CPU、記憶體和網路用量，以及 GPU 使用率、NVIDIA Data Center GPU Manager (DCGM) 指標、GPU 網路和 GPU 健康狀態。

如要使用叢集的目前狀態重新載入頁面，請按一下 **重新整理** 。如要刪除叢集，請按一下 **刪除** 。

> [!NOTE]
> **注意：** 您無法從「叢集詳細資料」頁面編輯叢集。如要變更叢集，請按照[管理叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)所述使用 Agent Platform API。

### REST

如要查看單一叢集的詳細資料，請對叢集資源傳送 `GET` 請求：

```
gcurl -X GET https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">REGION</var>：您的叢集所在的區域。
- <var translate="no">CLUSTER_ID</var>：您要查看的叢集 ID。這是 Google Cloud 控制台中「訓練叢集」頁面的 **ID** 欄中顯示的值。

回應是一個 `ModelDevelopmentCluster` 資源。除了叢集的設定之外，它的 `clusterStatus` 欄位會回報叢集及其每個節點的目前狀態：

- `clusterStatus.state`：叢集的狀態，為 `PROVISIONING`、`RUNNING`、`UPDATING`、`STOPPING` 或 `ERROR` 其中之一。Google Cloud 控制台會將 `PROVISIONING` 顯示為「建立中」。
- `clusterStatus.nodesStatus[]`：叢集中每個節點各有一筆記錄，提供節點的 `nodeState`（`PREPARING`、`RUNNING`、`UPDATING` 或 `ERROR`）、其 Compute Engine 執行個體名稱、其節點集區，以及狀態上次變更的時間。
- `clusterStatus.detail`：叢集狀態的人類可讀說明（如有）。
- `clusterStatus.infrastructureNotices[]`：叢集目前生效的基礎架構維護通知（如有）。詳情請參閱[叢集維護](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt#cluster-maintenance)。

如需設定欄位的說明，請參閱[參數參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#param-reference)。

## 叢集維護

Gemini Enterprise Agent Platform 訓練叢集會定期更新執行中叢集上的叢集管理軟體，例如 Slurm 控制器。在維護更新期間或之後，Google Cloud 控制台會在「訓練叢集」頁面的 **狀態** 欄中，以及「叢集詳細資料」頁面上的橫幅中顯示通知。在 Agent Platform API 中，生效中的通知會顯示在 `clusterStatus.infrastructureNotices` 欄位中。

可能會出現下列維護通知：

- **維護進行中**：叢集正在進行基礎架構維護，可能暫時無法使用。請等維護更新完成後再提交新的 Slurm 工作或更新叢集。
- **維護未完成**：發生非預期的問題，導致維護更新無法完成。叢集仍可正常運作，如果您的工作負載正常執行，無須採取任何行動。如果叢集部分無法存取，或 Slurm 指令失敗，請攜帶您的專案 ID、叢集 ID 和區域，聯絡您的 Google 代表或 Google Cloud 支援團隊。

維護通知會在維護完成時自動清除。

## 後續步驟

- [修改或刪除叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)
- [連線至叢集並從節點故障中復原](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/cluster-resiliency.md.txt)
- [在叢集上執行預先建立的工作負載](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/run-prebuilt-workloads.md.txt)
- [在訓練叢集上編排工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)
