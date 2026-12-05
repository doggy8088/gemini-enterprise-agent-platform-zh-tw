---
title: "映像檔版本設定與生命週期"
original_title: "Image versioning and lifecycle"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning"
lastmod: "2026-12-04T00:47:20+00:00"
---

# 映像檔版本設定與生命週期

本頁說明 Agent Platform Workbench 映像檔版本的編號方式，以及
映像檔在生命週期中的變化，適用於 VM 映像檔與自訂容器映像檔。

如要在特定 VM 映像檔版本上建立執行個體，請參閱
[使用特定映像檔版本建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt#create-instance-with-vm-image)。

如要瞭解每個版本有哪些變更，請參閱
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)。

## 版本設定

Agent Platform Workbench 映像檔使用主要版本與次要版本。

- **映像檔系列（主要版本）：** 使用日曆版本設定（`YYMM`）；例如 `workbench-instances-2603` (2603)。新的映像檔系列代表映像檔的重大變更，例如新的作業系統、Python 版本或架構基準。較大或可能造成破壞性變更的變更會隨新的映像檔系列推出，而先前的系列仍會繼續接收更新。這可讓您有時間進行遷移，而不會造成潛在的破壞性變更。
- **映像檔名稱（次要版本）：** 使用 `YYYYMMDD-HHMM-rcX` 格式的日期版本設定，例如 `20260629-1557-rc0`。映像檔名稱是映像檔系列內的特定版本，例如錯誤修正或安全性修補程式。

每個映像檔系列都會指向其最新的映像檔名稱。如要升級或變更版本，
請參閱 [管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt)。

### 舊版里程碑版本設定

以 Debian 11 及更早版本為基礎建置的版本使用里程碑版本設定，例如
`m144`。以 Debian 12 及更新版本為基礎建置的版本使用上述的日曆與日期版本設定。

### 發布節奏

Google 會定期更新積極維護的映像檔名稱（次要版本），大約每週一次。任何特定版本的確切發布時間可能有所不同，有些版本僅包含安全性或相依性更新。這個節奏僅為概略。如要查看實際的發布記錄，請參閱
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)。

如果您需要為部署使用已知穩定的映像檔名稱，請固定使用特定的次要版本，而非追蹤系列，並依自己的排程升級。

## 生命週期

Agent Platform Workbench 執行個體映像檔會經歷下列狀態：

**使用中**：映像檔系列受到完整支援，並接收安全性與錯誤修正。映像檔系列會指向其最新的使用中映像檔名稱。

**終止支援：** 映像檔系列不再接收新版本或修正。您仍可使用特定已淘汰的映像檔名稱建立執行個體，但應升級至使用中的映像檔系列。

每個映像檔系列有兩個日期：

- **發布日期**：主要版本可供使用的時間。
- **淘汰日期：** 映像檔系列標示為淘汰的日期。在此日期之後，映像檔系列不再接收新版本或修正。

## VM 映像檔

Agent Platform Workbench VM 映像檔是 Google 建置的開機映像檔，發布於
`cloud-notebooks-managed` 映像檔專案中，位置為
`projects/cloud-notebooks-managed/global/images/family/IMAGE_FAMILY`。
每個映像檔系列包含數個映像檔名稱，每個版本一個。如需查看完整的發布記錄，請參閱
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)。如要列出最新可用的映像檔名稱，請參閱
[列出可用的 VM 映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt#retrieve-image-list)。

### 使用中的 VM 映像檔

下表列出使用中的 VM 映像檔：

| Image family | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|
| `workbench-instances-2603` (26.03) | Debian 12 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | 13.0 | March 2026 | March 2028 |
| `workbench-instances` (Legacy) | Debian 11 | 3.10 | Multiple Kernels: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | 11.8 | July 2023 | December 2026 |

## 自訂容器映像檔

自訂容器會在兩個映像檔上執行：您可以設定版本並擴充的基礎容器映像檔，以及執行該容器的 Google 代管容器主機映像檔。

### 基礎容器映像檔

基礎容器映像檔使用的映像檔系列（主要）與映像檔名稱（次要）版本設定與 VM 映像檔相同。映像檔系列是容器名稱上的日期後綴，例如 `workbench-container-2606`。映像檔名稱版本是日期型標記，例如 `workbench-container-2606:20260629-1557-rc0`。

Agent Platform Workbench 提供兩種變體的 Google 建置基礎容器映像檔：標準版與精簡版。如需進一步瞭解，請參閱[使用自訂容器建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#base-containers)。

| Image family | Variant | OS | Python | Kernels | CUDA | Release date | End of support |
|---|---|---|---|---|---|---|---|
| `workbench-container-2606` | Standard | Ubuntu 24.04 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | 12.8.1 | June 2026 | June 2028 |
| `workbench-container-slim-2606` | Slim | Ubuntu 24.04 | 3.12 | Single Kernel: Python 3.12, TensorFlow 2.21.0, PyTorch 2.12.1 | N/A | June 2026 | June 2028 |
| `workbench-container` | Standard | Ubuntu 24.04 | 3.10 | Multiple Kernels: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | 12.8.1 | August 2024 | December 2026 |
| `workbench-container-slim` | Slim | Ubuntu 24.04 | 3.10 | Single Kernel: Python 3.10, TensorFlow 2.11.0, PyTorch 1.13.1 | N/A | August 2024 | December 2026 |

### 容器主機映像檔

容器主機只有一個映像檔系列，會密切追蹤最新的可正式運作 Container-Optimized OS (COS) 版本。該映像檔發布於 `cloud-notebooks-managed` 映像檔專案中 `workbench-container-host` 系列之下，每個版本使用日期版本，例如 `20260701-2130-rc0`。建立執行個體時，無法固定主機版本。新執行個體會使用最新的主機映像檔。如需主機作業系統變更資訊，請參閱
[Container-Optimized OS 版本資訊](https://docs.cloud.google.com/container-optimized-os/docs/release-notes.md.txt)。

## 後續步驟

- [管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt)：使用特定版本建立執行個體、升級與回復。
- [映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)：查看每個映像檔版本的變更內容。
- [支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy.md.txt)：瞭解 CVE 處理、套件、支援期限與淘汰通知。