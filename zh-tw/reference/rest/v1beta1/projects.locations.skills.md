---
title: "REST 資源：projects.locations.skills"
original_title: "REST Resource: projects.locations.skills"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills"
lastmod: "2026-06-09T17:56:40+00:00"
---

# REST 資源：projects.locations.skills

## 資源：Skill

一項技能。
欄位 `name` `string` 識別碼。Skill 的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Skill 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Skill 上次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`displayName` `string` 必填。提供 Skill 的顯示名稱。應與 `SKILL.md` 檔案中的 `name` 一致。
`description` `string` 必填。描述 Skill。應同時描述技能的功用與適用時機。應包含有助於 Agent 識別相關工作的特定關鍵字。應與 `SKILL.md` 檔案中的 `description` 一致。
`license` `string` 選填。指定 Skill 的授權。應為 SPDX 授權識別碼（例如 "MIT"、"Apache-2.0"）。請參閱 <https://spdx.org/licenses/>。應與 `SKILL.md` 檔案中的 `license` 一致。
`compatibility` `string` 選填。指定 Skill 的相容性。指出環境需求（預期產品、系統套件、網路存取等）。應與 `SKILL.md` 檔案中的 `compatibility` 一致。
`zippedFilesystem` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。提供 Skill 的壓縮檔案系統。應在 zip 的根目錄包含 `SKILL.md` 檔案，以及指令碼、參考資料和素材的選用目錄。目錄應與 <https://agentskills.io/specification#directory-structure> 指定的目錄結構一致。

base64 編碼的字串。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill.State`)`` 僅供輸出。Skill 的狀態。
`labels` `map (key: string, value: string)` 帶有使用者定義中繼資料的標籤，用於整理 Skills。
`sha256` `string` 僅供輸出。壓縮檔案系統的 SHA256 總和檢查碼。
`skillSource` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill.SkillSource`)`` 僅供輸出。Skill 的來源。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "displayName": string, "description": string, "license": string, "compatibility": string, "zippedFilesystem": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill.State`), "labels": { string: string, ... }, "sha256": string, "skillSource": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill.SkillSource`) } ``` |

### 狀態

Skill 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | Skill 的狀態未指定。 |
| `ACTIVE` | Skill 處於啟用狀態。 |
| `CREATING` | Skill 正在建立。 |
| `FAILED` | Skill 已建立，但處理失敗。 |
| `DELETING` | Skill 正在刪除。 |

### SkillSource

Skill 的來源（系統或使用者建立）。

| Enums ||
|---|---|
| `SKILL_SOURCE_UNSPECIFIED` | 技能來源未指定。 |
| `USER` | 技能由使用者建立。 |
| `SYSTEM` | 技能為系統技能。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/create` | 建立 Skill。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/delete` | 刪除 Skill。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/get` | 取得 Skill。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/list` | 列出 Skills。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/patch` | 更新 Skill。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve` | 擷取 skills。 |