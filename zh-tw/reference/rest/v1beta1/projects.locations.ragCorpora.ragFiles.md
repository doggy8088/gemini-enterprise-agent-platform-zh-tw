---
title: "資源：RagFile"
original_title: "Resource: RagFile"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：RagFile

RagFile 包含用於分塊、嵌入與索引的使用者資料。
欄位 `name` `string` 僅供輸出。 RagFile 的資源名稱。
`displayName` `string` 必填。 RagFile 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` 選填。 RagFile 的說明。
`sizeBytes` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 RagFile 的大小（以位元組為單位）。
`ragFileType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFileType`)`` 僅供輸出。 RagFile 的類型。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagFile 建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagFile 上次更新的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`fileStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#FileStatus`)`` 僅供輸出。 RagFile 的狀態。
`userMetadata` `string` 僅供輸出。 供中繼資料搜尋使用的中繼資料。userMetadata 須為 JSON 格式。
`rag_file_source` `Union type` 若 RagFile 是從 Google Cloud Storage 或 Google Drive 匯入，`rag_file_source` 為其來源位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 僅供輸出。 RagFile 的 Google Cloud Storage 位置。目前不支援 Cloud Storage URI 中的萬用字元。
`googleDriveSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`)`` 僅供輸出。 Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。
`directUploadSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#DirectUploadSource`)`` 僅供輸出。 RagFile 會封裝於 UploadRagFile 請求中上傳。
`slackSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackSource`)`` RagFile 是從 Slack 頻道匯入。
`jiraSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#JiraSource`)`` RagFile 是從 Jira 查詢匯入。
`sharePointSources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SharePointSources`)`` RagFile 是從 SharePoint 來源匯入。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "sizeBytes": string, "ragFileType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFileType`), "createTime": string, "updateTime": string, "fileStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#FileStatus`) }, "userMetadata": string, // rag_file_source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "googleDriveSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`) }, "directUploadSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#DirectUploadSource`) }, "slackSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackSource`) }, "jiraSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#JiraSource`) }, "sharePointSources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SharePointSources`) } // Union type } ``` |

## GoogleDriveSource

輸入內容的 Google Drive 位置。
欄位 `resourceIds[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#ResourceId`)`` 必填。 Google Drive 資源 ID。

| JSON 表示法 |
|---|
| ``` { "resourceIds": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#ResourceId`) } ] } ``` |

## ResourceId

Google Drive 資源的類型與 ID。
欄位 `resourceType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#ResourceType`)`` 必填。 Google Drive 資源的類型。
`resourceId` `string` 必填。 Google Drive 資源的 ID。

| JSON 表示法 |
|---|
| ``` { "resourceType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#ResourceType`), "resourceId": string } ``` |

## ResourceType

Google Drive 資源的類型。

| 列舉 ||
|---|---|
| `RESOURCE_TYPE_UNSPECIFIED` | 未指定的資源類型。 |
| `RESOURCE_TYPE_FILE` | 檔案資源類型。 |
| `RESOURCE_TYPE_FOLDER` | 資料夾資源類型。 |

## DirectUploadSource

此類型沒有欄位。
輸入內容會封裝於請求中上傳。

## SlackSource

ImportRagFilesRequest 的 Slack 來源。
欄位 `channels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackChannels`)`` 必填。 Slack 頻道。

| JSON 表示法 |
|---|
| ``` { "channels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackChannels`) } ] } ``` |

## SlackChannels

SlackChannels 包含 Slack 頻道與對應的存取 token。
欄位 `channels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackChannel`)`` 必填。 Slack 頻道 ID。
`apiKeyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`)`` 必填。 儲存 Slack 頻道存取 token 的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}），該 token 可存取 Slack 頻道 ID。請參閱：<https://api.slack.com/tutorials/tracks/getting-a-token>。

| JSON 表示法 |
|---|
| ``` { "channels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SlackChannel`) } ], "apiKeyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`) } } ``` |

## SlackChannel

SlackChannel 包含 Slack 頻道 ID 與要匯入的時間範圍。
欄位 `channelId` `string` 必填。 Slack 頻道 ID。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 要匯入之訊息的起始時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 要匯入之訊息的結束時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "channelId": string, "startTime": string, "endTime": string } ``` |

## JiraSource

ImportRagFilesRequest 的 Jira 來源。
欄位 `jiraQueries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#JiraQueries`)`` 必填。 Jira 查詢。

| JSON 表示法 |
|---|
| ``` { "jiraQueries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#JiraQueries`) } ] } ``` |

## JiraQueries

JiraQueries 包含 Jira 查詢與對應的驗證資訊。
欄位 `projects[]` `string` 要完整匯入的 Jira 專案清單。
`customQueries[]` `string` 要匯入的自訂 Jira 查詢清單。有關 JQL（Jira Query Language）的資訊，請參閱 <https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/>
`email` `string` 必填。 Jira 電子郵件地址。
`serverUri` `string` 必填。 Jira 伺服器 URI。
`apiKeyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`)`` 必填。 儲存 Jira API 金鑰的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}）。請參閱 [管理 Atlassian 帳戶的 API token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/)。

| JSON 表示法 |
|---|
| ``` { "projects": [ string ], "customQueries": [ string ], "email": string, "serverUri": string, "apiKeyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`) } } ``` |

## SharePointSources

要傳遞給 ragFiles.import 的 SharePointSources。
欄位 `sharePointSources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SharePointSource`)`` SharePoint 來源。

| JSON 表示法 |
|---|
| ``` { "sharePointSources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#SharePointSource`) } ] } ``` |

## SharePointSource

個別的 SharePointSource。
欄位 `clientId` `string` 在 Microsoft Azure Portal 中註冊之應用程式的應用程式 ID。該應用程式也必須設定 MS Graph 權限 "Files.ReadAll"、"Sites.ReadAll" 與 BrowserSiteLists.Read.All。
`clientSecret` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`)`` 在 Azure 中註冊之應用程式的應用程式密鑰。
`tenantId` `string` Azure Active Directory 執行個體的唯一識別碼。
`sharepointSiteName` `string` 要下載內容的 SharePoint 網站名稱。可以是網站名稱或網站 ID。
`fileId` `string` 僅供輸出。 SharePoint 檔案 ID。 僅供輸出。
`folder_source` `Union type` SharePoint 資料夾來源。若未提供，則使用 "root"。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `sharepointFolderPath` `string` 要下載內容的 SharePoint 資料夾路徑。
`sharepointFolderId` `string` 要下載內容的 SharePoint 資料夾 ID。
互斥欄位結束。`drive_source` `Union type` SharePoint 磁碟機來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `driveName` `string` 要下載內容的磁碟機名稱。
`driveId` `string` 要下載內容的磁碟機 ID。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "clientId": string, "clientSecret": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`) }, "tenantId": string, "sharepointSiteName": string, "fileId": string, // folder_source "sharepointFolderPath": string, "sharepointFolderId": string // Union type // drive_source "driveName": string, "driveId": string // Union type } ``` |

## RagFileType

RagFile 的類型。

| 列舉 ||
|---|---|
| `RAG_FILE_TYPE_UNSPECIFIED` | RagFile 類型未指定。 |
| `RAG_FILE_TYPE_TXT` | RagFile 類型為 TXT。 |
| `RAG_FILE_TYPE_PDF` | RagFile 類型為 PDF。 |

## FileStatus

RagFile 狀態。
欄位 `state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#State`)`` 僅供輸出。 RagFile 狀態。
`errorStatus` `string` 僅供輸出。 僅在 `state` 欄位為 ERROR 時出現。

| JSON 表示法 |
|---|
| ``` { "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#State`), "errorStatus": string } ``` |

## State

RagFile 狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | RagFile 狀態未指定。 |
| `ACTIVE` | RagFile 資源已建立並成功建立索引。 |
| `ERROR` | RagFile 資源處於問題狀態。詳情請參閱 `errorMessage` 欄位。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/delete` | 刪除 RagFile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/get` | 取得 RagFile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import` | 將檔案從 Google Cloud Storage 或 Google Drive 匯入 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list` | 列出 RagCorpus 中的 RagFiles。 |