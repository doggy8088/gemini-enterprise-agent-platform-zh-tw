---
title: "方法：projects.locations.instances.isUpgradeable"
original_title: "Method: projects.locations.instances.isUpgradeable"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/isUpgradeable"
lastmod: "2026-10-05T21:30:02+00:00"
---

檢查筆記本執行個體是否可升級。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{notebookInstance}:isUpgradeable`

### 路徑參數

| 參數 ||
|---|---|
| `notebookInstance` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `notebookInstance` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.checkUpgradability` |

### 查詢參數

| 參數 ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/UpgradeType`)`` 選填。選用的 UpgradeType。設定此欄位後，將會搜尋可用來升級此執行個體的其他運算映像檔。 |

### 請求主體

請求主體必須為空白。

### 回應主體

檢查筆記本執行個體是否可升級的回應。

若成功，回應主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "upgradeable": boolean, "upgradeVersion": string, "upgradeInfo": string, "upgradeImage": string } ``` |

| 欄位 ||
|---|---|
| `upgradeable` | `boolean` 執行個體是否可升級。 |
| `upgradeVersion` | `string` 若呼叫升級端點，此執行個體將升級到的版本。僅當 upgradeable 欄位為 true 時才會填入此欄位。 |
| `upgradeInfo` | `string` 關於升級的其他資訊。 |
| `upgradeImage` | `string` 若呼叫升級端點，此執行個體將升級到的新映像檔 self link。僅當 upgradeable 欄位為 true 時才會填入此欄位。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
