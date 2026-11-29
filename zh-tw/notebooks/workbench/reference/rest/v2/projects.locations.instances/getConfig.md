---
title: "方法：projects.locations.instances.getConfig"
original_title: "Method: projects.locations.instances.getConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig"
lastmod: "2026-10-05T21:27:00+00:00"
---

傳回各種設定參數。

### HTTP 請求

`GET https://notebooks.googleapis.com/v2/{name}/instances:getConfig`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}` |

### 請求主體

請求主體必須為空白。

### 回應主體

取得某個位置的 WbI 設定時傳回的回應

若成功，回應主體將包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "defaultValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#DefaultValues`) }, "supportedValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#SupportedValues`) }, "availableImages": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#ImageRelease`) } ], "disableWorkbenchLegacyCreation": boolean } ``` |

| 欄位 ||
|---|---|
| `defaultValues` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#DefaultValues`)`` 僅供輸出。設定的預設值。 |
| `supportedValues` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#SupportedValues`)`` 僅供輸出。設定支援的值。 |
| `availableImages[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig#ImageRelease`)`` 僅供輸出。可建立 WbI 的可用映像檔清單。 |
| `disableWorkbenchLegacyCreation` | `boolean` 僅供輸出。用於停用舊版 Workbench 筆記本（使用者自行管理的筆記本和 Google 代管的筆記本）建立作業的旗標。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## DefaultValues

DefaultValues 代表預設的設定值。

| JSON 表示法 |
|---|
| ``` { "machineType": string } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 僅供輸出。使用者未提供時，後端使用的預設機器類型。 |

## SupportedValues

SupportedValues 代表設定支援的值。

| JSON 表示法 |
|---|
| ``` { "machineTypes": [ string ], "acceleratorTypes": [ string ] } ``` |

| 欄位 ||
|---|---|
| `machineTypes[]` | `string` 僅供輸出。WbI 支援的機器類型。 |
| `acceleratorTypes[]` | `string` 僅供輸出。WbI 支援的加速器類型。 |

## ImageRelease

ConfigImage 代表可用來建立 WbI 的映像檔版本

| JSON 表示法 |
|---|
| ``` { "imageName": string, "releaseName": string, "imageFamily": string, "description": string } ``` |

| 欄位 ||
|---|---|
| `imageName` | `string` 僅供輸出。格式為 workbench-instances-vYYYYmmdd-- 的映像檔名稱。 |
| `releaseName` | `string` 僅供輸出。格式為 m123 的映像檔版本。 |
| `imageFamily` | `string` 僅供輸出。映像檔的映像檔系列。(例如：workbench-instances 或 workbench-2603) |
| `description` | `string` 僅供輸出。映像檔的說明。 |
