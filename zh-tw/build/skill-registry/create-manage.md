---
title: "建立與管理技能"
original_title: "Create Manage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **注意：** 您可以在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中集中管理與治理獨立技能。詳情請參閱 [Register skills](https://docs.cloud.google.com/agent-registry/register-skills.md.txt)。

> [!NOTE]
> 如需查看在 Skill Registry 中建立與管理技能的範例，
> 請在下列任一環境中執行「Intro to Skill Registry」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/skill-registry/intro_skill_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fskill-registry%2Fintro_skill_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/skill-registry/intro_skill_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/skill-registry/intro_skill_registry.ipynb)

本指南說明如何使用 REST API 在 Skill
Registry 中建立、更新與管理技能。

## 開始之前

使用 Skill Registry 之前，請先設定您的環境：

<br />

> [!NOTE]
> **注意：** 若只需唯讀存取，`roles/aiplatform.viewer` 角色即足夠。Skill Registry 會繼承專案層級的權限。

## 合規性

下表彙總合規狀態：

| 功能 | 狀態 |
|---|---|
| Access Transparency | 支援 |
| Data Residency (DRZ) in US and EU | 支援 |
| Customer-managed encryption keys (CMEK) | 不支援 |
| HIPAA certification | 不支援 |
| VPC-SC | 不支援 |

## 可用區域

Skill Registry 可在下列區域使用：

| 區域 | 地點 |
|---|---|
| `us-central1` | Iowa |
| `europe-west4` | Netherlands |
| `us-east5` | Columbus, Ohio |

## 建立技能

如要建立新技能，請使用 `CreateSkill` 方法。此操作是一項
[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#get-details-of-lro)。

如需預期技能結構的範例，請參閱
[Google Cloud Skills repository](https://github.com/google/skills/tree/main) 中的 `SKILL.md` 檔案。

### REST

下列各節說明如何使用 REST API 建立技能。

#### 準備酬載

呼叫 API 之前，請將技能檔案打包成 zip 封存檔，並
編碼為單行 base64 字串。如要準備酬載，請按照下列
步驟操作：

> [!NOTE]
> **注意：** zip 酬載必須符合特定的大小與內容要求，才能成功擷取。如需更多資訊，請參閱 [Skill payload validation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt#skill-payload-validation)。

1. 前往您的技能目錄：

   ```bash
   cd <SKILL_DIRECTORY>
   ```
2. 建立 zip 封存檔並編碼為 base64。

   例如：

   ```bash
   zip -r skill.zip scripts/ references/ SKILL.md assets/ && base64 -w 0 -i skill.zip
   ```

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

- <var translate="no">LOCATION</var>：技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。

- <var translate="no">SKILL_ID</var>：`SKILL_ID` 不可變更，一旦建立便會永久
  保留，即使您之後刪除該技能亦然。Skill ID 必須
  符合下列限制：

  - 長度必須為 1 至 63 個字元。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
  - 不得使用 `gcp-` 開頭（此前綴保留給內建技能）。

> [!NOTE]
> **注意：** 請使用具描述性的 `SKILL_ID`。由於技能附加至代理程式時，`SKILL_ID` 會成為資料夾名稱，具意義的名稱有助於模型理解技能的用途。

- <var translate="no">DISPLAY_NAME</var>：與代理程式搭配使用的技能名稱。
  `RetrieveSkills` 方法會使用顯示名稱與說明來搜尋
  相關技能。

- <var translate="no">DESCRIPTION</var>：技能功能的說明。

- <var translate="no">BASE64_ZIPPED_BODY</var>：zip 技能
  封存檔經 base64 編碼後的內容。

#### HTTP 方法與 URL

```console
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills?skillId=SKILL_ID
```

#### 請求 JSON 主體

```json
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION",
"zippedFilesystem": "BASE64_ZIPPED_BODY"
}
```

#### `curl` 指令

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "displayName": "DISPLAY_NAME",
      "description": "DESCRIPTION",
      "zippedFilesystem": "BASE64_ZIPPED_BODY"
    }' \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills?skillId=SKILL_ID"
```

### Python

將技能檔案（例如 `SKILL.md`、操作說明與程式碼檔案）整理在
本機目錄中。SDK 支援傳入本機目錄路徑（會
自動壓縮）或預先壓縮的路徑。

適用於 `google-cloud-aiplatform`（提供 `agentplatform`）`1.154.0` 版及更新版本：

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.create(
    skill_id="SKILL_ID",
    display_name="DISPLAY_NAME",
    description="DESCRIPTION",
    config={
        # Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

適用於 `google-cloud-aiplatform`（提供 `agentplatform`）`1.154.0` 版之前的版本：

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.create(
    display_name="DISPLAY_NAME",
    description="DESCRIPTION",
    config={
        "skill_id": "SKILL_ID",
        # Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

### Node.js

將技能檔案（例如 `SKILL.md`、操作說明與程式碼檔案）整理在
本機目錄中。SDK 支援傳入本機目錄路徑（會
自動壓縮）或預先壓縮的路徑。

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.create({
  skillId: 'SKILL_ID',
  displayName: 'DISPLAY_NAME',
  description: 'DESCRIPTION',
  config: {
    // Local directory path (automatically compressed) or pre-zipped path (.zip)
    localPath: 'SKILL_PATH',
  },
});
console.log(skill.name);
```

## 更新技能

如要更新現有技能，請使用 `UpdateSkill` 方法。此操作是一項
[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#get-details-of-lro)。

您可以更新現有技能的顯示名稱、說明與酬載
（zip 檔案系統）。只有列在 `updateMask` 查詢參數中的欄位
會被更新。

### REST

下列各節說明如何使用 REST API 更新技能。

#### 準備酬載

選用。如果您要更新技能的檔案，請將更新後的技能
檔案打包成 zip 封存檔，並編碼為單行 base64 字串：

> [!NOTE]
> **注意：** zip 酬載必須符合特定的大小與內容要求，才能成功擷取。如需更多資訊，請參閱 [Skill payload validation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt#skill-payload-validation)。

1. 前往您的技能目錄：

   ```bash
   cd <SKILL_DIRECTORY>
   ```
2. 建立 zip 封存檔並編碼為 base64：

   ```bash
   zip -r skill.zip scripts/ references/ SKILL.md assets/ && base64 -w 0 -i skill.zip
   ```

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">SKILL_ID</var>：要更新的技能 ID。
- <var translate="no">DISPLAY_NAME</var>：選用。技能的新名稱。
- <var translate="no">DESCRIPTION</var>：選用。技能功能的新說明。
- <var translate="no">BASE64_ZIPPED_BODY</var>：選用。更新後 zip 技能封存檔經 base64 編碼後的內容。

#### HTTP 方法與 URL

```console
PATCH https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### 請求 JSON 主體

```json
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION",
"zippedFilesystem": "BASE64_ZIPPED_BODY"
}
```

#### `curl` 指令

下列 `curl` 指令會更新顯示名稱、說明與 zip
技能檔案。

```bash
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{
      "displayName": "DISPLAY_NAME",
      "description": "DESCRIPTION",
      "zippedFilesystem": "BASE64_ZIPPED_BODY"
    }' \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID?updateMask=displayName,description,zippedFilesystem"
```

### Python

SDK 支援傳入未壓縮的本機
目錄路徑或預先壓縮的路徑，來更新技能檔案。

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.update(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID",
    config={
        "display_name": "DISPLAY_NAME",
        "description": "DESCRIPTION",
        # Optional. Local directory path (automatically compressed) or pre-zipped path (.zip)
        "local_path": "SKILL_PATH",
    },
)
print(skill.name)
```

### Node.js

SDK 支援傳入未壓縮的本機
目錄路徑或預先壓縮的路徑，來更新技能檔案。

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.update({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
  config: {
    displayName: 'DISPLAY_NAME',
    description: 'DESCRIPTION',
    // Optional. Local directory path (automatically compressed) or pre-zipped path (.zip)
    localPath: 'SKILL_PATH',
  },
});
console.log(skill.name);
```

## 列出技能

如要擷取特定位置中技能的摘要中繼資料（包括
名稱、顯示名稱與說明），請使用 `ListSkills` 方法。

### REST

下列各節說明如何使用 REST API 列出技能。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：要列出的技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills"
```

#### 輸出範例

    {
    "name": "projects/1234567890/locations/us-central1/skills/3456789012",
    "createTime": "2026-05-10T00:02:12.497720Z",
    "updateTime": "2026-05-10T00:02:19.064874Z",
    "displayName": "cymbal_skill",
    "description": "A skill for managing Cymbal projects.",
    "state": "ACTIVE"
    }

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

pager = client.skills.list()
for skill in pager:
    print(skill.name, skill.display_name)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const pager = await client.skills.list();
for await (const skill of pager) {
  console.log(skill.name, skill.displayName);
}
```

## 取得技能

如要擷取技能最新修訂版的中繼資料與酬載，
請使用 `GetSkill` 方法。

### REST

下列各節說明如何使用 REST API 取得技能。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">SKILL_ID</var>：要擷取的技能 ID。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

skill = client.skills.get(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
print(skill)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const skill = await client.skills.get({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
console.log(skill);
```

## 刪除技能

如要刪除技能及其所有修訂版，請使用 `DeleteSkill` 方法。
此操作是一項[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#get-details-of-lro)。

> [!NOTE]
> **注意：** 您無法刪除 ID 以 `gcp-` 開頭的內建技能。

> [!CAUTION]
> **注意：** 刪除技能時，其 `SKILL_ID` 會被保留，24 小時內無法重複使用。

### REST

下列各節說明如何使用 REST API 刪除技能。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：要刪除的技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">SKILL_ID</var>：要刪除的技能 ID。

#### HTTP 方法與 URL

```console
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID
```

#### `curl` 指令

```bash
curl -X DELETE \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

client.skills.delete(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

await client.skills.delete({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
```

## 列出技能修訂版

如要擷取特定技能的修訂記錄，請使用 `ListSkillRevisions`
方法。

### REST

下列各節說明如何使用 REST API 列出技能修訂版。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：所需技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">SKILL_ID</var>：技能的 ID。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions"
```

#### 輸出範例

```json
{
  "skillRevisions": [
    {
      "name": "projects/1234567890/locations/us-central1/skills/cymbal_skill/revisions/4567890123",
      "createTime": "2026-05-10T00:02:12.497720Z",
      "updateTime": "2026-05-10T00:02:19.064874Z"
    }
  ]
}
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.skills.revisions.list(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID"
)
for skill_revision in response.skill_revisions:
    print(skill_revision.name, skill_revision.create_time)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const response = await client.skills.revisions.list({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID',
});
for (const revision of response.skillRevisions || []) {
  console.log(revision.name, revision.createTime);
}
```

## 取得技能修訂版

如要擷取技能的特定修訂版，請使用 `GetSkillRevision` 方法。

### REST

下列各節說明如何使用 REST API 取得技能修訂版。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">SKILL_ID</var>：技能的 ID。
- <var translate="no">REVISION_ID</var>：要擷取的特定修訂版 ID。您可以在 [`ListSkillRevisions` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#list-skill-revisions)傳回的 `name` 欄位中找到。例如，若 `name` 為 `projects/1234567890/locations/us-central1/skills/cymbal-skill/revisions/4567890123`，則修訂版 ID 為 `4567890123`。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

revision = client.skills.revisions.get(
    name="projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID"
)
print(revision)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const revision = await client.skills.revisions.get({
  name: 'projects/PROJECT_ID/locations/LOCATION/skills/SKILL_ID/revisions/REVISION_ID',
});
console.log(revision);
```

## 擷取技能

使用 `RetrieveSkills` 方法，透過語意搜尋尋找技能。例如，
您可以描述想完成的工作來搜尋技能，例如 `find skills to manage cloud resources`。

### REST

下列各節說明如何使用 REST API 擷取技能。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：要搜尋的技能所在的區域。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">QUERY</var>：用來尋找相符技能的查詢字串。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills:retrieve?query=QUERY
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/skills:retrieve?query=QUERY"
```

### Python

```python
import agentplatform

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.skills.retrieve(
    query="QUERY",
    config={"top_k": TOP_K},
)
for retrieved_skill in response.retrieved_skills:
    print(retrieved_skill.skill_name, retrieved_skill.description)
```

### Node.js

```javascript
import { Client } from '@google-cloud/agentplatform';

const client = new Client({
  project: 'PROJECT_ID',
  location: 'LOCATION',
});

const response = await client.skills.retrieve({
  query: 'QUERY',
  config: {
    topK: TOP_K,
  },
});
for (const retrievedSkill of response.retrievedSkills || []) {
  console.log(retrievedSkill.skillName, retrievedSkill.description);
}
```

## 取得長時間執行作業的詳細資料

Skill Registry API 中的部分方法（例如 `CreateSkill`、`UpdateSkill`
與 `DeleteSkill`）是非同步的，會傳回長時間執行作業。
長時間執行作業是一種 API 模式，用於可能需要
相當長的時間才能完成的操作。API 不會等操作
完成，而是傳回作業資源。

這些方法的回應包含 `name` 欄位，其中含有
作業 ID。例如，`name` 可能如下所示：
`projects/PROJECT_NUMBER/locations/LOCATION/skills/SKILL_ID/operations/OPERATION_ID`。

如要查看長時間執行作業的狀態並取得其詳細資料，請使用
`GetOperation` 方法，並傳入擷取出的 `OPERATION_ID`。

### REST

下列各節說明如何使用 REST API 取得作業。

#### 請求變數

使用任何請求資料之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：作業執行所在的區域。這必須與您初始請求中使用的區域相符。如需更多資訊，請參閱 [Available regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#available-regions)。
- <var translate="no">OPERATION_ID</var>：作業的 ID。請從 `CreateSkill`、`UpdateSkill` 或 `DeleteSkill` 傳回的 `name` 欄位中擷取。

#### HTTP 方法與 URL

```console
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID
```

#### `curl` 指令

```bash
curl -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
```

## 後續步驟


指南

### [Attach skills to an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#create-attach-skills)


瞭解如何在使用 Managed Agents API on Agent Platform 建立或更新代理程式時，附加已註冊的技能。

指南

### [ADK Skill Registry integration](https://adk.dev/integrations/skills-registry/)


瞭解如何在 ADK 中與 Skill Registry 整合。
