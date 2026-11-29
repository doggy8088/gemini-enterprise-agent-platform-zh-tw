---
title: "ContainerImage"
original_title: "ContainerImage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage"
lastmod: "2026-06-09T17:56:26+00:00"
---

# ContainerImage

容器映像的定義，用於啟動已在容器中安裝環境的筆記本執行個體。

| JSON representation |
|---|
| ``` { "repository": string, "tag": string } ``` |

| Fields ||
|---|---|
| `repository` | `string` 必填。容器映像存放區的路徑。例如：`gcr.io/{projectId}/{imageName}` |
| `tag` | `string` 容器映像的標籤。若未指定，預設為最新標籤。 |
