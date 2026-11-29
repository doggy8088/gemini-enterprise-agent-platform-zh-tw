---
title: "疑難排解"
original_title: "Troubleshooting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/troubleshooting"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明使用 Gemini Enterprise Agent Platform 上的機器學習服務時，若遇到問題可能對您有幫助的疑難排解步驟。

如要篩選本頁內容，請按一下主題：
<button value="any" default="">Any</button> <button value="auto_ml">AutoML</button> <button value="gen_ai">Agent Studio</button> <button value="pipelines">Agent Platform Pipelines</button> <button value="networking">Networking</button> <button value="inference">Inference</button> <button value="service_account">Service accounts</button> <button value="custom_training">Custom training</button> <button value="nas">Agent Platform Neural Architecture Search</button> <button value="feature_store">Agent Platform Feature Store</button> <button value="vizier">Agent Platform Vizier</button>

## 使用 Cloud Assist Investigations 進行疑難排解

將 Agent Platform 與其他 Google Cloud 產品連線時，您可能會發現 [Cloud Assist Investigations](https://docs.cloud.google.com/cloud-assist/investigations.md.txt) 有助於排解複雜的整合問題。

- 啟用並設定 Cloud Assist Investigations API。
- 判斷您的工作負載名稱所依賴的產品中，有哪些出現在[支援的產品](https://docs.cloud.google.com/cloud-assist/investigations.md.txt#products)清單中
- 建立調查並詳細描述症狀。請務必提及管道所依賴的任何資源。
- 輸入時，您會注意到對話方塊建議要加入調查的資源。請檢查這份清單，並在執行調查之前加入任何相關資源。

## AutoML 模型

本節說明使用 AutoML 時，若遇到問題可能對您有幫助的疑難排解步驟。

### 測試、驗證或訓練集中缺少標籤

**問題**

使用預設資料分割方式訓練 AutoML 分類模型時，Agent Platform 可能會將某個類別過少的執行個體指派給特定集合（測試、驗證或訓練），導致訓練期間發生錯誤。類別不平衡或訓練資料量較少時，這個問題更常發生。

**解決方法**

如要解決這個問題，請新增更多訓練資料、手動分割資料以將足夠的類別指派給每個集合，或從資料集中移除較少出現的標籤。詳情請參閱[關於 AutoML 模型的資料分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use)。

## Gemini Enterprise Agent Platform 上的 Agent Studio

使用 Agent Studio 時，您可能會收到下列錯誤：

### 嘗試微調模型會傳回 `Internal error encountered`

**問題**

嘗試微調模型時，您會遇到 `Internal error encountered` 錯誤。

**解決方法**

請執行下列 curl 指令，建立一個空的 Gemini Enterprise Agent Platform 資料集。請確認您已在指令中設定專案 ID。

```json
PROJECT_ID=PROJECT_ID

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://europe-west4-aiplatform.googleapis.com/ui/projects/$PROJECT_ID/locations/europe-west4/datasets \
-d '{
    "display_name": "test-name1",
    "metadata_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/metadata/image_1.0.0.yaml",
    "saved_queries": [{"display_name": "saved_query_name", "problem_type": "IMAGE_CLASSIFICATION_MULTI_LABEL"}]
}'
```

指令完成後，請等待五分鐘再嘗試微調模型。

### 錯誤代碼：429

**問題**

您會遇到下列錯誤：

```
429: The online prediction request quota is exceeded for
PUBLIC_BASE_MODEL_NAME.
```

**解決方法**

請稍後再試，並使用退避重試。如果仍遇到錯誤，請聯絡 Gemini Enterprise Agent Platform 支援團隊。

### 錯誤代碼：410

**問題**

您會遇到下列錯誤：

```
410: The request is missing the required authentication credential. Expected
OAuth 2.0 access token, login cookie, or other valid authentication credential.
```

**解決方法**

請參閱[驗證總覽](https://developers.google.com/identity/gsi/web/guides/overview)以瞭解詳情。

### 錯誤代碼：403

**問題**

您會遇到下列錯誤：

```
403: Permission denied.
```

**解決方法**

請確認存取 API 的帳戶具有正確的權限。

## Agent Platform Pipelines

本節說明使用 Agent Platform Pipelines 時，若遇到問題可能對您有幫助的疑難排解步驟。

### 您沒有以服務帳戶身分行事的權限

**問題**

執行 Gemini Enterprise Agent Platform Pipelines 工作流程時，您可能會遇到下列錯誤訊息：

    You do not have permission to act as service account: SERVICE_ACCOUNT. (or it may not exist).

**解決方法**

這個錯誤表示執行工作流程的服務帳戶沒有存取其需要使用的資源的權限。

如要解決這個問題，請在該服務帳戶上授予使用者 `iam.serviceAccounts.actAs` 權限。

### 錯誤：Gemini Enterprise Agent Platform Pipelines 元件中的 Python 套件雜湊不相符

**問題**

執行 Gemini Enterprise Agent Platform Pipelines 工作流程時，您可能會遇到下列錯誤：

`ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.`

這是因為 Gemini Enterprise Agent Platform Pipelines 元件的基礎映像檔中的 Python 程式庫版本，與管道嘗試安裝的程式庫版本衝突所致。

**解決方法**

請將隨此訊息列出的所有相依性，建置到 Gemini Enterprise Agent Platform Pipelines 元件使用的映像檔中。

### 錯誤 `Internal error happened`

**問題**

如果您的管道失敗並顯示 `Internal error happened` 訊息，請檢查 Logs Explorer 並搜尋管道名稱。您可能會看到類似下列的錯誤：

```java
java.lang.IllegalStateException: Failed to validate vpc
network projects/PROJECT_ID/global/networks/VPC_NETWORK.

APPLICATION_ERROR;google.cloud.servicenetworking.v1/ServicePeeringManagerV1.GetConsumerConfig;Reserved
range: 'RANGE_NAME' not found for consumer project:
'PROJECT_ID' network: 'VPC_NETWORK'.
com.google.api.tenant.error.TenantManagerException: Reserved range:
'RANGE_NAME' not found for consumer project
```

這表示 Agent Platform 的 VPC 對接包含已刪除的 IP 範圍。

**解決方法**

如要解決這個問題，請使用[更新指令](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/update)更新 VPC 對接，並納入有效的 IP 範圍。

### 提供的 OAuth 範圍或 ID token 目標對象無效

**問題**

執行 Gemini Enterprise Agent Platform Pipelines 工作流程時，您會遇到下列錯誤訊息：

```python
google.auth.exceptions.RefreshError: ('invalid_scope: Invalid OAuth scope
or ID token audience provided.', {'error': 'invalid_scope',
'error_description': 'Invalid OAuth scope or ID token audience provided.'})
```

**解決方法**

這表示您未在管道的其中一個元件中提供憑證，或未使用 `ai_platform.init()` 設定憑證。

如要解決這個問題，請為相關的管道元件設定憑證，或設定環境憑證，並在程式碼開頭使用 `ai_platform.init()`。

```python
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = PATH_TO_JSON_KEY
```

### Agent Platform Pipelines 元件需要的磁碟空間超過 100 GB

**問題**

分配給 Agent Platform Pipelines 元件的預設磁碟空間為 100 GB，且不支援增加磁碟空間。請參閱[公開問題追蹤器](https://issuetracker.google.com/issues/232875719)瞭解這個問題。

**解決方法**

如要讓元件使用超過 100 GB 的磁碟空間，請使用[元件方法](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-0.2.0/google_cloud_pipeline_components.experimental.custom_job.html#module-google_cloud_pipeline_components.experimental.custom_job.utils)將元件轉換為自訂工作。使用這個運算子，您可以指派元件使用的機器類型與磁碟大小。

如需如何使用這個運算子的範例，請參閱 [Agent Platform Pipelines：使用預先建置的 Google Cloud Pipeline Components 進行自訂訓練](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)中的**將元件轉換為 Agent Platform 自訂工作**一節。

## Agent Platform 網路問題

本節說明使用 Agent Platform 網路時，若遇到問題可能對您有幫助的疑難排解步驟。

> [!NOTE]
> **注意：**為對接啟用 VPC Service Controls 將會變更與您的 VPC 對接的 Agent Platform 生產者專案中的轉送行為。請務必參閱關於 Agent Platform 的[服務周邊建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt#service-perimeter-creation)相關討論，並執行下列指令確認設定；

    gcloud services vpc-peerings get-vpc-service-controls \
      --network YOUR_NETWORK

### 在 Gemini Enterprise Agent Platform 中使用私人使用的公開 IP 範圍時，工作負載無法存取 VPC 網路中的端點

**問題**

預設不會匯入私人使用的公開 IP 範圍。

**解決方法**

如要使用私人使用的公開 IP 範圍，您必須[啟用私人使用的公開 IP 範圍的匯入](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#import-export-pub)

### `com.google.api.tenant.error.TenantManagerException: Reserved range: nnn not found for consumer project`

**問題**

執行工作負載或部署端點時，您會收到 `com.google.api.tenant.error.TenantManagerException: Reserved range: nnn not found for consumer project` 形式的錯誤。

這是因為您變更了工作負載的[私人服務存取](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt)預留。任何已刪除的範圍可能尚未向 Agent Platform API 註冊。

**解決方法**

更新私人服務存取分配後，請為 `servicenetworking` 執行 [`gcloud services vpc-peerings update`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/update)。

### 管道或工作無法存取對接 VPC 網路中的端點

**問題**

您的 Gemini Enterprise Agent Platform 管道嘗試連線至 VPC 網路中的資源時逾時。

**解決方法**

請嘗試下列方法解決問題：

- 請確認您已完成[設定 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt) 中的所有步驟。
- 檢查對接 VPC 網路的設定。請確認您的網路在工作執行期間，從正確的服務網路範圍匯入路由。

  [前往 VPC Network Peering](https://console.cloud.google.com/networking/vpc-connectivity/peering)
- 請確認您有防火牆規則，允許從這個範圍連線至您網路中的目標。

- 如果工作執行期間，對接連線未匯入任何路由，表示未使用服務網路設定。這很可能是因為您使用預設網路以外的網路完成對接設定。如果是這種情況，請確認您在啟動工作時指定了網路。請使用下列格式的完整網路名稱：`projects/$PROJECT_ID/global/networks/$NETWORK_NAME`。

  詳情請參閱[路由總覽](https://docs.cloud.google.com/vpc/docs/routes.md.txt)。

### 管道或工作無法存取以連線至您網路以外其他網路中的端點

**問題**

您的管道或工作無法存取您網路以外的網路中的端點。

**解決方法**

根據預設，對接設定只會將路由匯出至您 VPC 中的本機子網路。

此外，不支援[遞移對接](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt#specifications)，只有直接對接的網路可以彼此通訊。

- 如要讓 Gemini Enterprise Agent Platform 透過您的網路連線，並連線至其他網路中的端點，您必須將網路路由匯出至對接連線。請編輯對接 VPC 網路的設定，並啟用 [`Export custom routes`](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#creating_a_peering_configuration)。

[前往 VPC Network Peering](https://console.cloud.google.com/networking/vpc-connectivity/peering)

由於不支援遞移對接，即使啟用 `Export Custom Routes`，Gemini Enterprise Agent Platform 也不會學習前往其他對接網路與服務的路由。如需因應方法的資訊，請參閱[擴充 Agent Platform Pipelines 的網路可及性](https://cloud.google.com/blog/products/ai-machine-learning/extending-network-reachability-of-vertex-pipelines)。

### Google Cloud 控制台中未顯示路由衝突，但出現 `No route to host`

**問題**

您在 Google Cloud 控制台中唯一能看到的路由，是您自己的 VPC 已知的路由，以及完成 [VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt) 設定時預留的範圍。

在極少數情況下，Gemini Enterprise Agent Platform 工作嘗試連線至您的 VPC 匯出至 Gemini Enterprise Agent Platform 網路的 IP 位址時，可能會擲回 `no route to host` 抱怨。

這可能是因為 Gemini Enterprise Agent Platform 工作在受管理的 GKE 叢集中的網路命名空間內執行，而該叢集的 IP 範圍與目標 IP 衝突。進一步討論請參閱 [GKE 網路基本概念](https://github.com/GoogleCloudPlatform/community/blob/master/archived/gke-networking-fundamentals/index.md)。

> [!NOTE]
> **注意：**這些工作負載對外連線的來源 IP 位址，仍會轉譯為您設定的對接範圍。

在這些情況下，工作負載會嘗試在其自己的網路命名空間內連線至該 IP，如果無法連線，便會擲回錯誤。

**解決方法**

請編寫工作負載，使其傳回本機命名空間 IP 位址，並確認這些位址與您透過對接連線匯出的任何路由沒有衝突。如果有衝突，請在工作參數中傳入不與 VPC 網路中任何範圍重疊的 [`reservedIpRanges[]`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt) 清單。工作會將這些範圍用於工作負載的內部 IP 位址。

### `RANGES_EXHAUSTED`、`RANGES_NOT_RESERVED`

**問題**

`RANGES_EXHAUSTED`、`RANGES_NOT_RESERVED` 與 `RANGES_DELETED_LATER` 形式的錯誤，表示底層 [VPC 網路對接](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)設定有問題。這些是網路錯誤，並非 Agent Platform 服務本身的錯誤。

> [!NOTE]
> **注意：**如果您已在同一個 VPC 中建立多個範圍，這些 IP 範圍應為連續範圍。Gemini Enterprise Agent Platform 不會從同一個區域內非連續的範圍取用 IP 位址。

**解決方法**

面對 `RANGES_EXHAUSTED` 錯誤時，您應先考慮這項抱怨是否合理。

- 請參閱[子網路建議](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access.md.txt#subnet-recommendations)表格，確認私人服務存取的 IP 預留範圍夠寬，足以容納您的工作負載。

- 請前往 Google Cloud 控制台中的 [Network Analyzer](https://docs.cloud.google.com/network-intelligence-center/docs/network-analyzer/insight-groups-types.md.txt)，尋找 VPC 網路中「IP 位址分配摘要」形式的深入分析。如果這些深入分析顯示分配已達到或接近 100%，您可以可以採取下列其中一個步驟：

  - [新增範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#modify-ip-range)至預留，或擴充現有範圍。請注意，所有範圍必須連續。
  - 如果您有已分配但*未*被取用的非連續 IP 範圍，請在不同的區域中啟動新的 Gemini Enterprise Agent Platform 工作負載。
- 另請考量使用指定大小的預留可執行的[平行工作數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#reserving-ip-ranges)。

詳情請參閱[服務基礎架構驗證錯誤](https://docs.cloud.google.com/service-infrastructure/docs/service-networking/reference/rest/v1/services/validate.md.txt#validationerror)

如果錯誤持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。

### `Router status is temporarily unavailable`

**問題**

啟動 Agent Platform Pipelines 時，您會收到類似下列的錯誤訊息：

    Router status is temporarily unavailable. Please try again later

**解決方法**

錯誤訊息表示這是暫時性狀況。請再次嘗試啟動 Agent Platform Pipelines。

如果錯誤持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。

### 工作負載無法解析 VPC 中 DNS 網域的主機名稱

**問題**

Gemini Enterprise Agent Platform 工作負載無法連線至您 VPC 中設定的主機名稱。您已確認 VPC 內的用戶端可以存取這些主機名稱。

這是因為工作負載在 Google 代管的專案中執行。這個代管環境中的 VPC 必須與您的 VPC 對接，才能取用您的任何網路資源。除此之外，這些工作負載需要存取的任何 DNS 區域，都必須特別與 Google 代管的 VPC 共用。

**解決方法**

- 請確認您已在 VPC 網路中為 Gemini Enterprise Agent Platform [設定 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)。
- 完成步驟，將您的私人 DNS 區域與 Gemini Enterprise Agent Platform 生產者網路共用。請注意，程序會因您的使用情境而異：

  - [使用私人 Google 存取功能對接 DNS](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#dns-peering)
  - [使用 Private Service Connect 對接 DNS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt#create-pipeline-run-2)
- 請確認您的 Gemini Enterprise Agent Platform 工作負載是使用指定 VPC 網路的 `--network` 旗標啟動的。這可讓工作負載在 Google 代管的網路中執行，並存取您已共用的 DNS 區域。

- 請在 DNS 伺服器政策中啟用 [DNS 記錄](https://docs.cloud.google.com/dns/docs/monitoring.md.txt)，重現問題，然後再執行一次測試。如果工作負載的 DNS 回應成功，`resource.type="dns_query"` 的 Cloud Logging 篩選器會顯示下列形式的項目；

  ```json
  "resource": {
    "type": "dns_query",
    "labels": {
      "location": REGION,
      "project_id": PROJECT_ID,
      "source_type": "peering-zone",
      "target_name": "QUERY_TARGET,
      "target_type": "forwarding-zone"
    }
  }
  ```
- 請確認來自*相同*子網路的執行個體的 DNS 查詢，可以使用您的 DNS 伺服器解析主機名稱。

- 如果 DNS 伺服器不在 Google Cloud 中，請確認遠端防火牆規則允許來自 [`35.199.192.0/19`](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones.md.txt#firewall-rules) 的連線。

- 請從測試執行個體對 DNS 伺服器的 IP 位址執行[連線測試](https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/how-to/running-connectivity-tests.md.txt)，連接埠為 `53/UDP`。例如，如果路徑通往[轉送規則](https://docs.cloud.google.com/load-balancing/docs/forwarding-rule-concepts.md.txt)，請確認下列事項：

  - 如果是區域轉送規則，必須與用戶端位於相同區域。
  - 它會接受 `53/UDP` 上的連線，並將其轉送至正確的 DNS 伺服器。

### 用戶端行為造成的連線問題

嘗試使用 Google Cloud API 時遇到連線問題，根本原因可能在用戶端。本節建議一些可能改善體驗的用戶端解決方案。

#### 連線重設與封包遺失

**問題**

嘗試使用 Google Cloud API 時，您會遇到連線重設與封包遺失。

**解決方法**

如要協助解決這個問題，請考量下列事項：

- 對於低延遲需求的高流量交易，請考量內部部署用戶端的線路卡是否存在已知問題，可能導致 TCP 連線重設或封包遺失。
- 請考量請求路徑中的任何用戶端服務是否使用 [iptables](https://en.wikipedia.org/wiki/Iptable)。這些服務可能包括 Kubernetes 叢集或某些具狀態防火牆與 NAT 裝置。根據預設，Linux 連線追蹤 (conntrack) 子系統會嚴格遵循 TCP 通訊協定規格，例如捨棄順序錯亂的 TCP 封包。如要關閉這個行為，請開啟 Linux 核心參數 [`net.netfilter.nf_conntrack_tcp_be_liberal`](https://docs.kernel.org/networking/nf_conntrack-sysctl.html) 或其等效設定。

#### 連線未完成

**問題**

嘗試使用 Google Cloud API 時，您會遇到連線未完成的問題。

**解決方法**

如要協助解決這個問題，請考量下列事項：

- 當轉送路徑有多條返回用戶端的路由時，請確認您瞭解[反向路徑轉送](https://en.wikipedia.org/wiki/Reverse-path_forwarding)的概念。如果您懷疑這個行為阻擋了連線，請關閉它。
- 對於負載平衡的連線，請考量您的輸入防火牆規則是否允許回應封包傳送至兩個負載平衡器。

#### 其他非 API 連線問題

如要協助解決非 API 連線問題，請考量下列事項：

- 如果請求路徑中有任何 Proxy，請考量它們是否可能造成您遇到的任何問題。請查閱相關說明文件，並在遇到不明延遲、連線中斷、DNS 覆寫、跨來源封鎖及其他類似問題時，務必對 Proxy 進行疑難排解。
- 尤其是在處理 Google Cloud API 的 [`429` 回應](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes#429)時，立即重試連線的用戶端邏輯可能會讓問題更嚴重。請確認您瞭解並實作[指數退避](https://en.wikipedia.org/wiki/Exponential_backoff)，再實作重試。

## Agent Platform 推論

本節說明使用 Agent Platform 推論時，若遇到問題可能對您有幫助的疑難排解步驟。

### 超出批次配額錯誤

**問題**

執行批次推論工作時，您會收到類似下列的錯誤。

    Quota exhausted. Please reach out to ai-platform-unified-feedback@google.com for
    batch prediction quota increase.

Gemini Enterprise Agent Platform 批次預測工作會取用批次預測租戶專案的配額。如需請求增加配額的進一步資訊，請參閱 [Gemini Enterprise Agent Platform 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#quota_increases)。

### 超出重試次數錯誤

**問題**

執行批次推論工作時，您會收到類似下列的錯誤，表示執行自訂模型的機器可能無法在時間限制內完成推論。

    ('Post request fails. Cannot get predictions. Error: Exceeded retries: Non-OK
    result 504 (upstream request timeout) from server, retry=3, elapsed=600.04s.', 16)

這可能是因為 Agent Platform 推論服務向 [Google Front End 服務](https://docs.cloud.google.com/docs/security/infrastructure/design.md.txt#google-frontend-service)註冊，該服務會將連線從用戶端 Proxy 至 Agent Platform Inference API。

如果 Google Front End 服務在 10 分鐘內未收到 API 的回應，便會逾時連線，並向用戶端傳回 500 HTTP 回應代碼。

**解決方法**

如要解決這個問題，您可以嘗試下列任一方法；

- 增加運算節點，或變更機器類型。
- 編寫推論容器，定期傳送 102 HTTP 回應代碼。這會重設 Google Front End 服務上的 10 分鐘計時器。

### 專案已連結至 VPC

**問題**

部署端點時，您可能會看到類似下列的錯誤訊息，表示您的 Agent Platform 端點先前已使用 Virtual Private Cloud 網路，且資源未妥善清理。

    Currently only one VPC network per user project is supported. Your project is
    already linked to
    "projects/YOUR_SHARED_VPC_HOST_PROJECT/global/networks/YOUR_SHARED_VPC_NETWORK".
    To change the VPC network, please undeploy all Agent Platform deployment
    resources, delete all endpoint resources, and then retry creating resources in
    30 mins.

**解決方法**

如要解決這個問題，請嘗試在 Cloud Shell 中執行這個指令。

    gcloud services vpc-peerings delete \
        --service=servicenetworking.googleapis.com \
        --network=YOUR_SHARED_VPC_NETWORK \
        --project=YOUR_SHARED_VPC_HOST_PROJECT

這會手動將舊的 VPC 網路與 Service Networking VPC 中斷連線。

### 未預期的部署失敗或端點刪除

**問題**

模型部署意外失敗、端點被發現已刪除，或先前部署的模型變成未部署狀態。

您的帳單帳戶可能無效。如果帳戶長時間保持無效，與您帳戶相關聯的專案中的某些資源可能會被移除。例如，您的端點與模型可能會被刪除。已移除的資源無法復原。

**解決方法**

如要解決這個問題，您可以嘗試下列方法：

- [驗證專案的帳單狀態](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt)。
- [聯絡 Cloud Billing 支援團隊](https://docs.cloud.google.com/support/billing)，請求協助處理帳單問題。

詳情請參閱[帳單問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/billing-questions.md.txt)。

## Agent Platform 自訂服務帳戶問題

本節說明使用服務帳戶時，若遇到問題可能對您有幫助的疑難排解步驟。

### 模型部署因服務帳戶 `serviceAccountAdmin` 錯誤而失敗

**問題**

您的模型部署失敗，並出現類似下列的錯誤：

`
Failed to deploy model MODEL_NAME to
endpoint ENDPOINT_NAME due to the error: Failed to add IAM policy binding.
Please grant SERVICE_ACC_NAME@gcp-sa-aiplatform.iam.gserviceaccount.com the
iam.serviceAccountAdmin role on service account
vertex-prediction-role@PROJECT_INFO.iam.gserviceaccount.com
`

**解決方法**

這個錯誤表示您的自訂服務帳戶可能未正確設定。如要建立具有正確 IAM 權限的自訂服務帳戶，請參閱[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt#configure)。

### 使用自訂服務帳戶時無法擷取身分識別 token

**問題**

使用自訂服務帳戶時，在單一複本上執行的訓練工作無法連線至 Compute Engine 中繼資料服務，進而無法擷取 token。

您會看到類似下列的錯誤：

    Failed to refresh jwt, retry number 0: ("Failed to retrieve http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=...&format=full
    from the Google Compute Engine Metadata service. Status: 404 Response:
    \nb'Not Found\n'", <google.auth.transport.requests._Response object at
    0x7fb19f058c50>)

**解決方法**

如要使用自訂服務帳戶擷取身分識別 token，您必須使用 [iamcredentials.googleapis.com](https://docs.cloud.google.com/iam/docs/reference/credentials/rest/v1/projects.serviceAccounts/generateIdToken.md.txt)。

## 自訂訓練模型

本節說明使用自訂訓練模型時，若遇到問題可能對您有幫助的疑難排解步驟。

### 自訂訓練問題

自訂訓練期間可能發生下列問題。這些問題適用於 [`CustomJob` 與 `HyperparameterTuningJob` 資源，包括由 `TrainingPipeline` 資源建立的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods)。

#### 錯誤代碼：400

**問題**

您會遇到下列錯誤：

```
400 Machine type MACHINE_TYPE is not supported.
```

如果所選機器類型不支援 Gemini Enterprise Agent Platform 訓練，或所選區域中沒有特定資源，您可能會看到這則錯誤訊息。

**解決方法**

請只在適當的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)中使用[可用的機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。

#### 複本以非零狀態碼結束

**問題**

在[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)期間，任何工作站的錯誤都會導致訓練失敗。

**解決方法**

如要查看工作站的堆疊追蹤，請[在 Google Cloud 控制台中查看自訂訓練記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline#monitor)。

請查看其他疑難排解主題以修正常見錯誤，然後建立新的 `CustomJob`、`HyperparameterTuningJob` 或 `TrainingPipeline` 資源。在許多情況下，錯誤代碼是訓練程式碼中的問題所致，而非 Agent Platform 服務的問題。如要判斷是否屬於這種情況，您可以在本機或 [Compute Engine](https://docs.cloud.google.com/compute/docs.md.txt) 上執行訓練程式碼。

#### 複本記憶體不足

**問題**

訓練虛擬機器 (VM) 執行個體在訓練期間記憶體不足時，可能會發生錯誤。

**解決方法**

您可以在 Google Cloud 控制台中查看訓練 VM 的記憶體用量。

即使您收到這個錯誤，VM 的記憶體用量也可能未達到 100%，因為 VM 上執行的訓練應用程式以外的服務也會消耗資源。對於記憶體較少的[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#specifying_machine_types)，其他服務可能會消耗相對較大比例的記憶體。例如，在 `n1-standard-4` VM 上，服務最多可能消耗 40% 的記憶體。

您可以最佳化訓練應用程式的記憶體消耗量，或選擇記憶體較大的機器類型。

#### 區域中的資源不足

**問題**

您在某個區域中遇到缺貨問題。

**解決方法**

Agent Platform 使用 Compute Engine 資源訓練您的模型。如果某個區域中的特定 CPU 或 GPU 的 Compute Engine 已達容量上限，Agent Platform 便無法排程您的工作負載。這個問題與您的專案配額無關。

達到 Compute Engine 容量上限時，Agent Platform 會自動重試您的 `CustomJob` 或 `HyperparameterTuningJob`，最多三次。如果所有重試都失敗，工作便會失敗。

缺貨通常發生在使用 GPU 時。如果您在使用 GPU 時遇到這個錯誤，請嘗試切換至不同的 [GPU 類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#specifying_gpus)。如果可以使用其他區域，請嘗試在不同的區域中訓練。

#### 存取其他 Google Cloud 服務時發生權限錯誤

如果您從訓練程式碼存取其他 Google Cloud 服務時遇到權限錯誤（例如：`google.api_core.exceptions.PermissionDenied: 403`），可能是下列其中一個問題：

- **問題**


  執行程式碼的服務代理或服務帳戶（專案的 Gemini Enterprise Agent Platform 自訂程式碼服務代理，或[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)）沒有必要的權限。

  **解決方法**


  瞭解如何[授予 Gemini Enterprise Agent Platform 自訂程式碼服務代理權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#grant_service_agents_access_to_other_resources)，或[設定具有必要權限的自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account#configure)。
- **問題**


  執行程式碼的服務代理或服務帳戶確實具有必要的權限，但您的程式碼嘗試存取錯誤專案中的資源。如果錯誤訊息參照的專案 ID 以 `-tp` 結尾，這個問題的可能性尤其高。

  **解決方法**


  由於 Agent Platform 執行訓練程式碼的方式，如果您未在程式碼中明確指定專案 ID 或專案編號，這個問題可能會在不經意間發生。

  瞭解如何透過[指定專案 ID 或專案編號](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#other-services)修正這個問題。
- **問題**


  您的 Vertex AI Training 工作使用本機資料時執行成功，但使用 Cloud Storage 的資料時卻失敗。

  **解決方法**


  請將 `storage.buckets.create` 權限新增至專案的 Vertex AI 自訂程式碼服務代理角色。


  瞭解如何透過[將特定角色新增至 Agent Platform 的服務代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#grant_service_agents_access_to_other_resources)修正這個問題。

#### 使用 Cloud Storage FUSE 時發生效能問題

**問題**

[Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse) 工作執行緩慢。

**解決方法**

請參閱[將 Cloud Storage 做為已掛接的檔案系統使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/cloud-storage-file-system.md.txt#perf-guidelines)中的「效能最佳化指南」。

#### 搭配 VPC Service Controls 使用 KFP 時，`pip install` 失敗

**問題**

您會看到下列錯誤：

    ModuleNotFoundError: No module named MODULE_NAME. WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'ConnectTimeoutError(&lt;pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f70250bac10&gt;, 'Connection to pypi.org timed out. (connect timeout=15)')': /simple/nltk/

**解決方法**

VPC Service Controls 服務周邊會封鎖 Agent Platform 存取網際網路上的第三方 API 與服務。如要安裝套件，請使用 [packageUris](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#PythonPackageSpec.FIELDS.package_uris)，從 Cloud Storage 值區安裝相依性。如需使用這種技術的一般討論，請參閱 [搭配 Agent Platform 使用 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt#use-custom-containers)中的「使用自訂容器」。

#### 內部錯誤

**問題**

您的訓練因系統錯誤而失敗。

**解決方法**

這個問題可能是暫時性的；請嘗試重新提交 `CustomJob`、`HyperparameterTuningJob` 或 `TrainingPipeline`。如果錯誤持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。

#### 使用自訂容器映像檔時發生錯誤代碼 500

**問題**

您在記錄中看到 500 錯誤。

**解決方法**

這類錯誤很可能是自訂容器映像檔的問題，而非 Agent Platform 錯誤。

#### 部署至端點時，服務帳戶無法存取 Cloud Storage 值區

**問題**

嘗試將模型部署至端點，且服務帳戶沒有相關 Cloud Storage 值區的 [`storage.objects.list`](https://docs.cloud.google.com/storage/docs/access-control/iam-permissions.md.txt#object_permissions) 存取權時，您可能會看到下列錯誤：

    custom-online-prediction@TENANT_PROJECT_ID.iam.gserviceaccount.com
    does not have storage.objects.list access to the Cloud Storage bucket.

根據預設，部署模型的自訂容器使用的服務帳戶沒有存取 Cloud Storage 值區的權限。

**解決方法**

如要解決這個問題，請嘗試下列其中一種方法：

- 上傳模型時，將您嘗試存取的檔案複製到[模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#artifacts)中。Gemini Enterprise Agent Platform 會將檔案複製到預設服務帳戶有存取權的位置，與所有其他模型構件類似。

- 在容器建置程序中，將檔案複製到容器中。

- 指定[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。

## Agent Platform Neural Architecture Search

### 已知問題

- 取消 NAS 工作後，主要工作（父項）會停止，但部分子項試驗仍會顯示 **Running** 狀態。在這種情況下，請忽略顯示 **Running** 的子項試驗狀態。試驗已停止，但 UI 仍會顯示 **Running** 狀態。只要主要工作已停止，您就不會被收取額外費用。
- 在訓練器中回報獎勵後，請等待 10 分鐘（睡眠），再讓試驗工作結束。
- 使用 Cloud Shell 執行 `TensorBoard` 時，產生的輸出連結可能無法運作。在這種情況下，請記下連接埠編號，使用 **Web Preview** 工具，並選取正確的連接埠編號以顯示圖表。

  存取 `Web Preview` 工具：

  ![A feature attribution chart for one predicted bike ride duration.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/web_preview.png)
- 如果您在訓練器記錄中看到類似下列的錯誤訊息：

      gcsfuse errors: fuse: writeMessage: no such file or directory [16 0 0 0 218 255 255 255 242 25 111 1 0 0 0 0]

  請使用記憶體較大的機器，因為 OOM 狀況導致這個錯誤。
- 如果您的自訂訓練器找不到工作目錄 `job-dir` FLAG，請改用底線匯入 `job_dir`，而非連字號。tutorial-1 中的附註對此有說明。

- *訓練期間發生 NaN 錯誤*
  訓練工作中可能發生 NaN 錯誤，例如 `NaN : Tensor had NaN values`。對於建議的架構，學習率可能過大。詳情請參閱[記憶體不足 (OOM) 與學習率相關錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#oom_error)。

- *訓練期間發生 OOM 錯誤*
  訓練工作中可能發生 OOM（記憶體不足）錯誤。批次大小可能超過加速器記憶體。詳情請參閱[記憶體不足 (OOM) 與學習率相關錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#oom_error)。

- *Proxy-task 模型選取控制器工作停止*
  在極少數情況下，Proxy-task 模型選取控制器工作停止時，您可以依照[這些步驟](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#resume_model_selection)繼續執行工作。

- *Proxy-task 搜尋控制器工作停止*
  在極少數情況下，Proxy-task 搜尋控制器工作停止時，您可以依照[這些步驟](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#resume_proxy_task_search)繼續執行工作。

- *服務帳戶沒有存取 Artifact Registry 或值區的權限。*
  如果您收到類似下列的錯誤：`Agent Platform Service Agent service-123456789@gcp-sa-aiplatform-cc.iam.gserviceaccount.com does not have permission to access Artifact Registry repository projects/my-project/locations/my-region/repositories/nas`，或類似的值區存取錯誤，請在專案中授予這個服務帳戶 Storage Editor 角色。

## Agent Platform Feature Store

本節說明使用 [Gemini Enterprise Agent Platform 上的 Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) 時，若遇到問題可能對您有幫助的疑難排解步驟。

### 傳送串流擷取或線上服務請求時發生 `Resource not found` 錯誤

**問題**

設定 featurestore、實體類型或特徵資源之後，資源需要一段時間才會傳播至 `FeaturestoreOnlineServingService` 服務。有時，這種傳播延遲可能會在您建立資源後立即提交串流擷取或線上服務請求時，導致 `resource not found` 錯誤。

**解決方法**

如果您收到這個錯誤，請等待幾分鐘後再試一次請求。

### 批次擷取成功，但新建立特徵的線上服務請求傳回空值

**問題**

僅就新建立的特徵而言，特徵需要一段時間才會傳播至 `FeaturestoreOnlineServingService` 服務。特徵與值確實存在，但需要時間傳播。這可能會導致線上服務請求傳回空值。

**解決方法**

如果您確實遇到這種不一致的情況，請等待幾分鐘後再試一次線上服務請求。

### 線上服務節點的 CPU 使用率偏高

**問題**

線上服務節點的 CPU 使用率偏高。

**解決方法**

如要緩解這個問題，您可以手動增加節點數量來增加線上服務節點的數量，或啟用自動擴充。請注意，即使啟用自動擴充，新增或移除節點時，Agent Platform Feature Store 仍需要時間重新平衡資料。如需如何隨時間查看特徵值分佈指標的資訊，請參閱[查看特徵值指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt#view-statistics)。

### 最熱門的線上服務節點的 CPU 使用率偏高

**問題**

如果最熱門節點的 CPU 使用率偏高，您可以增加服務節點的數量，或將實體存取模式變更為偽隨機。

**解決方法**

將實體存取模式設為偽隨機，可以緩解因頻繁存取 featurestore 中位置相近的實體而導致的高 CPU 使用率。如果兩種解決方法都無效，請實作用戶端快取，避免重複存取相同的實體。

### QPS 偏低時，線上服務延遲偏高

**問題**

低 QPS 下的不活動或低活動期間，可能會導致部分伺服器端快取過期。當流量以正常或較高的 QPS 恢復流向線上服務節點時，可能會導致高延遲。

**解決方法**

如要緩解這個問題，您需要傳送至少 5 QPS 的人工流量，讓連線保持活動狀態。

### 批次擷取工作在六小時後失敗

**問題**

批次擷取工作可能會失敗，因為讀取工作階段會在六小時後過期。

**解決方法**

如要避免逾時，請增加工作站數量，以便在六小時的時間限制內完成擷取工作。

### 匯出特徵值時發生 `Resource exceeded` 錯誤

**問題**

如果匯出工作超出內部配額，匯出大量資料可能會失敗並出現資源超出錯誤。

**解決方法**

如要避免這個錯誤，您可以設定時間範圍參數 `start_time` 與 `end_time`，一次處理較少量的資料。如需提供歷史特徵資料的資訊，請參閱[提供歷史特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features.md.txt)。

## Agent Platform Vizier

使用 Agent Platform Vizier 時，您可能會遇到下列問題。

#### 內部錯誤

**問題**

內部錯誤發生在系統錯誤時。

**解決方法**

可能是暫時性的。請嘗試重新傳送請求，如果錯誤持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。

### 使用 Agent Platform 的服務帳戶角色時發生權限錯誤

**問題**

搭配 Agent Platform 使用服務帳戶角色時，您會遇到一般權限錯誤。

這些錯誤可能出現在 Cloud Logging 的產品元件記錄或稽核記錄中。它們也可能以任何組合出現在受影響的專案中。

這些問題可能由下列其中一項或兩項原因造成：

- 在應使用 `Service Account User` 角色時使用了 `Service Account Token Creator` 角色，或反之亦然。這些角色會在服務帳戶上授予不同的權限，無法互換。如要瞭解 `Service Account Token Creator` 與 `Service Account User` 角色之間的差異，請參閱[服務帳戶角色](https://docs.cloud.google.com/iam/docs/service-account-permissions.md.txt#roles)。

- 您已跨多個專案授予服務帳戶權限，根據預設，這是不允許的。

**解決方法**

如要解決這個問題，請嘗試下列其中一項或多項：

- 判斷需要 `Service Account Token Creator` 還是 `Service Account User` 角色。詳情請參閱您使用的 Agent Platform 服務的 IAM 說明文件，以及您使用的任何其他產品整合。

- 如果您已跨多個專案授予服務帳戶權限，請確認未強制執行 [`iam.disableCrossProjectServiceAccountUsage`](https://docs.cloud.google.com/iam/docs/attach-service-accounts.md.txt#enabling-cross-project)，藉此啟用跨專案附加服務帳戶。如要確認未強制執行 `iam.disableCrossProjectServiceAccountUsage`，請執行下列指令：

  ```
  gcloud resource-manager org-policies disable-enforce \
    iam.disableCrossProjectServiceAccountUsage \
    --project=PROJECT_ID
  ```
