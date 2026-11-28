---
title: "使用資料擷取"
original_title: "Use Data Ingestion"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料駐留與 AXT 安全控制。

本頁說明如何使用受支援的資料來源（例如 Cloud Storage、Google Drive、Slack、Jira 或 SharePoint）執行資料擷取，以及如何
將該資料與 RAG Engine 搭配使用。
[ragFiles.import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import.md.txt)
方法提供這些資料來源的資料連接器。

## RAG 支援的資料來源

支援下列資料來源：

- **上傳本機檔案：** 使用 `upload_file` 進行單一檔案上傳（上限 25 MB），這是同步呼叫。
- **Cloud Storage：** 從 Cloud Storage 匯入檔案。
- **Google Drive：** 從 Google Drive 匯入目錄。

  必須授予服務帳戶正確的權限，才能匯入檔案。
  否則，不會匯入任何檔案，也不會顯示錯誤訊息。如需檔案大小限制的更多資訊，請參閱 [支援的文件
  類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents)。

  若要進行驗證並授予權限，請執行下列操作：
  1. 前往 Google Cloud 專案的 [IAM 頁面](https://console.cloud.google.com/iam-admin/iam)。
  2. 選取 **Include Google-provided role grant**。
  3. 搜尋 **Agent Platform RAG Data Service Agent** 服務帳戶。
  4. 在雲端硬碟資料夾上點按 **Share**，並與該服務帳戶共用。
  5. 在您的 Google Drive 資料夾或檔案上，授予服務帳戶 `Viewer` 權限。Google Drive 資源 ID 可在網頁 URL 中找到。
- **[Slack](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion.md.txt#import-from-slack)**：使用資料
  連接器從 Slack 匯入檔案。

- **[Jira](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion.md.txt#import-from-jira)**：使用資料
  連接器從 Jira 匯入檔案。

## 資料去重複

如果同一個檔案被多次匯入且未經變更，該檔案會因已存在而被略過。因此，`response.skipped_rag_files_count`
指的是匯入過程中被略過的檔案數量。

符合下列條件時，檔案會被略過：

- 檔案已匯入。
- 檔案未經變更。
- 檔案的分塊設定未經變更。

## 瞭解匯入失敗

若要瞭解匯入失敗，本節說明匯入請求回應中的中繼資料，以及資料接收端（data sink），也就是您所匯入資料的目的地。

### 回應中繼資料

您可以使用 `response.metadata`（SDK 中的回應物件）查看
匯入結果、請求時間與回應時間。

### 匯入結果接收端

在 SDK 中，`import_result_sink` 是選用的函式參數，可
設定為有效的字串值。

如果提供了 `import_result_sink`，成功與失敗的檔案結果
都會寫入接收端。將所有結果都寫入接收端，能更容易
瞭解某些檔案可能匯入失敗的原因，以及哪些檔案未
匯入。

`import_result_sink` 必須是 Cloud Storage 路徑或 BigQuery
資料表。

- 如果 `import_result_sink` 是 Cloud Storage 路徑，應使用
  `gs://my-bucket/my/object.ndjson` 格式，且該物件不得
  存在。匯入工作完成後，Cloud Storage 物件的每一行都包含一個 JSON 物件，其中具有作業
  ID、建立時間戳記、檔案名稱、狀態與檔案 ID。

- 如果 `import_result_sink` 是 BigQuery 資料表，應
  使用 `bq://my-project.my-dataset.my-table` 格式。資料表不
  一定要存在。如果資料表不存在，系統會建立它。如果資料表
  存在，系統會驗證其結構定義。第一次提供 BigQuery
  匯入結果接收端時，您提供的應是尚不存在的資料表；
  否則，您可以重複使用現有的資料表。

## 從 Cloud Storage 或 Google Drive 匯入檔案

若要從 Cloud Storage 或 Google Drive 將檔案匯入您的語料庫，請
執行下列操作：

1. 建立 RAG 語料庫。如需更多資訊，請參閱 [Method:
   ragCorpora.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create)。

2. 若要從 Cloud Storage 或 Google Drive 匯入檔案，請使用
   [ragFiles.import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import.md.txt) 方法。

   系統會自動檢查您檔案的路徑、檔案名稱與
   `version_id`。`version_id` 是使用檔案內容計算出的檔案雜湊，
   可防止檔案被重新建立索引。

   如果同名同路徑的檔案內容有
   更新，該檔案會被重新建立索引。

## 從 Slack 匯入檔案

若要從 [Slack](https://slack.com/) 將檔案匯入您的語料庫，請
執行下列操作：

1. 建立語料庫，這是一種將您的資料結構化並最佳化以便搜尋的索引。如需更多資訊，請參閱 [Method:
   ragCorpora.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create)。
2. 從 Slack 頻道 ID 取得您的 `CHANNEL_ID`。
3. 建立並設定要與 RAG Engine 搭配使用的應用程式。
   1. 在 Slack UI 中，於 **Add features and functionality** 區段，點按 **Permissions**。
   2. 新增下列權限：
      - `channels:history`
      - `groups:history`
      - `im:history`
      - `mpim:history`
   3. 點按 **Install to Workspace**，將應用程式安裝到您的 Slack 工作區。
4. 點按 **Copy** 取得您的 API token，該 token 可驗證您的身分並授予您 API 存取權。
5. 將您的 API token 新增至 Secret Manager。
6. 若要查看儲存的密鑰，請將 **Secret Manager Secret
   Accessor** 角色授予您專案的 RAG Engine 服務帳戶。

下列 curl 與 Python 程式碼範例示範如何從
您的 Slack 資源匯入檔案。

### curl

如果您想取得特定頻道的訊息，請變更
`CHANNEL_ID`。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://ENDPOINT/v1beta1/projects/PROJECT_ID/locations/REGION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "slack_source": {
      "channels": [
        {
          "apiKeyConfig": {
            "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
          },
          "channels": [
            {
              "channel_id": "CHANNEL_ID"
            }
          ]
        }
      ]
    }
  }
}'
```

### Python

如果您想取得指定時間範圍內或來自特定
頻道的訊息，請變更下列任一欄位：

- <var translate="no">START_TIME</var>
- <var translate="no">END_TIME</var>
- <var translate="no">CHANNEL1</var> 或 <var translate="no">CHANNEL2</var>

```python
    # Slack example
    start_time = protobuf.timestamp_pb2.Timestamp()
    start_time.GetCurrentTime()
    end_time = protobuf.timestamp_pb2.Timestamp()
    end_time.GetCurrentTime()
    source = rag.SlackChannelsSource(
        channels = [
            SlackChannel("CHANNEL1", "api_key1"),
            SlackChannel("CHANNEL2", "api_key2", START_TIME, END_TIME)
        ],
    )

    response = rag.import_files(
        corpus_name=(
            "projects/PROJECT_ID/locations/"
            "REGION/ragCorpora/RAG_CORPUS_ID"
        ),
        source=source,
        chunk_size=512,
        chunk_overlap=100,
    )
```

## 從 Jira 匯入檔案

若要從
[Jira](https://www.atlassian.com/software/jira?referer=jira.com) 將檔案匯入您的
語料庫，請執行下列操作：

1. 建立語料庫，這是一種將您的資料結構化並最佳化以便搜尋的索引。如需更多資訊，請參閱 [Method:
   ragCorpora.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create)。

2. 若要建立 API token，請登入 [Atlassian
   網站](https://id.atlassian.com/login?continue=https://id.atlassian.com/manage-profile/security/api-tokens)。

3. 在請求中使用 *{YOUR_ORG_ID}.atlassian.net* 作為 <var translate="no">SERVER_URI</var>。

4. 在請求中使用您的 Atlassian 電子郵件作為 <var translate="no">EMAIL</var>。

5. 在請求中提供 `projects` 或 `customQueries`。如需進一步瞭解
   自訂查詢，請參閱 [使用 Jira Query Language
   (JQL) 進行進階搜尋](https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/)。

   匯入 `projects` 時，`projects` 會展開為對應的
   查詢，以取得整個專案。例如，`MyProject` 會展開為
   `project = MyProject`。
6. 點按 **Copy** 取得您的 API token，該 token 可驗證您的身分並
   授予您 API 存取權。

7. 將您的 API token 新增至 Secret Manager。

8. 將 **Secret Manager Secret Accessor** 角色授予您專案的
   RAG Engine 服務帳戶。

### curl

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://ENDPOINT/v1beta1/projects/PROJECT_ID/locations/REGION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "jiraSource": {
      "jiraQueries": [{
        "projects": ["JIRA_PROJECT"],
        "customQueries": ["CUSTOM_QUERY"],
        "email": "EMAIL",
        "serverUri": "SERVER_URI",
        "apiKeyConfig": {
          "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
        }
      }]
    }
  }
}'
```

### Python

```python
    # Jira Example
    jira_query = rag.JiraQuery(
        email="EMAIL",
        jira_projects=["JIRA_PROJECT"],
        custom_queries=["CUSTOM_QUERY"],
        api_key="API_KEY_SECRET_VERSION",
        server_uri="SERVER_URI"
    )
    source = rag.JiraSource(
        queries=[jira_query],
    )

    response = rag.import_files(
        corpus_name=(
            "projects/PROJECT_ID/locations/"
            "REGION/ragCorpora/RAG_CORPUS_ID"
        ),
        source=source,
        chunk_size=512,
        chunk_overlap=100,
    )
```

## 從 SharePoint 匯入檔案

若要從您的 SharePoint 網站將檔案匯入您的語料庫，請執行下列操作：

1. 建立語料庫，這是一種將您的資料結構化並最佳化以便搜尋的索引。如需更多資訊，請參閱 [Method:
   ragCorpora.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create)。

2. 建立 Azure 應用程式以存取您的 SharePoint 網站。

   1. 若要建立註冊，請前往
      [App Registrations](https://portal.azure.com/#view/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/%7E/RegisteredApps)。

      1. 為應用程式提供名稱。

      2. 選擇 **Accounts in this organizational directory
         only** 選項。

      3. 確認重新導向 URI 為空。

   2. 在 **Overview** 區段中，使用您的 *Application (client) ID* 作為
      <var translate="no">CLIENT_ID</var>，並使用您的 "Directory (tenant) ID" 作為
      <var translate="no">TENANT_ID</var>。

   3. 在 **Manage** 區段中，執行下列操作來更新 API 權限：

      1. 新增 SharePoint `Sites.Read.All` 權限。

      2. 新增 Microsoft Graph `Files.Read.All` 與 `Browser
         SiteLists.Read.All` 權限。

      3. 授予這些權限變更的管理員同意，使其生效。

   4. 在 **Manage** 區段中，執行下列操作：

      1. 使用新的用戶端密鑰更新 **Certificates and Secrets**。

      2. 使用 <var translate="no">API_KEY_SECRET_VERSION</var> 將密鑰
         值新增至 Secret Manager。

3. 將 **Secret Manager Secret Accessor** 角色授予您專案的
   RAG Engine 服務帳戶。

4. 使用 *{YOUR_ORG_ID}.sharepoint.com* 作為
   `SHAREPOINT_SITE_NAME`。

5. 請求中必須指定 SharePoint 網站中的磁碟機名稱或磁碟機 ID。

6. 選用：可以指定磁碟機上的資料夾路徑或資料夾 ID。如果未
   指定資料夾路徑或資料夾 ID，將匯入磁碟機上的所有資料夾與檔案。

#### 找到 Site ID

1. 開啟瀏覽器並前往您的目標 SharePoint 網站 URL。
2. 在該 URL 末尾附加 `/_api/site/id/`。

   **範例：**
   `https://example-sp.sharepoint.com/sites/example-site/_api/site/id/`

   頁面會傳回 XML 酬載。請記下 `Edm.Guid` 後面的字串。
   這就是您的 **Site ID**。

#### 找到 Drive ID

使用您收集到的 Site ID，透過
Microsoft Graph Explorer 或您的 API 用戶端發出已驗證的 GET 請求：

```console
GET https://graph.microsoft.com/v1.0/sites/SITE_ID/drive
```

取得 **SHAREPOINT_DRIVE_ID**。該值列於 JSON 回應的 `id` 欄位中。

#### 找到特定資料夾 ID

使用您的 Drive ID 列出根目錄的子項目：

```console
GET https://graph.microsoft.com/v1.0/drives/SHAREPOINT_DRIVE_ID/root/children
```

- 在 JSON 回應中找到與您所選資料夾名稱相符的物件，並
  複製其對應的 `id` 字串。這就是您的 <var translate="no">SHAREPOINT_FOLDER_ID</var>。

### curl

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://ENDPOINT/v1beta1/projects/PROJECT_ID/locations/REGION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "sharePointSources": {
      "sharePointSource": [{
        "clientId": "CLIENT_ID",
        "apiKeyConfig": {
          "apiKeySecretVersion": "API_KEY_SECRET_VERSION"
        },
        "tenantId": "SHAREPOINT_TENANT_ID",
        "sharepointSiteName": "SHAREPOINT_SITE_NAME",
        "sharepointFolderId": "SHAREPOINT_FOLDER_ID",
        "driveId": "SHAREPOINT_DRIVE_ID"
      }]
    }
  }
}'
```

### Python

```python
    from vertexai.preview import rag
    from vertexai.preview.rag.utils import resources
    import vertexai

    vertexai.init(
        project="PROJECT_ID",
        location="REGION",
    )

    # SharePoint Example.
    source = resources.SharePointSources(
        share_point_sources=[
            resources.SharePointSource(
                client_id="CLIENT_ID",
                client_secret="API_KEY_SECRET_VERSION",
                tenant_id="SHAREPOINT_TENANT_ID",
                sharepoint_site_name="SHAREPOINT_SITE_NAME",
                sharepoint_folder_id="SHAREPOINT_FOLDER_ID",
                drive_id="SHAREPOINT_DRIVE_ID",
            )
        ]
    )

    response = rag.import_files(
        corpus_name=(
            "projects/PROJECT_ID/locations/"
            "REGION/ragCorpora/RAG_CORPUS_ID"
        ),
        source=source,
        chunk_size=512,
        chunk_overlap=100,
    )
```

## 後續步驟

- [Gemini Enterprise Agent Platform 上 RAG Engine 的向量資料庫選擇](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices)
