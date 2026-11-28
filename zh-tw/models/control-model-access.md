---
title: "控管模型存取權"
original_title: "Control Model Access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access"
lastmod: "2026-11-20T00:24:58+00:00"
---

Model Garden 的組織政策可讓您集中控管使用者能存取的模型，以及他們能執行的動作。根據預設，任何有權使用 Gemini Enterprise Agent Platform 的人，都能使用 Model Garden 探索、自訂及部署各式各樣的 Google 與第三方模型。

舉例來說，如果您有一組已核准、可在正式環境中使用的 Google 與第三方模型，設定 Model Garden 政策就會很有幫助。您可以在組織、資料夾或專案層級定義政策，讓使用者只能存取已核准的模型。政策適用於所有主體。組織政策並非個別使用者的政策。詳情請參閱 [Organization Policy Service 簡介](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview)。

## 政策評估

在評估時，系統會檢視所有對特定資源有貢獻的政策，只合併適用的政策後再進行評估。任何明確的拒絕值都優先於任何明確的允許值。

舉例來說，假設您有一個資料夾政策拒絕某個特定模型，而專案政策允許同一個模型。假設這些政策會被合併，由於資料夾層級的明確拒絕政策優先，專案層級對該模型的存取會被拒絕。不過，如果您將專案政策設定為覆寫所有上層政策，專案層級就能存取該模型。

詳情請參閱 Resource Manager 文件中的 [瞭解階層評估](https://docs.cloud.google.com/resource-manager/docs/organization-policy/understanding-hierarchy)。

## 注意事項

- Model Garden 組織政策僅適用於 Model Garden 中的模型。舉例來說，此政策不適用於在 Gemini Enterprise Agent Platform Model Registry 中註冊的模型。
- 組織政策的允許與拒絕值合計不得超過 500 個。
- 對於自訂政策，您必須逐一指定每個模型，不能允許或拒絕一組模型。舉例來說，您不能拒絕所有第三方模型，或只允許對 Google 模型執行 predict 動作。

## 政策詳細資訊

設定政策時，您可以定義下列其中一種動作：

- 允許所有模型。
- 拒絕所有模型。
- 設定自訂政策規則，允許或拒絕特定模型清單。

根據預設，如果未設定或未繼承任何政策，所有模型與動作皆允許。

對於*自訂拒絕政策*，您會明確拒絕一份模型清單，並隱含允許所有其他模型。同樣地，對於*自訂允許政策*，您會明確允許一份模型清單，並隱含拒絕所有其他模型。

若要在自訂政策中指定模型與[模型動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt#actions)，請使用下列格式：

```
publishers/PUBLISHER/models/MODEL_NAME:ACTION
```

請替換下列值：

- `PUBLISHER`：擁有該模型、且為您政策適用對象的發布者名稱。
- `MODEL_NAME`：要允許或拒絕的模型名稱。
- `ACTION`：要納入政策的[模型動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt#actions)。

舉例來說，若要針對 Gemini 3.5 Flash 模型的預測定義政策規則，請指定
`publishers/google/models/gemini-3.5-flash:predict`。

完整格式的 ID
（`publishers/PUBLISHER/models/MODEL_NAME`）
也稱為*模型 ID*。若要查詢模型的模型 ID，請前往 Model Garden 中該模型的模型卡。如需模型卡連結，請參閱 [在 Model Garden 中探索 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中的模型清單。

> [!NOTE]
> **Note:** 部分端點使用專屬的發布者模型 ID，這類 ID 在 Model Garden 中沒有可見的模型卡。舉例來說，計算 Anthropic Claude 模型的 token 數量時，就會使用專屬的發布者模型 ID。如果您使用 `vertexai.allowedModels` 限制條件設定允許清單，除了目標 Claude 模型之外，還要將 `publishers/anthropic/models/count-tokens:predict` 加入允許值。詳情請參閱 [計算 Claude 模型的 token 數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt)。

### 模型動作

對於每個模型，您可以允許或拒絕下列動作：

- `predict`：指定使用者是否能透過受管理的 API（模型即服務），對模型進行線上與批次預測。
- `deploy`：對於沒有受管理 API 的模型，指定使用者是否能在 Google Cloud 上部署模型。舉例來說，此動作適用於 Google Cloud 控制台中的一鍵部署。
- `tune`：指定使用者是否能微調模型。

#### 為模型動作設定政策

您可以使用 Google Cloud 控制台或
Google Cloud CLI 為 Model Garden 設定政策。限制條件的名稱為
`vertexai.allowedModels`。如需設定政策的詳細資訊，請參閱
Resource Manager 文件中的下列主題：

- 如需 Google Cloud 控制台的操作說明，請參閱 [建立及管理組織政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies)。
- 如需 gcloud CLI 的操作說明，請參閱 [使用限制條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints)。

### 合作夥伴模型功能

對於合作夥伴模型，您可以控管下列功能的存取權：

- `web_search`：指定使用者是否能為合作夥伴模型使用網路搜尋。對於隸屬於組織的專案，此功能根據預設為拒絕，必須明確允許。
- `structured_outputs`：指定使用者是否能為合作夥伴模型使用結構化輸出。對於隸屬於組織的專案，此功能根據預設為拒絕，必須明確允許。

#### 為合作夥伴模型功能設定政策

您可以使用
`vertexai.allowedPartnerModelFeatures` 限制條件，允許合作夥伴模型使用 `web_search` 與 `structured_outputs`。由於合作夥伴模型功能根據預設為拒絕，此限制條件僅支援 `allowedValues`、
`allowAll` 與 `denyAll` 規則，不支援 `deniedValues` 清單。若要
設定或更新組織政策，您必須擁有 Organization Policy
Administrator 角色（`roles/orgpolicy.policyAdmin`）。

當 `vertexai.allowedPartnerModelFeatures` 不允許某項功能時，只有呼叫該功能的請求會失敗，並傳回 `HTTP 400 FAILED_PRECONDITION`
錯誤。未呼叫該功能的標準推論請求不會
受到影響，不隸屬於組織的專案也不會受到影響。

## 政策範例

下列政策範例採用 YAML 格式，這是您透過 gcloud CLI 設定政策時使用的格式。

### 拒絕一組模型並允許所有其他模型

下列範例拒絕對特定一組模型執行動作。

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
    values:
      deniedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

將 <var translate="no">ORGANIZATION_ID</var> 替換為您的 Google Cloud
組織 ID。詳情請參閱 [取得組織資源](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization#acquiring)。

### 允許一組模型並拒絕所有其他模型

下列範例允許對特定一組模型執行動作。

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
    values:
      allowedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

### 為合作夥伴模型啟用 `web_search`

若要為合作夥伴模型啟用 `web_search` 功能，您可以指定
下列項目：

- 特定發布者的所有模型的所有功能，例如：`publishers/anthropic`
- 特定發布者的所有模型的 `web_search` 功能，例如：`publishers/anthropic:web_search`
- 特定模型的所有功能，例如：`publishers/anthropic/models/MODEL_NAME`
- 特定模型的 `web_search` 功能，例如：`publishers/anthropic/models/MODEL_NAME:web_search`

下列範例顯示 `allowedValues` 支援的格式。請只納入
您想授予的最低存取層級：

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
    values:
      allowedValues:
      # Allow all features of this publisher
      - publishers/anthropic
      # Allow web_search across all models of this publisher
      - publishers/anthropic:web_search
      # Allow all features of this model
      - publishers/anthropic/models/MODEL_NAME
      # Allow web_search for this specific model
      - publishers/anthropic/models/MODEL_NAME:web_search
```

### 為合作夥伴模型啟用 `structured_outputs`

若要為合作夥伴模型啟用 `structured_outputs` 功能，您可以指定
下列項目：

- 特定發布者的所有模型的所有功能，例如：`publishers/anthropic`
- 特定發布者的所有模型的 `structured_outputs` 功能，例如：`publishers/anthropic:structured_outputs`
- 特定模型的所有功能，例如：`publishers/anthropic/models/MODEL_NAME`
- 特定模型的 `structured_outputs` 功能，例如：`publishers/anthropic/models/MODEL_NAME:structured_outputs`

下列範例顯示 `allowedValues` 支援的格式。請只納入
您想授予的最低存取層級：

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
    values:
      allowedValues:
      # Allow all features of this publisher
      - publishers/anthropic
      # Allow structured_outputs across all models of this publisher
      - publishers/anthropic:structured_outputs
      # Allow all features of this model
      - publishers/anthropic/models/MODEL_NAME
      # Allow structured_outputs for this specific model
      - publishers/anthropic/models/MODEL_NAME:structured_outputs
```

## 後續步驟

指南

### [在 Model Garden 中使用模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt)


在 Google Cloud 控制台中使用 Model Garden 的生成式模型。

指南

### [在 Model Garden 中測試模型功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart.md.txt)


使用 Model Garden 中的示範，快速查看並測試各種模型的功能。

<br />
