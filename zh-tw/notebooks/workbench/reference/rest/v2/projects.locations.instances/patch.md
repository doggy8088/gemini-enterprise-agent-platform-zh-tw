---
title: "方法：projects.locations.instances.patch"
original_title: "Method: projects.locations.instances.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch"
lastmod: "2026-10-05T21:23:03+00:00"
---

instances.patch 會更新 Instance。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v2/{instance.name}`

### 路徑參數

| 參數 ||
|---|---|
| `instance.name` | `string` 僅供輸出。識別碼。這個筆記本執行個體的名稱。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |

### 查詢參數

| 參數 ||
|---|---|
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。用於更新執行個體的遮罩。可更新的欄位： - `labels` - `gceSetup.min_cpu_platform` - `gceSetup.metadata` - `gceSetup.machine_type` - `gceSetup.accelerator_configs` - `gceSetup.accelerator_configs.type` - `gceSetup.accelerator_configs.core_count` - `gceSetup.gpu_driver_config` - `gceSetup.gpu_driver_config.enable_gpu_driver` - `gceSetup.gpu_driver_config.custom_gpu_driver_path` - `gceSetup.shielded_instance_config` - `gceSetup.shielded_instance_config.enable_secure_boot` - `gceSetup.shielded_instance_config.enable_vtpm` - `gceSetup.shielded_instance_config.enable_integrity_monitoring` - `gceSetup.reservation_affinity` - `gceSetup.reservation_affinity.consume_reservation_type` - `gceSetup.reservation_affinity.key` - `gceSetup.reservation_affinity.values` - `gceSetup.tags` - `gceSetup.container_image` - `gceSetup.container_image.repository` - `gceSetup.container_image.tag` - `gceSetup.disable_public_ip` - `disableProxyAccess` 注意：`gceSetup.disable_public_ip` 和 `disableProxyAccess` 在更新時為單向操作，只能用來*停用*該功能（將欄位設為 `true`）。若請求將任一欄位設回 `false`（重新啟用外部 IP 或 Proxy 存取權），系統會以 `INVALID_ARGUMENT` 拒絕該請求。這是以半形逗號分隔的欄位完整名稱清單。例如：`"user.displayName,photo"`。 |
| `requestId` | `string` 選填。具等冪性的請求 UUID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#Instance` 的執行個體。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
