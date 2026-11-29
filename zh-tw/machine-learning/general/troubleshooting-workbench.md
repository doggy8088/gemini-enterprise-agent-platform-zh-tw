---
title: "Workbench 疑難排解"
original_title: "Troubleshooting Workbench"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明使用 Gemini Enterprise Agent Platform Workbench 時，若遇到問題可能對您有幫助的疑難排解步驟。

另請參閱[Agent Platform 疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/troubleshooting.md.txt)，
瞭解使用 Gemini Enterprise Agent Platform 其他元件的協助。

如要篩選本頁內容，請點按主題：
<button value="any" default="">Any</button> <button value="instance">Agent Platform Workbench instances</button>

## Agent Platform Workbench 執行個體

本節說明 Agent Platform Workbench
執行個體的疑難排解步驟。

### 使用 AI 工具進行疑難排解

本節討論如何使用 AI 工具進行疑難排解；

#### 使用 Cloud Assistance 調查進行疑難排解

將 Agent Platform 與其他 Google Cloud 產品連線時，您可能會發現
[Gemini Cloud Assist 調查](https://docs.cloud.google.com/cloud-assist/investigations.md.txt)
有助於排解整合問題。它也可能加速
執行個體本身的疑難排解。Gemini Cloud Assist 讓您能從執行個體產生的指標與記錄中汲取洞察。

- 停止執行個體，並點按 `View in Compute Engine` 連結。
- 安裝 [Ops Agent](https://docs.cloud.google.com/stackdriver/docs/solutions/agents/ops-agent/installation.md.txt)（建議）。這需要幾分鐘時間
- 新增一個[自訂中繼資料](https://docs.cloud.google.com/compute/docs/metadata/setting-custom-metadata.md.txt)欄位 `notebook-enable-debug`，並將其設為 `true`
- 重新啟動執行個體並重現問題。
- 啟用並設定 Cloud Assist Investigations API。
- 建立一項新調查，並使用自然語言提示詞詳細描述問題。
- 在您輸入時，會出現一個對話框，建議要加入調查的資源。請檢視這份清單，並務必將執行個體加入為資源，以及這份[支援產品](https://docs.cloud.google.com/cloud-assist/investigations.md.txt#products)清單中的任何其他資源
- 開始調查並檢視結果。

#### 使用 Gemini CLI 對診斷檔案進行疑難排解

您可以利用 Cloud Assistance 調查的結果，進一步以 AI 驅動的方式調查執行個體的診斷檔案。

- 執行診斷工具，並指定一個 Cloud Storage 值區來上傳結果。

```bash
sudo /opt/deeplearning/bin/diagnostic_tool.sh [--repair] [--bucket=$BUCKET]
```

- 將診斷檔案下載至您的工作站，然後安裝並設定 [Gemini CLI](https://docs.cloud.google.com/gemini/docs/codeassist/gemini-cli.md.txt)。
- 啟動應用程式，然後描述您的問題。將 Cloud Assistance 調查得出的假設納入上下文。請模型使用自然語言提示詞讀取診斷檔案的內容，延伸這項調查。

### 連線並開啟 JupyterLab

本節說明連線並開啟
JupyterLab 的疑難排解步驟。

#### 點按 Open JupyterLab 後沒有反應

**問題**

點按 **Open JupyterLab** 後，沒有任何反應。

**解決方法**

請確認您的瀏覽器沒有封鎖自動開啟新分頁。
JupyterLab 會在新的瀏覽器分頁中開啟。

#### 無法存取 Agent Platform Workbench 執行個體的終端機

**問題**

如果您無法存取終端機，或在啟動器中找不到終端機視窗，
可能是因為您的 Agent Platform Workbench 執行個體沒有
啟用終端機存取功能。

**解決方法**

您必須建立一個新的 Agent Platform Workbench 執行個體，並啟用
**Terminal access** 選項。這個選項在執行個體建立後無法變更。

#### 開啟 JupyterLab 時出現 502 錯誤

**問題**

502 錯誤可能表示您的 Agent Platform Workbench 執行個體尚未就緒。

**解決方法**

等待幾分鐘，重新整理 Google Cloud 控制台的瀏覽器分頁，然後再試一次。

#### 筆記本沒有回應

**問題**

您的 Agent Platform Workbench 執行個體沒有執行儲存格，或看起來像是凍結了。

**解決方法**

先試著重新啟動核心：從頂部選單點按 **Kernel**，
再點按 **Restart Kernel**。如果沒有效果，您可以嘗試下列方法：

- 重新整理 JupyterLab 瀏覽器頁面。未儲存的儲存格輸出不會保留，因此您必須再次執行那些儲存格來重新產生輸出。
- [重設您的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart.md.txt#reset_your_instance)。

### 無法使用 SSH 連線至 Agent Platform Workbench 執行個體

**問題**

您無法透過終端機視窗使用 SSH 連線至您的執行個體。

Agent Platform Workbench 執行個體使用 [OS Login](https://docs.cloud.google.com/compute/docs/oslogin.md.txt)
來啟用 SSH 存取。建立執行個體時，Agent Platform Workbench 會將中繼資料鍵 `enable-oslogin` 設為 `TRUE`，依預設啟用
OS Login。如果
您無法使用 SSH 連線至執行個體，這個中繼資料鍵可能
需要設為 `TRUE`。

**解決方法**

不支援透過 Google Cloud 控制台連線至 Agent Platform Workbench 執行個體。如果您無法透過終端機視窗使用 SSH
連線至執行個體，請參閱以下內容：

如要將中繼資料鍵 `enable-oslogin` 設為 `TRUE`，請使用 Notebooks API 中的
[`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt)
方法，或 Agent Platform SDK 中的
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt)
指令。

### GPU 配額已超出

**問題**

您無法建立附帶 GPU 的 Agent Platform Workbench 執行個體。

**解決方法**

前往[查看配額頁面](https://console.cloud.google.com/quotas)，確認您專案中可用的 GPU 數量。
如果配額頁面上沒有列出 GPU，或您需要額外的 GPU 配額，
您可以申請提高 Compute Engine GPU 的配額。請參閱[申請
提高配額上限](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

### 建立 Agent Platform Workbench 執行個體

本節說明如何排解與建立 Agent Platform Workbench
執行個體相關的問題。

#### 執行個體無限期停留在待處理狀態，或卡在佈建狀態

**問題**

建立 Agent Platform Workbench 執行個體後，它無限期停留在
待處理狀態。序列記錄中可能會出現類似以下的錯誤：

```
Could not resolve host: notebooks.googleapis.com
```

如果您的執行個體卡在佈建狀態，可能是因為您的執行個體的私人網路設定無效。

**解決方法**

> [!TIP]
> **Tip:** 您可以[使用 `gcpdiag` 調查卡在佈建狀態的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#provisioning-stuck-gcpdiag)。

請依照[執行個體記錄顯示連線或逾時錯誤
一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#connection-errors-instances)中的步驟操作。

#### 無法在共用 VPC 網路內建立執行個體

**問題**

嘗試在共用 VPC 網路內建立執行個體時，出現
類似以下的錯誤訊息：

```
Required 'compute.subnetworks.use' permission for
'projects/network-administration/regions/us-central1/subnetworks/v'
```

**解決方法**

問題在於
[Notebooks 服務帳戶](https://docs.cloud.google.com/iam/docs/service-agents.md.txt#cloud-ai-platform-notebooks-service-account)
嘗試在沒有正確權限的情況下建立執行個體。


為了確保 Notebooks 服務帳戶擁有必要的
權限，確保 Notebooks 服務帳戶能在共用 VPC 網路內建立 Agent Platform Workbench 執行個體，

請您的管理員在主專案上，將
Compute Network User 角色（`roles/compute.networkUser`）
IAM 角色授予 Notebooks 服務帳戶。


**Important:** 您必須將這個角色授予 Notebooks 服務帳戶，*而不是*您的使用者帳戶。未能將角色授予正確的主體，可能導致權限錯誤。詳情請參閱[管理專案、資料夾與機構的存取權限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />


這個預先定義的角色包含

確保 Notebooks 服務帳戶能在共用 VPC 網路內建立 Agent Platform Workbench 執行個體所需的權限。如要查看確切的
必要權限，請展開 **Required permissions** 區段：


#### 必要權限

以下是確保 Notebooks 服務帳戶能在共用 VPC 網路內建立 Agent Platform Workbench 執行個體所需的權限：

- 使用子網路：`compute.subnetworks.use`


您的管理員也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)，將這些權限授予 Notebooks 服務帳戶。

#### 無法使用自訂容器建立 Agent Platform Workbench 執行個體

**問題**

在 Google Cloud 控制台中建立
Agent Platform Workbench 執行個體時，沒有使用自訂容器的選項。

**解決方法**

不支援為 Agent Platform Workbench 執行個體新增自訂容器，您也無法透過
Google Cloud 控制台新增自訂容器。

建議改為[新增 conda 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/add-environment.md.txt)，
而不是使用自訂容器。

您可以透過 [Notebooks
API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create) 為 Agent Platform Workbench 執行個體新增自訂容器，
但這項功能不受支援。

### 無法使用 Gemini CLI

**問題**

Gemini CLI 磚塊出現在 JupyterLab 啟動器中且能
成功開啟，但 Gemini 對提示詞沒有回應。

**解決方法**

管理員可能封鎖了 Gemini CLI 的存取權限。請參閱
[控制 Gemini CLI 的存取權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/gemini-cli#control-access)。

### 找不到 Mount shared storage 按鈕

**問題**

**Mount shared storage** 按鈕沒有出現在
JupyterLab 介面的 **File Browser** 分頁中。

**解決方法**

**Mount shared storage** 按鈕要在您的 Agent Platform Workbench 執行個體的 JupyterLab 介面中出現，需要 `storage.buckets.list` 權限。請您的管理員在專案上，將
`storage.buckets.list` 權限授予您
Agent Platform Workbench 執行個體的服務帳戶。

### 使用 Managed Service for Apache Spark 時出現 599 錯誤

**問題**

嘗試建立啟用 Managed Service for Apache Spark 的執行個體時，
出現類似以下的錯誤訊息：

```
HTTP 599: Unknown (Error from Gateway: [Timeout while connecting]
Exception while attempting to connect to Gateway server url.
Ensure gateway url is valid and the Gateway instance is running.)
```

**解決方法**

在您的 Cloud DNS 設定中，為
`*.googleusercontent.com` 網域新增一筆 Cloud DNS 記錄。

### 無法安裝第三方 JupyterLab 擴充功能

**問題**

嘗試安裝第三方 JupyterLab 擴充功能時，出現
`Error: 500` 訊息。

**解決方法**

Agent Platform Workbench
執行個體不支援第三方 JupyterLab 擴充功能。

### 無法編輯底層虛擬機器

**問題**

當您嘗試編輯 Agent Platform Workbench
執行個體的底層虛擬機器（VM）時，可能會收到類似以下的錯誤訊息：

    Current principal doesn't have permission to mutate this resource.

**解決方法**

發生這個錯誤是因為您無法透過 Google Cloud 控制台或 Compute Engine API 編輯執行個體的底層 VM。

如要編輯 Agent Platform Workbench 執行個體的底層 VM，請使用 Notebooks API 中的
[`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt)
方法，或 Agent Platform SDK 中的
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt)
指令

### 新增 conda 環境後 `pip` 套件無法使用

**問題**

新增以 conda 為基礎的核心後，您的 `pip` 套件無法使用。

**解決方法**

如要解決這個問題，請參閱
[新增 conda 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/add-environment.md.txt)，並嘗試
下列方法：

- 檢查您是否使用了 `DL_ANACONDA_ENV_HOME` 變數，且其中包含
  您的環境名稱。

- 檢查 `pip` 是否位於類似
  `opt/conda/envs/ENVIRONMENT/bin/pip` 的路徑。您可以執行
  `which pip` 指令取得路徑。

### 無法存取或複製單一使用者存取執行個體的資料

**問題**

具有單一使用者存取權限的執行個體上的資料無法存取。

對於設定為單一使用者存取的 Agent Platform Workbench 執行個體，
只有指定的單一使用者（擁有者）能存取執行個體上的資料。

**解決方法**

當您不是執行個體的擁有者，卻需要存取或複製資料時，請開立
支援案件。

### 意外關機

**問題**

您的 Agent Platform Workbench 執行個體意外關機。

**解決方法**

如果您的執行個體意外關機，可能是因為
啟動了[閒置關機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt)。

如果您啟用了閒置關機，執行個體會在指定的時間內沒有核心
活動時關機。例如，執行儲存格或將新
輸出列印至筆記本，都是會重設閒置逾時計時器的活動。
CPU 使用率不會重設閒置逾時計時器。

### 執行個體記錄顯示連線或逾時錯誤

**問題**

您的 Agent Platform Workbench 執行個體的記錄顯示連線或逾時錯誤。

**解決方法**

如果您在執行個體的記錄中發現連線或逾時錯誤，請確認
Jupyter 伺服器正在通訊埠 8080 上執行。請依照
[確認 Jupyter 內部 API 已啟用一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#verify-jupyter-internal-api)中的步驟操作。

如果您已關閉 `External IP` 且使用私人 VPC
網路，請確認您也已依照
[網路設定選項文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options)操作。
請考量以下事項：

- 您必須在 VPC 主專案中，於執行個體所在區域的所選子網路上啟用 Private Google Access。
  詳情請參閱
  [Private Google Access 文件](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt)。

- 如果您使用 Cloud DNS，執行個體必須能解析
  [網路設定選項文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options)中指定的必要 Cloud DNS 網域。
  如要驗證這一點，請依照
  [確認執行個體可解析必要 DNS 網域一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#resolve-dns-domains)中的步驟操作。

### 執行個體記錄顯示 'Unable to contact Jupyter API' 'ReadTimeoutError'

**問題**

您的 Agent Platform Workbench 執行個體記錄顯示類似以下的錯誤：

    notebooks_collection_agent. Unable to contact Jupyter API:
    HTTPConnectionPool(host=\'127.0.0.1\', port=8080):
    Max retries exceeded ReadTimeoutError(\"HTTPConnectionPool(host=\'127.0.0.1\', port=8080

**解決方法**

請依照
[執行個體記錄顯示連線或逾時錯誤一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#connection-errors-instances)中的步驟操作。
您也可以嘗試
[修改 Notebooks Collection Agent 指令碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#modify-notebooks-collection-agent)，
將 `HTTP_TIMEOUT_SESSION` 改為較大的值，
例如：`60`，以協助確認請求是因呼叫回應時間過長而失敗，還是所請求的 URL 無法連線。

### `docker0` 位址與 VPC 位址衝突

**問題**

根據預設，`docker0` 介面是以 `172.17.0.1/16` 的 IP 位址建立的。這可能與您 VPC 網路的 IP 位址衝突，導致執行個體無法連線至具有 `172.17.0.1/16` 位址的其他端點。

**解決方法**

您可以使用下列
[啟動後指令碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt)，並將啟動後指令碼行為設為 `run_once`，強制以不與您 VPC 網路衝突的 IP 位址建立 `docker0` 介面。

```bash
#!/bin/bash
# Wait for Docker to be fully started
while ! systemctl is-active docker; do
sleep 1
done
# Stop the Docker service
systemctl stop docker
# Modify /etc/docker/daemon.json
cat < /etc/docker/daemon.json
{
"bip": "CUSTOM_DOCKER_IP/16"
}
EOF
# Restart the Docker service
systemctl start docker
```

### 指定的保留不存在

**問題**

建立執行個體的操作出現 `Specified reservations do
not exist` 錯誤訊息。操作的輸出可能類似以下內容：

```json
{
  "name": "projects/PROJECT/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.notebooks.v2.OperationMetadata",
    "createTime": "2025-01-01T01:00:01.000000000Z",
    "endTime": "2025-01-01T01:00:01.000000000Z",
    "target": "projects/PROJECT/locations/LOCATION/instances/INSTANCE_NAME",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v2",
    "endpoint": "CreateInstance"
  },
  "done": true,
  "error": {
    "code": 3,
    "message": "Invalid value for field 'resource.reservationAffinity': '{  \"consumeReservationType\": \"SPECIFIC_ALLOCATION\",  \"key\": \"compute.googleapis.com/reservation-name...'. Specified reservations [projects/PROJECT/zones/ZONE/futureReservations/RESERVATION_NAME] do not exist.",
    "details": [
      {
        "@type": "type.googleapis.com/google.rpc.RequestInfo",
        "requestId": "REQUEST_ID"
      }
    ]
  }
}
```

**解決方法**

部分 Compute Engine 機器類型在建立時需要額外參數，
例如本機 SSD 或最低 CPU 平台。執行個體規格必須
包含這些額外欄位。

- Agent Platform Workbench 執行個體根據預設使用自動最低 CPU 平台。如果您的保留設定了特定平台，建立 Agent Platform Workbench 執行個體時需要相應設定 `min_cpu_platform`。
- Agent Platform Workbench 執行個體一律將本機 SSD 數量設為[依機器類型而定的預設值](https://docs.cloud.google.com/compute/docs/disks/local-ssd.md.txt#choose_number_local_ssds)。例如，`a2-ultragpu-1g` 一律有 1 個本機 SSD，而 `a2-highgpu-1g` 一律有 0 個本機 SSD。建立要供 Agent Platform Workbench 執行個體使用的保留時，您需要將本機 SSD 保留為其預設值。

## 實用程序

本節說明您可能會覺得實用的程序。

### 使用 SSH 連線至您的 Agent Platform Workbench 執行個體

在
[Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
或任何已安裝 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 的環境中，輸入下列
指令，即可使用 ssh 連線至您的執行個體。

```bash
gcloud compute ssh --project PROJECT_ID \
  --zone ZONE \
  INSTANCE_NAME -- -L 8080:localhost:8080
```

請替換下列內容：

- `PROJECT_ID`：您的專案 ID
- `ZONE`：您的執行個體所在的 Google Cloud 區域
- `INSTANCE_NAME`：您的執行個體名稱

您也可以開啟執行個體的
Compute Engine 詳細資料頁面，然後點按 **SSH** 按鈕，來連線至您的執行個體。

> [!TIP]
> **Tip:** 如果您無法使用 ssh 連線至執行個體，您可以[使用 `gcpdiag` 排解這個
> 問題](https://docs.cloud.google.com/compute/docs/troubleshooting/troubleshooting-ssh-errors#debug_ssh_issues_with_gcpdiag)

### 向 Inverting Proxy 伺服器重新註冊

如要將 Agent Platform Workbench 執行個體向
內部 Inverting Proxy 伺服器重新註冊，您可以從
[執行個體頁面](https://console.cloud.google.com/agent-platform/workbench/instances)停止並啟動 VM，
也可以[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
cd /opt/deeplearning/bin
sudo ./attempt-register-vm-on-proxy.sh
```

### 確認 Docker 服務狀態

如要確認 Docker 服務狀態，您可以[使用 ssh 連線至您的
Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo service docker status
```

### 確認 Inverting Proxy 代理程式正在執行

如要確認筆記本 Inverting Proxy 代理程式是否正在執行，
請[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)
，然後輸入：

```
# Confirm Inverting Proxy agent Docker container is running (proxy-agent)
sudo docker ps

# Verify State.Status is running and State.Running is true.
sudo docker inspect proxy-agent

# Grab logs
sudo docker logs proxy-agent
```

### 確認 Jupyter 服務狀態並收集記錄

如要確認 Jupyter 服務狀態，您可以[使用 ssh
連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo service jupyter status
```

如要收集 Jupyter 服務記錄：

```
sudo journalctl -u jupyter.service --no-pager
```

### 確認 Jupyter 內部 API 已啟用

Jupyter API 應一律在通訊埠 8080 上執行。您可以檢查執行個體的系統記錄中是否有類似以下的記錄來驗證：

```
Jupyter Server ... running at:
http://localhost:8080
```

如要確認 Jupyter 內部 API 已啟用，您也可以
[使用 ssh 連線至您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#ssh-connect)
，然後輸入：

```
curl http://127.0.0.1:8080/api/kernelspecs
```

您也可以測量 API 回應所需的時間，以防
請求花費過久：

    time curl -V http://127.0.0.1:8080/api/status
    time curl -V http://127.0.0.1:8080/api/kernels
    time curl -V http://127.0.0.1:8080/api/connections

如要在您的 Agent Platform Workbench 執行個體中執行這些指令，請開啟 JupyterLab，
並建立一個新終端機。

### 重新啟動 Docker 服務

如要重新啟動 Docker 服務，您可以從
[執行個體頁面](https://console.cloud.google.com/agent-platform/workbench/instances)停止並啟動 VM，
也可以[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo service docker restart
```

### 重新啟動 Inverting Proxy 代理程式

如要重新啟動 Inverting Proxy 代理程式，您可以從
[執行個體頁面](https://console.cloud.google.com/agent-platform/workbench/instances)停止並啟動 VM，
也可以[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo docker restart proxy-agent
```

### 重新啟動 Jupyter 服務

如要重新啟動 Jupyter 服務，您可以從
[執行個體頁面](https://console.cloud.google.com/agent-platform/workbench/instances)停止並啟動 VM，
也可以[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo service jupyter restart
```

### 重新啟動 Notebooks Collection Agent

Notebooks Collection Agent 服務會在背景執行一個 Python 程序，
用來確認 Agent Platform Workbench 執行個體核心服務的狀態。

如要重新啟動 Notebooks Collection Agent 服務，您可以從
[Google Cloud 控制台](https://console.cloud.google.com/agent-platform/workbench/instances)停止並啟動 VM，
也可以[使用 ssh 連線至
您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，然後輸入：

```
sudo systemctl stop notebooks-collection-agent.service
```

接著輸入：

```
sudo systemctl start notebooks-collection-agent.service
```

如要在您的 Agent Platform Workbench 執行個體中執行這些指令，請開啟 JupyterLab，
並建立一個新終端機。

### 修改 Notebooks Collection Agent 指令碼

> [!NOTE]
> **Note:** 除非有必要排解或解決執行個體的問題，否則請勿修改 Notebooks Collection Agent 指令碼。

如要存取並編輯指令碼，請在您的執行個體中開啟終端機，或[使用 ssh
連線至您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#ssh-connect)，
然後輸入：

```
nano /opt/deeplearning/bin/notebooks_collection_agent.py
```

編輯檔案後，請記得儲存。

接著，您必須
[重新啟動 Notebooks Collection Agent 服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#restart-notebooks-collection-agent)。

### 確認執行個體可解析必要的 DNS 網域

如要確認執行個體可解析必要的 DNS 網域，您可以
[使用 ssh 連線至您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt#ssh-connect)
，然後輸入：

    host notebooks.googleapis.com
    host *.notebooks.cloud.google.com
    host *.notebooks.googleusercontent.com
    host *.kernels.googleusercontent.com

或：

    curl --silent --output /dev/null "https://notebooks.cloud.google.com"; echo $?

如果執行個體已啟用 Managed Service for Apache Spark，您可以執行下列指令，確認執行個體
可解析 `*.kernels.googleusercontent.com`：

    curl --verbose -H "Authorization: Bearer $(gcloud auth print-access-token)" https://${PROJECT_NUMBER}-dot-${REGION}.kernels.googleusercontent.com/api/kernelspecs | jq .

如要在您的 Agent Platform Workbench 執行個體中執行這些指令，請開啟 JupyterLab，
並建立一個新終端機。

### 複製執行個體上的使用者資料

如要將執行個體使用者資料的副本
儲存在 Cloud Storage 中，請完成下列步驟。

> [!NOTE]
> **Note:** 您必須擁有執行個體的終端機存取權限。終端機存取權限是在建立執行個體時手動設定的。終端機存取設定在執行個體建立後無法變更。

#### 建立 Cloud Storage 值區（選用）

在您的執行個體所在的同一個專案中，建立一個
Cloud Storage 值區來儲存您的使用者資料。
如果您已有 Cloud Storage 值區，請略過這個步驟。

- 建立 Cloud Storage 值區：

  ```bash
  gcloud storage buckets create gs://BUCKET_NAME
  ```
  將 `BUCKET_NAME` 替換為符合[值區命名規定](https://docs.cloud.google.com/storage/docs/buckets.md.txt#naming)的值區名稱。

<br />

#### 複製您的使用者資料

1. 在您執行個體的
   JupyterLab 介面中，選取 **File \>
   New \> Terminal** 開啟終端機視窗。
   對於 Agent Platform Workbench 執行個體，您也可以改為
   [使用 SSH](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access.md.txt) 連線至執行個體的終端機。

2. 使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt)，將您的使用者資料複製
   至 Cloud Storage 值區。下列範例指令
   會將執行個體 `/home/jupyter/` 目錄中的所有檔案，
   複製至 Cloud Storage 值區中的一個目錄。

   ```sh
   gcloud storage cp /home/jupyter/* gs://BUCKET_NAMEPATH --recursive
   ```

   請替換下列內容：
   - `BUCKET_NAME`：您的 Cloud Storage 值區名稱
   - `PATH`：您要將檔案複製到的目錄路徑，例如：`/copy/jupyter/`

### 使用 gcpdiag 調查卡在佈建狀態的執行個體

> [!NOTE]
> **Note:** 搭配 Private Google Access 使用 Agent Platform 來存取 Google Cloud API，以及使用 Web Proxy 進行向外存取時，執行個體必須設定為針對 [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt) 文件所列網域中的任何主機名稱，繞過任何 Web Proxy 或其他網路流量檢查或篩選裝置（例如次世代防火牆）。

[`gcpdiag`](https://gcpdiag.dev)
是一套開放原始碼工具。它不是官方支援的 Google Cloud 產品。
您可以使用 `gcpdiag` 工具協助您找出並修正 Google Cloud
專案的問題。詳情請參閱
[GitHub 上的 gcpdiag 專案](https://github.com/GoogleCloudPlatform/gcpdiag/#gcpdiag---diagnostics-for-google-cloud-platform)。
這個 `gcpdiag` 運作手冊會調查 Agent Platform Workbench 執行個體卡在佈建狀態的潛在原因，包括下列領域：

- **Status**：檢查執行個體的目前狀態，確保它卡在佈建狀態，而不是已停止或啟用中。
- **Instance's Compute Engine VM boot disk image**：檢查執行個體是以自訂容器、官方 `workbench-instances` 映像檔、Deep Learning VM Images，還是可能導致執行個體卡在佈建狀態的不受支援映像檔建立的。
- **Custom scripts**：檢查執行個體是否使用了會變更預設 Jupyter 通訊埠或破壞相依性的自訂啟動或啟動後指令碼，這些都可能導致執行個體卡在佈建狀態。
- **Environment version**：透過檢查可升級性，確認執行個體是否使用最新環境版本。較早的版本可能導致執行個體卡在佈建狀態。
- **Instance's Compute Engine VM performance**：檢查 VM 的目前效能，確保它沒有因 CPU 使用率高、記憶體不足或磁碟空間問題而受損，這些問題都可能干擾正常運作。
- **Instance's Compute Engine serial port or
  system logging**：檢查執行個體是否有序列埠記錄，並分析這些記錄以確保 Jupyter 正在通訊埠 `127.0.0.1:8080` 上執行。
- **Instance's Compute Engine SSH and
  terminal access**：檢查執行個體的 Compute Engine VM 是否正在執行，讓使用者能以 SSH 連線並開啟終端機，確認 'home/jupyter' 的空間使用率低於 85%。如果沒有剩餘空間，這可能導致執行個體卡在佈建狀態。
- **External IP turned off**：檢查外部 IP 存取是否已關閉。不正確的網路設定可能導致執行個體卡在佈建狀態。

## Docker

您可以使用[執行 `gcpdiag` 的包裝函式](https://github.com/GoogleCloudPlatform/gcpdiag?tab=readme-ov-file#installation)，在
[Docker](https://www.docker.com/) 容器中啟動 `gcpdiag`。必須安裝 Docker 或
[Podman](https://podman.io/)。

1. 在您的本機工作站上複製並執行下列指令。

   ```console
   curl https://gcpdiag.dev/gcpdiag.sh >gcpdiag && chmod +x gcpdiag
   ```
2. 執行 `gcpdiag` 指令。

   ```console
   ./gcpdiag runbook vertex/workbench-instance-stuck-in-provisioning \
       --parameter project_id=PROJECT_ID \
       --parameter instance_name=INSTANCE_NAME \
       --parameter zone=ZONE
   ```
查看這個運作手冊的[可用參數](https://gcpdiag.dev/runbook/diagnostic-trees/vertex/workbench-instance-stuck-in-provisioning/#parameters)。

請替換下列內容：

- <var class="readonly" translate="no">PROJECT_ID</var>：包含該資源的專案 ID。
- <var class="readonly" translate="no">INSTANCE_NAME</var>：您專案中目標 Agent Platform Workbench 執行個體的名稱。
- <var class="readonly" translate="no">ZONE</var>：您的目標 Agent Platform Workbench 執行個體所在的區域。

實用旗標：

- `--universe-domain`：若適用，為代管該資源的 [Trusted Partner Sovereign Cloud](https://cloud.google.com/blog/products/identity-security/new-sovereign-controls-for-gcp-via-assured-workloads) 網域
- `--parameter` 或 `-p`：運作手冊參數

如需 `gcpdiag` 工具所有旗標的清單與說明，請參閱
[`gcpdiag` 使用說明](https://github.com/GoogleCloudPlatform/gcpdiag?tab=readme-ov-file#usage)。

### 使用服務帳戶角色搭配 Agent Platform 時的權限錯誤

**問題**

使用服務帳戶角色搭配 Agent Platform 時，您會收到一般權限錯誤。

這些錯誤可能出現在 Cloud Logging 的產品元件
記錄或稽核記錄中。它們也可能以任何組合形式出現在
受影響的專案中。

這些問題可能由下列一項或兩項原因造成：

- 在應該使用
  `Service Account User` 角色時，使用了 `Service Account Token Creator` 角色，或反之亦然。
  這些角色對服務帳戶授予的權限不同，且
  不可互換。如要瞭解
  `Service Account Token Creator` 與 `Service Account User` 角色之間的差異，請參閱
  [服務帳戶角色](https://docs.cloud.google.com/iam/docs/service-account-permissions.md.txt#roles)。

- 您已跨多個專案授予服務帳戶權限，
  而這在預設情況下是不允許的。

**解決方法**

如要解決這個問題，請嘗試下列一項或多項方法：

- 判斷需要的是 `Service Account Token Creator` 還是
  `Service Account User` 角色。如要進一步瞭解，請閱讀
  您正在使用的 Agent Platform
  服務的 IAM 文件，以及您正在使用的任何其他產品整合的文件。

- 如果您已跨多個專案授予服務帳戶權限，
  請確認未強制執行
  [`iam.disableCrossProjectServiceAccountUsage`](https://docs.cloud.google.com/iam/docs/attach-service-accounts.md.txt#enabling-cross-project)，
  以啟用服務帳戶跨專案附加。如要確保
  `iam.disableCrossProjectServiceAccountUsage`
  未被強制執行，請執行下列指令：

  ```
  gcloud resource-manager org-policies disable-enforce \
    iam.disableCrossProjectServiceAccountUsage \
    --project=PROJECT_ID
  ```
