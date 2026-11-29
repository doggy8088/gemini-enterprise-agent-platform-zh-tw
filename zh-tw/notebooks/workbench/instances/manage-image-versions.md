---
title: "管理映像檔版本"
original_title: "Manage image versions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions"
lastmod: "2026-11-20T00:24:58+00:00"
---

# 管理映像檔版本

本頁說明如何管理 Gemini Enterprise Agent Platform Workbench 執行個體的映像檔版本，
包括如何執行下列操作：

- 列出可用的映像檔名稱
- 使用特定映像檔名稱建立執行個體
- 在映像檔系列之間升級或遷移執行個體

如要瞭解版本編號規則、映像檔內容與生命週期，請參閱
[映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。

如要瞭解每個版本中的變更內容，請參閱
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)。

## VM 映像檔

本節說明如何列出可用的 VM 映像檔、在特定 VM 映像檔上建立執行個體，以及升級執行個體的 VM 映像檔。

### 列出可用的 VM 映像檔

VM 映像檔儲存在私人存放區中。如要列出可用的 VM 映像檔及其支援的設定，請使用 `gcloud workbench instances get-config` 或
`GetConfig` API。

### gcloud

```bash
gcloud workbench instances get-config --location=LOCATION
```

請將 `LOCATION` 替換為 Google Cloud 區域，例如 `us-central1`。

### cURL

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances:getConfig"
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您要擷取設定的區域。

### 使用特定 VM 映像檔建立執行個體

如要使用特定 VM 映像檔建立執行個體，請使用 gcloud CLI 或
Terraform。您可以指定映像檔系列以取得其最新的映像檔名稱，或
指定映像檔名稱以取得確切的版本。

### gcloud

```bash
# Using an image family
gcloud workbench instances create INSTANCE_NAME \
  --vm-image-project=cloud-notebooks-managed \
  --vm-image-family=IMAGE_FAMILY \
  --location=LOCATION

# Using a specific image name
gcloud workbench instances create INSTANCE_NAME \
  --vm-image-project=cloud-notebooks-managed \
  --vm-image-name=IMAGE_NAME \
  --location=LOCATION
```

請替換下列項目：

- `INSTANCE_NAME`：您的執行個體名稱。

- `IMAGE_FAMILY`：VM 映像檔系列，取自
  [映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)
  頁面。

- `LOCATION`：您要建立執行個體的區域。

- `IMAGE_NAME`：特定的映像檔名稱。如要尋找
  可用的映像檔名稱，請參閱
  [映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)，或執行
  `gcloud workbench instances get-config`。詳情請參閱
  [列出可用的 VM 映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt#retrieve-image-list)。

### Terraform

```terraform
resource "google_workbench_instance" "vm_instance" {
  # ... other configurations
  gce_setup {
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "IMAGE_FAMILY" # Or specify image name to get an exact version
    }
  }
  # ...
}
```

### 升級 VM 映像檔

根據預設，執行個體會升級至目前映像檔系列中的最新映像檔名稱。如要使用較舊的映像檔名稱，請使用特定映像檔名稱建立新的執行個體。

### gcloud

```bash
gcloud workbench instances upgrade INSTANCE_NAME --location=LOCATION
```

請替換下列項目：

- `INSTANCE_NAME`：您的執行個體名稱。
- `LOCATION`：您的執行個體所在的區域。

### Terraform

在 Terraform 設定中，於 `google_workbench_instance` 資源內設定 `vm_image` 區塊。

```terraform
resource "google_workbench_instance" "vm_instance" {
  # ... other configurations
  gce_setup {
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances-2603" # Or use name = "workbench-instances-2603-20240315-1800-rc0"
    }
  }
  # ...
}
```

如需瞭解如何使用特定版本建立執行個體，請參閱[建立特定版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version.md.txt#create-a-specific-version)。

### 跨映像檔系列升級

如要將執行個體變更為不同映像檔系列中的最新映像檔名稱（例如從 `workbench-instances` 變更為較新的 `workbench-instances-2603`），
請在升級期間指定目標映像檔系列。這是在不重建執行個體的情況下，變更主要版本之間受支援的途徑。

### gcloud

使用 `gcloud workbench instances upgrade` 搭配 `--image-family` 旗標，
指定目標映像檔系列。執行個體會升級至
指定系列中的最新映像檔。

```bash
gcloud workbench instances upgrade INSTANCE_NAME \
  --location=LOCATION \
  --image-family=projects/IMAGE_PROJECT/global/images/family/IMAGE_FAMILY
```

請替換下列項目：

- `INSTANCE_NAME`：您的執行個體名稱。
- `LOCATION`：您的執行個體所在的區域。
- `IMAGE_PROJECT`：代管映像檔系列的專案（例如 `cloud-notebooks-managed`）。
- `IMAGE_FAMILY`：目標映像檔系列的名稱（例如 `workbench-instances-2603`）。

例如，如要將執行個體升級至
`workbench-instances-2603` 系列中的最新映像檔：

```bash
gcloud workbench instances upgrade example-instance \
  --location=us-central1 \
  --image-family=projects/cloud-notebooks-managed/global/images/family/workbench-instances-2603
```

如果省略 `--image-family` 旗標，執行個體就會升級至
目前映像檔系列中的最新映像檔。
>
> > [!NOTE]
> > **注意：**使用 Terraform 跨映像檔系列升級不受支援。跨系列升級請使用 gcloud CLI。
>
## 自訂容器映像檔

Agent Platform Workbench 執行個體上的自訂容器遵循嚴格的循序發布模式，沒有任何映像檔分支或平行維護。系統會使用日期版本標記，該標記會與任何指定版本中用於管理 Agent Platform Workbench 執行個體上自訂容器的所有映像檔共用。版本標記的格式為 `YYYYMMDD-HHMM-rcX`。

[建立自訂容器式執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)說明如何建置與使用 Agent Platform Workbench 執行個體上的自訂容器。

### 主機映像檔

**映像檔系列：**`workbench-container-host`

容器主機使用 Google 的 Container Optimized OS (COS)。建立新的 Agent Platform Workbench 自訂容器執行個體時，無法指定版本。相反地，新執行個體會使用最新的 COS 映像檔做為容器主機。底層映像檔遵循 COS 的最新穩定版 OS 版本。請參閱 [Container-Optimized OS 版本資訊](https://docs.cloud.google.com/container-optimized-os/docs/release-notes.md.txt)。

## 自訂容器執行個體

本節涵蓋建立與升級使用自訂容器的執行個體。
如要建置自訂容器，請參閱
[使用自訂容器建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)。
如需瞭解基礎容器映像檔及其規格，請參閱
[映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。

### 使用自訂容器建立執行個體

如要使用自訂容器建立 Agent Platform Workbench 執行個體，請使用
gcloud CLI 或 Terraform。

### gcloud

```bash
gcloud workbench instances create INSTANCE_NAME \
  --project=PROJECT_ID \
  --location=ZONE \
  --container-repository=REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME \
  --container-tag=TAG
```

請替換下列項目：

- `INSTANCE_NAME`：您的執行個體名稱。

- `PROJECT_ID`：您要建立執行個體所在的 Google Cloud 專案。

- `ZONE`：您要建立執行個體所在的區域（例如 `us-central1-a`）。

- `REGION`：Artifact Registry 存放區所在的區域（例如 `us`）。

- `REPOSITORY_NAME`：您的 Artifact Registry 存放區名稱。

- `IMAGE_NAME`：特定的映像檔名稱。如要尋找
  可用的映像檔名稱，請參閱
  [映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)
  或執行 `gcloud workbench instances get-config`。詳情請參閱
  [列出可用的 VM 映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt#retrieve-image-list)。

- `TAG`：映像檔標記，例如 `latest`。

### Terraform

```terraform
resource "google_workbench_instance" "container_instance" {
  # ... other configurations
  gce_setup {
    container_image {
      repository = "REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME"
      tag        = "TAG"
    }
  }
  # ...
}
```

### 升級自訂容器

自訂容器執行個體會在兩個映像檔上執行，兩者的升級方式不同：

- **容器主機映像檔：**由 Google 管理。遵循 [VM 升級途徑](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt#upgrade-vm-image)。
- **基礎容器映像檔：**由您建置與選取的映像檔。如要升級，請參照可變標記（例如 `:latest`，執行個體重新啟動時會套用該標記的變更），或將執行個體更新為不同的標記。

## 後續步驟

- [映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)：瞭解每個映像檔的內容、版本編號方式，以及映像檔淘汰的時間。
- [映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)：查看每個映像檔版本的變更內容。
- [支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy.md.txt)：瞭解 CVE 處理、套件、支援期間與淘汰通知。
