---
title: "REST 資源：projects.locations.environments"
original_title: "REST Resource: projects.locations.environments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments"
lastmod: "2026-10-05T21:23:49+00:00"
---

## 資源：Environment

用於啟動筆記本執行個體的軟體環境定義。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "postStartupScript": string, "createTime": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "vmImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage`) }, "containerImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`) } // End of mutually exclusive fields. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此環境的名稱。格式：`projects/{projectId}/locations/{location}/environments/{environmentId}` |
| `displayName` | `string` 此環境在使用者介面中顯示的名稱。 |
| `description` | `string` 此環境的簡要說明。 |
| `postStartupScript` | `string` Bash 指令碼的路徑，會在筆記本執行個體完全啟動後自動執行。路徑必須是 URL 或 Cloud Storage 路徑。範例：`"gs://path-to-file/file-name"` |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此環境建立的時間。使用 RFC 3339，產生的輸出一定會以 Z 為標準化時區，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的時區偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| 環境的類型；可以是 VM 映像檔或容器映像檔。以下是互斥欄位的清單。回應中最多只會設定其中一個欄位： ||
| `vmImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage`)`` 使用 Compute Engine VM 映像檔來啟動筆記本執行個體。 |
| `containerImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`)`` 使用容器映像檔來啟動筆記本執行個體。 |
| 互斥欄位結束。 ||

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/create` | 建立新的 Environment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/delete` | 刪除單一 Environment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/get` | 取得單一 Environment 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/list` | 列出專案中的環境。 |
