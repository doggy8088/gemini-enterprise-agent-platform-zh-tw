---
title: "使用快照備份及還原資料"
original_title: "Restore Snapshot"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-snapshot"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何使用快照備份及還原
Gemini Enterprise Agent Platform Workbench 執行個體上的資料。

## 備份資料

若要備份 Agent Platform Workbench 執行個體上的資料，您可以
為底層 Compute Engine 虛擬機器 (VM) 資料磁碟建立快照。

您可以使用 Google Cloud 主控台、Google Cloud CLI 或 REST API
建立執行個體資料磁碟的快照：

### 主控台

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。

   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下執行個體名稱。

3. 在 **執行個體詳細資料** 頁面上，按一下 **在 Compute Engine 中查看**
   以開啟 **VM 詳細資料**。

4. 在 **其他磁碟** 部分，按一下資料磁碟的名稱。
   資料磁碟的名稱格式如下：
   `INSTANCE_NAME-data-workspace`。

5. 按一下 **建立快照**。

6. 在 **建立快照** 對話方塊中，按一下 **建立**。

Compute Engine 會建立資料磁碟的快照。

### gcloud

若要建立執行個體資料磁碟的快照，請使用
[`gcloud compute snapshots create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/snapshots/create.md.txt)
指令。


在使用下列任何指令資料之前，
請先完成以下替換：

- `SNAPSHOT_NAME`：快照的名稱
- `SOURCE_ZONE`：執行個體所在的區域
- `INSTANCE_NAME`：執行個體的名稱
- `STORAGE_LOCATION`：您要儲存快照的 [Cloud Storage 多區域](https://docs.cloud.google.com/storage/docs/bucket-locations#location-mr) 或 [Cloud Storage 區域](https://cloud.google.com/storage/docs/bucket-locations#location-r)。您只能指定一個儲存位置。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud compute snapshots create SNAPSHOT_NAME \
    --source-disk-zone=SOURCE_ZONE \
    --source-disk=INSTANCE_NAME-data-workspace \
    --storage-location=STORAGE_LOCATION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud compute snapshots create SNAPSHOT_NAME `
    --source-disk-zone=SOURCE_ZONE `
    --source-disk=INSTANCE_NAME-data-workspace `
    --storage-location=STORAGE_LOCATION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud compute snapshots create SNAPSHOT_NAME ^
    --source-disk-zone=SOURCE_ZONE ^
    --source-disk=INSTANCE_NAME-data-workspace ^
    --storage-location=STORAGE_LOCATION
```

<br />

### REST

若要建立執行個體資料磁碟的快照，請向 Compute Engine 的
[`snapshots.insert`](https://docs.cloud.google.com/compute/docs/reference/rest/v1/snapshots/insert.md.txt)
方法發出 `POST` 請求。


在使用下列任何請求資料之前，
請先完成以下替換：

- `DESTINATION_PROJECT_ID`：您要建立快照的專案 ID
- `SNAPSHOT_NAME`：快照的名稱
- `SOURCE_PROJECT_ID`：執行個體所在的專案 ID
- `SOURCE_ZONE`：執行個體所在的區域
- `INSTANCE_NAME`：執行個體的名稱
- `STORAGE_LOCATION`：您要儲存快照的 [Cloud Storage 多區域](https://docs.cloud.google.com/storage/docs/bucket-locations#location-mr) 或 [Cloud Storage 區域](https://cloud.google.com/storage/docs/bucket-locations#location-r)。您只能指定一個儲存位置。


HTTP 方法與網址：

```
POST https://compute.googleapis.com/compute/v1/projects/DESTINATION_PROJECT_ID/global/snapshots
```


請求 JSON 主體：

```
{
  "name": "SNAPSHOT_NAME",
  "sourceDisk": "projects/SOURCE_PROJECT_ID/zones/SOURCE_ZONE/disks/INSTANCE_NAME-data-workspace",
  "storageLocations": [
      "STORAGE_LOCATION"
  ],
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://compute.googleapis.com/compute/v1/projects/DESTINATION_PROJECT_ID/global/snapshots"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://compute.googleapis.com/compute/v1/projects/DESTINATION_PROJECT_ID/global/snapshots" | Select-Object -Expand Content
```

<br />

### 排定備份

> [!WARNING]
>
> **Preview
> --- Scheduled backups**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

您可以為 Workbench 執行個體設定一或多個備份排程，方法是
將 [資源政策](https://docs.cloud.google.com/compute/docs/reference/rest/v1/resourcePolicies.md.txt)
附加至資料磁碟。您可以附加多個資源政策，讓多個
備份排程同時生效。

您可以使用 Google Cloud CLI 或 REST API
建立已附加快照排程的執行個體：

### gcloud

若要建立已附加快照排程的執行個體，請使用 [`gcloud workbench
instances create`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create)
指令，並使用 `--data-disk-resource-policies` 旗標指定資源政策。


在使用下列任何指令資料之前，
請先完成以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱；必須以字母開頭，後接最多 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的區域
- `MACHINE_TYPE`：執行個體 VM 的 [機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)，例如：`n2d-standard-2`
- `REGION`：資源政策所在的區域
- `RESOURCE_POLICY`：要套用至資料磁碟的資源政策。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --machine-type=MACHINE_TYPE \
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --machine-type=MACHINE_TYPE `
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --machine-type=MACHINE_TYPE ^
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

<br />

### REST

若要建立已附加快照排程的執行個體，請使用
[`projects.locations.instances.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create.md.txt)
方法，並在您的
[`DataDisk`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances.md.txt#datadisk) 中設定 `resourcePolicies`。


在使用下列任何請求資料之前，
請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的區域
- `MACHINE_TYPE`：執行個體 VM 的 [機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)，例如：`n2d-standard-2`
- `REGION`：資源政策所在的區域
- `RESOURCE_POLICY`：要套用至資料磁碟的資源政策。


HTTP 方法與網址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances
```


請求 JSON 主體：

```
{
  "gce_setup": {
    "machine_type": "MACHINE_TYPE",
    "data_disks": [
      {
        "resource_policies": [
          "projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY"
        ]
      }
    ]
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances" | Select-Object -Expand Content
```

<br />

### 更新備份排程

您可以使用 Google Cloud CLI 或 REST API
新增、取代或更新現有執行個體上的備份排程。若要設定多個排程，
請在 `resourcePolicies` 清單中加入多個資源政策：

### gcloud

若要更新現有執行個體上的備份排程，請使用
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt)
指令，並使用 `--data-disk-resource-policies` 旗標指定資源政策。提供的資源政策清單
會完整取代現有清單。


在使用下列任何指令資料之前，
請先完成以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_ID`：執行個體的 ID
- `REGION`：資源政策所在的區域
- `RESOURCE_POLICY`：要套用至資料磁碟的資源政策。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --data-disk-resource-policies=projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY
```

<br />

### REST

若要更新現有執行個體上的備份排程，請向
[`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt)
方法發出 `PATCH` 請求，並將 `updateMask` 設為
`gceSetup.dataDisks.resourcePolicies`。提供的資源政策清單
會完整取代現有清單。


在使用下列任何請求資料之前，
請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_ID`：執行個體的 ID
- `REGION`：資源政策所在的區域
- `RESOURCE_POLICY`：要套用至資料磁碟的資源政策。


HTTP 方法與網址：

```
PATCH https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies
```


請求 JSON 主體：

```
{
  "gce_setup": {
    "data_disks": [
      {
        "resource_policies": [
          "projects/PROJECT_ID/regions/REGION/resourcePolicies/RESOURCE_POLICY"
        ]
      }
    ]
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies" | Select-Object -Expand Content
```

<br />

### 移除所有備份排程

您可以將資源政策設為空白清單，使用 Google Cloud CLI 或
REST API 移除現有執行個體上的所有備份排程：

### gcloud

若要移除現有執行個體上的所有備份排程，請使用
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt)
指令，並為 `--data-disk-resource-policies` 旗標
傳入空白值。這會移除執行個體上的所有生效排程。


在使用下列任何指令資料之前，
請先完成以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_ID`：執行個體的 ID


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --data-disk-resource-policies=
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --data-disk-resource-policies=
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances update INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --data-disk-resource-policies=
```

<br />

### REST

若要移除現有執行個體上的所有備份排程，請向
[`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt)
方法發出 `PATCH` 請求，並將 `updateMask` 設為
`gceSetup.dataDisks.resourcePolicies`，且 `resourcePolicies`
清單為空白。這會移除執行個體上的所有生效排程。


在使用下列任何請求資料之前，
請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_ID`：執行個體的 ID


HTTP 方法與網址：

```
PATCH https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies
```


請求 JSON 主體：

```
{
  "gce_setup": {
    "data_disks": [
      {
        "resource_policies": []
      }
    ]
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID?updateMask=gceSetup.dataDisks.resourcePolicies" | Select-Object -Expand Content
```

<br />

## 從快照還原資料

您可以使用快照還原執行個體上的資料。還原執行個體上的資料時，
Agent Platform Workbench 會刪除附加至執行個體的現有資料磁碟，根據快照
建立新的資料磁碟，並將新的資料磁碟附加至執行個體。

您可以使用 gcloud CLI 或 REST API
還原執行個體上的資料：

> [!CAUTION]
> **注意：** 還原快照僅支援從 Agent Platform Workbench 執行個體的資料磁碟建立的快照。還原從其他來源建立的快照，可能會導致執行個體運作異常。

### gcloud

若要還原執行個體上的資料，請使用
[`gcloud workbench instances restore`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/restore)
指令。


在使用下列任何指令資料之前，
請先完成以下替換：

- `INSTANCE_NAME`：執行個體的名稱
- `LOCATION`：執行個體所在的區域
- `SNAPSHOT_PROJECT_NAME`：快照所在的專案名稱
- `SNAPSHOT_NAME`：要還原的快照名稱


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances restore INSTANCE_NAME \
    --location=LOCATION \
    --snapshot-project=SNAPSHOT_PROJECT_NAME \
    --snapshot=SNAPSHOT_NAME
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances restore INSTANCE_NAME `
    --location=LOCATION `
    --snapshot-project=SNAPSHOT_PROJECT_NAME `
    --snapshot=SNAPSHOT_NAME
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證設定及專案設定。

```bash
gcloud workbench instances restore INSTANCE_NAME ^
    --location=LOCATION ^
    --snapshot-project=SNAPSHOT_PROJECT_NAME ^
    --snapshot=SNAPSHOT_NAME
```

<br />

### REST

若要還原執行個體上的資料，請向
[`projects.locations.instances.restore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore.md.txt)
方法發出 `POST` 請求。


在使用下列任何請求資料之前，
請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_ID`：執行個體的 ID
- `SNAPSHOT_ID`：要還原的快照 ID；如要取得快照的 ID，請使用 Compute Engine 的 [snapshots.get](https://docs.cloud.google.com/compute/docs/reference/rest/v1/snapshots/get.md.txt) 方法
- `SNAPSHOT_PROJECT_ID`：快照的專案 ID


HTTP 方法與網址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID:restore
```


請求 JSON 主體：

```
{
  "snapshot": {
    {
      "snapshotId": SNAPSHOT_ID,
      "projectId": SNAPSHOT_PROJECT_ID
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID:restore"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_ID:restore" | Select-Object -Expand Content
```

<br />

## 後續步驟

- [使用 Cloud Storage 備份及還原檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage)

- [將筆記本儲存至 GitHub](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/save-to-github.md.txt)
