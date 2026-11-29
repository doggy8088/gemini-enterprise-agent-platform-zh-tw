---
title: "管理中繼資料"
original_title: "Manage Metadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何透過修改執行個體的中繼資料鍵值組，管理部分 Gemini Enterprise Agent Platform Workbench 執行個體功能。

## 中繼資料鍵

如需瞭解各項功能及其對應的中繼資料鍵，請參閱下表。

| 功能 | 說明 | 中繼資料鍵 | 接受的值與預設值 |
|---|---|---|---|
| 在容器映像檔上啟用 Cloud Storage FUSE | 將 `/dev/fuse` 掛載到容器，並在容器上啟用 `gcsfuse`。 | `container-allow-fuse` | - `true`：啟用 Cloud Storage FUSE。 - `false`（預設值）：不啟用 Cloud Storage FUSE。 |
| nbconvert | 可讓您將筆記本匯出並下載為其他檔案類型。 | `notebook-disable-nbconvert` | - `true`：關閉 nbconvert。 - `false`（預設值）：啟用 nbconvert。 |
| 刪除至垃圾桶 | 在 JupyterLab 中刪除檔案時，使用作業系統的垃圾桶行為。 | `notebook-enable-delete-to-trash` | - `true`：啟用刪除至垃圾桶。 - `false`（預設值）：使用預設的 JupyterLab 行為。 |
| Managed Service for Apache Spark | 可存取 Managed Service for Apache Spark 核心。如需更多資訊，請參閱[建立已啟用 Managed Service for Apache Spark 的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-dataproc-enabled.md.txt)。 | `disable-mixer` | - `true`：關閉 Managed Service for Apache Spark 核心的存取權。 - `false`（預設值）：啟用 Managed Service for Apache Spark 核心的存取權。 |
| BigQuery | 啟用 BigQuery JupyterLab 外掛程式，提供資料集探索工具、SQL 查詢編輯器，以及 JupyterLab 中的查詢記錄。 | `disable-bigquery` | - `true`：關閉 BigQuery JupyterLab 外掛程式。 - `false`（預設值）：啟用 BigQuery JupyterLab 外掛程式。 |
| 閒置關機 | 啟用閒置關機。如需更多資訊，請參閱[閒置關機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt)。 | `idle-timeout-seconds` | 代表閒置時間（以秒為單位）的整數。預設值為 `10800` 秒（180 分鐘）。 |
| 客體屬性 | 啟用客體屬性。執行閒置關機時需要此設定。如需更多資訊，請參閱[執行閒置關機的必要條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt#requirements)。 | `enable-guest-attributes` | - `true`（預設值）：啟用客體屬性。 - `false`：關閉客體屬性。 |
| 已排定的 OS 修補程式 | 排定執行個體的自動 OS 更新。這會啟用 Debian 的 [unattended upgrade service](https://wiki.debian.org/UnattendedUpgrades)，且僅適用於以 VM 為基礎的映像檔。 | `install-unattended-upgrades` | - `true`：開啟自動 OS 更新。 - `false`（預設值）：關閉自動 OS 更新。 |
| 自訂 Jupyter 使用者 | 指定預設 Jupyter 使用者的名稱。此設定會決定筆記本資料夾的名稱。例如，您可以將目錄從預設的 `/home/jupyter/` 目錄變更為 `/home/CUSTOM_NAME`。此中繼資料鍵不會影響執行個體的存取權。 | `jupyter-user` | 字串。預設值為 `jupyter`。 |
| 檔案下載 | 可讓您從 JupyterLab 下載檔案。 | `notebook-disable-downloads` | - `true`：關閉檔案下載。 - `false`（預設值）：啟用檔案下載。 |
| Root 存取權 | 啟用 root 存取權。 | `notebook-disable-root` | - `true`：關閉 root 存取權。 - `false`（預設值）：啟用 root 存取權。 |
| 終端機存取權 | 啟用終端機存取權。 | `notebook-disable-terminal` | - `true`：關閉終端機存取權。 - `false`（預設值）：啟用終端機存取權。 |
| 已排定的升級 | 排定執行個體的自動升級。 | `notebook-upgrade-schedule` | 您設定的每週或每月排程，採用 [unix-cron 格式](https://man7.org/linux/man-pages/man5/crontab.5.html)，例如 `00 19 * * MON` 表示每週一格林威治標準時間（GMT）19:00 執行。此功能預設為關閉。如要停用此功能或保持關閉，請在設定中省略 `notebook-upgrade-schedule` 中繼資料鍵，或將其值設為空字串（`""`）。 |
| 啟動後指令碼 | 在其他啟動指令碼完成後執行自訂指令碼。如需瞭解執行順序，請參閱[啟動指令碼執行順序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt#startup-script-order)。 | `post-startup-script` | Cloud Storage 中啟動後指令碼的 URI，例如：`gs://bucket/hello.sh`。此功能預設為關閉。 |
| 啟動後指令碼行為 | 定義啟動後指令碼的執行時機與方式。 | `post-startup-script-behavior` | - `run_once`（預設值）：在建立或升級執行個體後執行一次啟動後指令碼。 - `run_every_start`：每次啟動後執行啟動後指令碼。 - `download_and_run_every_start`：每次啟動後，先從來源重新下載啟動後指令碼，再執行指令碼。 |
| 回報事件健康狀態 | 每 30 秒檢查一次 VM 指標的健康狀態。 | `report-event-health` | - `true`（預設值）：啟用事件健康狀態回報。 - `false`：關閉事件健康狀態回報。 |
| 啟用 JupyterLab 4 或切換至 JupyterLab 3 | 啟用 JupyterLab 3。JupyterLab 4 預設為啟用。 | `enable-jupyterlab4` | - `true`（預設值）：啟用 JupyterLab 4。 - `false`：啟用 JupyterLab 3。 |
| Antigravity CLI | 在使用 Debian 12（`workbench-instances-2603`）或更新版本映像檔的執行個體上，開啟 [Antigravity CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt) 及其啟動器圖示、筆記本技能、外掛程式與 `%%agy` 儲存格魔法。執行個體啟動時會套用此值。 | `enable-antigravity` | - `true`（新執行個體的預設值）：開啟 Antigravity CLI。 - `false`：關閉 Antigravity CLI。 |

## 啟動指令碼執行順序

如果您的 Agent Platform Workbench 執行個體使用多個啟動指令碼，執行順序如下：

1. `startup-script`：在初始啟動後的每次啟動期間最先執行。
2. `startup-script-url`：在初始啟動後的每次啟動期間第二個執行。
3. `workbench-startup-scripts`：在 Compute Engine 啟動指令碼（`startup-script` 與 `startup-script-url`）完成後執行。
4. `post-startup-script`：在 `workbench-startup-scripts` 完成後執行。

請注意，對於 `post-startup-script` 中繼資料鍵，您必須以 Cloud Storage URI 提供指令碼。您無法直接將指令碼內容作為值提供。

## 由 Compute Engine 管理的中繼資料

部分中繼資料鍵由 Compute Engine 預先定義。如需更多資訊，請參閱[預先定義的中繼資料鍵](https://docs.cloud.google.com/compute/docs/metadata/predefined-metadata-keys)。

## 受保護的中繼資料鍵

部分中繼資料鍵僅保留供系統使用。如果您為這些中繼資料鍵指派值，新值將會被系統值覆寫。

保留的中繼資料鍵包括但不限於：

- `agent-health-check-interval-seconds`
- `agent-health-check-path`
- `cos-update-strategy`
- `custom-container-image`
- `custom-container-payload`
- `data-disk-uri`
- `dataproc-allow-custom-clusters`
- `dataproc-cluster-name`
- `dataproc-configs`
- `dataproc-default-subnet`
- `dataproc-locations-list`
- `dataproc-machine-types-list`
- `dataproc-notebooks-url`
- `dataproc-region`
- `dataproc-service-account`
- `disable-check-xsrf`
- `euc-enabled`
- `framework`
- `generate-diagnostics-bucket`
- `generate-diagnostics-file`
- `generate-diagnostics-options`
- `google-logging-enabled`
- `image-url`
- `install-monitoring-agent`
- `install-nvidia-driver`
- `installed-extensions`
- `last_updated_diagnostic`
- `last_updated_diagnostics`
- `notebooks-api`
- `notebooks-api-version`
- `notebooks-examples-location`
- `notebooks-location`
- `proxy-backend-id`
- `proxy-byoid-url`
- `proxy-mode`
- `proxy-status`
- `proxy-url`
- `proxy-user-mail`
- `report-container-health`
- `report-event-url`
- `report-notebook-metrics`
- `report-system-health`
- `report-system-status`
- `resource-url`
- `restriction`
- `serial-port-logging-enable`
- `service-account-mode`
- `shutdown-script`
- `title`
- `use-collaborative`
- `user-data`
- `version`

## 使用特定中繼資料建立執行個體

您可以使用 Google Cloud 主控台、Google Cloud CLI、Terraform 或 Notebooks API，建立具有特定中繼資料的 Agent Platform Workbench 執行個體。

### 主控台

建立 Agent Platform Workbench 執行個體時，您可以在**進階選項**的**環境**區段中加入中繼資料。

![「環境」區段中的「加入中繼資料」按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/metadata-during-create.png)

### gcloud

建立 Agent Platform Workbench 執行個體時，您可以使用下列指令加入中繼資料：

```bash
gcloud workbench instances create INSTANCE_NAME --metadata=KEY=VALUE
```

### Terraform

如要加入中繼資料，請建立具有中繼資料鍵值組的資源。

<br />

如要瞭解如何套用或移除 Terraform 設定，請參閱[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      key = "value"
    }
  }
}
```

### Notebooks API

使用 [`instances.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create.md.txt) 方法搭配中繼資料值，管理對應的功能。

## 更新執行個體的中繼資料

您可以使用 Google Cloud 主控台、Google Cloud CLI、Terraform 或 Notebooks API，更新 Agent Platform Workbench 執行個體的中繼資料。

### 主控台

如要更新 Agent Platform Workbench 執行個體的中繼資料，請執行下列步驟：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在執行個體清單中，按一下要更新的執行個體名稱。

3. 在**執行個體詳細資料**頁面上，按一下**軟體與安全性**。

4. 在**中繼資料**區段中，更新要變更的中繼資料鍵值組。

5. 按一下**提交**。

### gcloud

您可以使用下列指令，更新 Agent Platform Workbench 執行個體上的中繼資料：

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=KEY=VALUE
```

### Terraform

您可以變更中繼資料鍵值組，以管理 Agent Platform Workbench 執行個體上的對應功能。

<br />

如要瞭解如何套用或移除 Terraform 設定，請參閱[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      key = "updated_value"
    }
  }
}
```

### Notebooks API

使用 [`instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt) 方法搭配中繼資料值，並在 `updateMask` 中加入 `gce_setup.metadata`，管理對應的功能。

## 從執行個體移除中繼資料

您可以使用 Google Cloud 主控台、Google Cloud CLI、Terraform 或 Notebooks API，從 Agent Platform Workbench 執行個體移除中繼資料。

### 主控台

如要從 Agent Platform Workbench 執行個體移除中繼資料，請執行下列步驟：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在執行個體清單中，按一下要修改的執行個體名稱。

3. 在**執行個體詳細資料**頁面上，按一下**軟體與安全性**。

4. 在**中繼資料**區段中，在要刪除的鍵值組右側，按一下**刪除**。

5. 按一下**提交**。

### gcloud

您可以使用下列指令，從 Agent Platform Workbench 執行個體移除中繼資料：

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=KEY
```

### Terraform

您可以移除中繼資料鍵值組，以管理 Agent Platform Workbench 執行個體的對應功能。

<br />

如要瞭解如何套用或移除 Terraform 設定，請參閱[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
    }
  }
}
```

### Notebooks API

使用 [`instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt) 方法，將中繼資料值設為空字串，並在 `updateMask` 中加入 `gce_setup.metadata`，移除對應的功能。
