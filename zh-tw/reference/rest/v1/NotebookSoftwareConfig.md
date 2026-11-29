---
title: "NotebookSoftwareConfig"
original_title: "NotebookSoftwareConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

Notebook Software Config。當使用者在 UI 中進行軟體設定時，會將此設定傳遞給後端。
欄位 `env[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`)`` 選填。要傳遞給容器的環境變數。上限為 100 個。
`postStartupScriptConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#PostStartupScriptConfig`)`` 選填。啟動後指令碼設定。
`runtime_image` `Union type` 筆記本執行階段要使用的映像。可以是版本名稱或自訂容器映像。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`colabImage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#ColabImage`)`` 選填。Google 代管的 NotebookRuntime colab 映像。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`) } ], "postStartupScriptConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#PostStartupScriptConfig`) }, // runtime_image "colabImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#ColabImage`) } // Union type } ``` |

## ColabImage

執行階段的 Colab 映像。
欄位 `releaseName` `string` 選填。NotebookRuntime Colab 映像的版本名稱，例如 "py310"。若未指定，預設為最新版本。
`description` `string` 僅供輸出。由系統填入的指定 colab 映像版本人類可讀說明。範例："Python 3.10"、"Latest - current Python 3.11"

| JSON 表示法 |
|---|
| ``` { "releaseName": string, "description": string } ``` |

## PostStartupScriptConfig

啟動後指令碼設定。
欄位 `postStartupScript` `string` 選填。執行階段啟動後要執行的啟動後指令碼。
`postStartupScriptUrl` `string` 選填。要下載的啟動後指令碼網址。範例：`gs://bucket/script.sh`
`postStartupScriptBehavior` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#PostStartupScriptBehavior`)`` 選填。定義下載與執行行為的啟動後指令碼行為。

| JSON 表示法 |
|---|
| ``` { "postStartupScript": string, "postStartupScriptUrl": string, "postStartupScriptBehavior": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig#PostStartupScriptBehavior`) } ``` |

## PostStartupScriptBehavior

代表筆記本執行階段啟動後指令碼行為。

| 列舉 ||
|---|---|
| `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED` | 未指定啟動後指令碼行為。 |
| `RUN_ONCE` | 在執行階段啟動後執行一次啟動後指令碼。 |
| `RUN_EVERY_START` | 在執行階段停止後執行啟動後指令碼。 |
| `DOWNLOAD_AND_RUN_EVERY_START` | 每次啟動執行階段時下載並執行啟動後指令碼。 |
