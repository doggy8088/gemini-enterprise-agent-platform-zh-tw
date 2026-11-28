---
title: "快速模式"
original_title: "Fast Mode"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode"
lastmod: "2026-11-24T22:25:09+00:00"
---

快速模式可加速 Gemini Enterprise Agent Platform 上受支援的 Anthropic Claude
模型的輸出 token 產生速度。它採用高速服務設定，
同時保留基礎模型的智慧與安全能力。您可以在線上預測請求的主體中設定 `"speed": "fast"`，
以啟用快速模式。

對於延遲敏感的互動式工作負載，若等待
token 產生會打斷開發人員或使用者的流程，請使用快速模式：

- **互動式代理式程式設計**：以人機協作的代理程式迭代多步驟的程式設計、重構與偵錯工作，無須切換上下文。
- **即時規劃**：互動式地收集存放區或營運上下文，並產生執行計畫。
- **事件應變**：在推論周轉時間至關重要時，分類生產環境警報並綜整修復步驟。

## 支援的模型與生命週期政策

快速模式在受支援 Claude 模型系列的最新版本上提供，
並在即將下架的版本上提供 30 天的過渡期。
Agent Platform 為下列模型支援快速模式：

- [Anthropic 的 Claude Fable 5.2 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2) (`claude-fable-5-2`)

<br />

當受支援模型系列的新版本推出時，該系列前一版本的快速模式會在新版本推出後 **30 天**下架。30 天的下架期結束後，對
前一模型版本附帶 `"speed": "fast"` 的請求會回傳 `HTTP 400`
（`INVALID_ARGUMENT`）錯誤。對該模型版本的標準速度請求
則繼續正常運作。如要繼續使用快速模式，請將您的請求更新為
以最新模型版本為目標，或從請求主體中移除 `"speed": "fast"`。

## 支援的位置

快速模式適用於下列受支援模型的 API 位置 ID：

- **全球（Anthropic 的 Claude Fable 5.2 on Google Cloud）**：`global`
- **美國多區域（Anthropic 的 Claude Fable 5.2 on Google Cloud）**：`us`
- **歐洲多區域（Anthropic 的 Claude Fable 5.2 on Google Cloud）**：`eu`

快速模式未公開支援直接區域端點。將
附帶 `"speed": "fast"` 的請求傳送到不提供快速模式的位置，
會回傳 `HTTP 400`（`FAILED_PRECONDITION`）錯誤。

## 事前準備

傳送快速模式請求前，請完成下列設定步驟。快速
模式使用與標準 Claude 請求相同的專案設定與 Model Garden 啟用方式。合作夥伴模型的額外設定詳情，請參閱
[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#before-you-begin)。

1. 前往下列任一 Model Garden 模型卡，點按 **Enable**，並完成任何模型專屬的條款或資料共用要求：
   - [前往 Anthropic 的 Claude Fable 5.2 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)

### 所需角色


如要取得將快速模式預測請求傳送至 Claude 模型所需的權限，

請管理員在您的 Google Cloud 專案上授予您
下列 IAM 角色：

- 將預測請求傳送至合作夥伴模型：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)


授予角色的詳細資訊，請參閱 [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 傳送快速模式請求

如要使用快速模式，請將請求傳送至標準的發布者模型端點（例如
`claude-fable-5-2`），並在頂層請求主體中設定 `"speed": "fast"`。無須 `anthropic-beta` 標頭，也沒有
需要在 Model Garden 中另外啟用的模型卡。

### REST

下列範例將預測請求傳送至
`global` 端點上的 `claude-fable-5-2`，
並啟用 `"speed": "fast"`。


使用任何請求資料前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID（例如 `my-agent-project`）。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：[支援快速模式的 Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-models)，例如 `claude-fable-5-2`（預設：`claude-fable-5-2`）。端點 URL 中一律指定基礎模型 ID。

本範例使用 `global` 端點。如要改用[受支援的多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-locations)，請參閱
[Specify
the multi-region endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#multi-region)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL:rawPredict
```


JSON 請求主體：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "speed": "fast",
  "max_tokens": 1024,
  "messages": [
    {
      "role": "user",
      "content": "Analyze the root cause of an HTTP 502 spike on an upstream GKE ingress controller and list three immediate mitigation steps."
    }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

回應是與下列類似的 JSON 物件。當請求
以快速模式提供服務時，`usage` 物件會包含
`"speed": "fast"`。

#### 回應

```
{
  "id": "msg_vrtx_01FastModeExample89ABcdEF",
  "type": "message",
  "role": "assistant",
  "model": "claude-fable-5-2",
  "content": [
    {
      "type": "text",
      "text": "Here are the most common root causes for an HTTP 502 spike on a GKE Ingress controller and three immediate mitigation steps..."
    }
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 34,
    "output_tokens": 218,
    "speed": "fast"
  }
}
```

### Python

使用 Anthropic Vertex SDK (`anthropic[vertex]`)，在呼叫
`client.messages.create()` 時傳入
`extra_body={"speed": "fast"}`：

```python
from anthropic import AnthropicVertex
from anthropic.types import Message


def generate_with_fast_mode(
    project_id: str = "PROJECT_ID",
) -> Message:
    client = AnthropicVertex(
        project_id=project_id,
        region="global",
    )

    message = client.messages.create(
        model="claude-fable-5-2",
        max_tokens=1024,
        extra_body={"speed": "fast"},
        messages=[
            {
                "role": "user",
                "content": (
                    "Analyze the root cause of an HTTP 502 spike on an upstream "
                    "GKE ingress controller and list three immediate mitigation "
                    "steps."
                ),
            }
        ],
    )
    print(message.model_dump_json(indent=2))
    return message
```

### 檢查所使用的速度

您可以檢查回應中的 `usage.speed` 欄位，驗證請求是否以快速模式提供服務：

- **快速模式**：`usage.speed` 存在且設定為 `"fast"`（在一元回應中，或串流回應的 `message_start` 或 `message_delta` 事件中）。
- **標準速度**：當您傳送標準請求（`"speed": "standard"` 或省略 `speed`）時，`usage.speed` 為 `"standard"` 或省略。

## 配額、監控與存取控制

快速模式使用專屬的容量與速率限制，與
標準速度流量隔離，同時沿用您專案對
基礎模型的存取設定。

### 配額

在全球與多區域端點上，快速模式請求會取用專屬的
[共用系列
配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas#shared-lineage-quotas) 儲存桶，
與標準速度模型配額分開。快速模式流量不會取用
您的標準 `anthropic-claude-fable` 配額，標準速度流量也不會
取用您的快速模式配額。

如要在 Google Cloud 控制台的
[Quotas and system limits](https://console.cloud.google.com/iam-admin/quotas) 頁面查看或申請提高快速模式配額，請以 `base_model` 篩選：

- `anthropic-claude-fable-fast`（適用於全球與多區域端點）

### 用量選項與 Provisioned Throughput

快速模式不支援 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)：

- **僅限 PayGo**：快速模式請求一律使用[隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)，即使您的專案已為基礎模型訂購有效中的 Provisioned Throughput 亦然。快速模式流量絕不會取用 Provisioned Throughput 訂單，也不會從中溢出。
- **`dedicated` 請求標頭會遭到節流**：請勿在快速模式請求中包含 `X-Vertex-AI-LLM-Request-Type: dedicated` HTTP 標頭（或 gRPC 中繼資料）。快速模式沒有 Provisioned Throughput 配額，且 `dedicated` 請求無法溢出至隨用隨付。因此，附帶 `X-Vertex-AI-LLM-Request-Type: dedicated` 的快速模式請求會回傳 `HTTP 429`（`RESOURCE_EXHAUSTED`）錯誤。請改為省略該標頭，或將 `X-Vertex-AI-LLM-Request-Type: shared`。

### 監控快速模式指標

在 Cloud Monitoring 中，快速模式流量回報的
`model_user_id="claude-fable-5-2-fast"` 與基礎模型 ID
（`claude-fable-5-2`）不同。在 Metrics Explorer 中以
`model_user_id="claude-fable-5-2-fast"` 篩選，即可分別監控
快速模式與標準速度流量的請求數量、token 用量與延遲。

> [!CAUTION]
> **警告：** `claude-fable-5-2-fast` 僅是監控指標標籤，並非可呼叫的模型 ID。一律將 API 請求傳送至基礎模型 ID（例如 `claude-fable-5-2`），並在請求主體中附帶 `"speed": "fast"`。在端點 URL 中呼叫 `claude-fable-5-2-fast` 會回傳 `HTTP 404`（`NOT_FOUND`）錯誤。

### 存取控制與機構政策

快速模式使用與基礎模型相同的[所需角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#required-roles)與
Model Garden 啟用狀態。若請求
回傳 `403 PERMISSION_DENIED`，請確認您的主體擁有
Agent Platform User 角色 (`roles/aiplatform.user`)，且
基礎模型已在 Model Garden 中啟用。

若您的機構強制執行 `constraints/vertexai.allowedModels`
機構政策限制，快速模式受基礎模型的
`:predict` 值治理（例如
`publishers/anthropic/models/claude-fable-5-2:predict`）：

- 允許 `publishers/anthropic/models/claude-fable-5-2:predict`，即同時允許對 `claude-fable-5-2` 的標準速度與快速模式請求。
- 拒絕 `publishers/anthropic/models/claude-fable-5-2:predict`，即同時封鎖標準速度與快速模式請求。

機構政策的詳細資訊，請參閱 [Control access to
Model Garden models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

## 定價

快速模式一律使用[隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)計費，且
定價與標準速度請求分開：

- **Tokens**：所有 token 類型的定價皆為**標準速度 token 費率的 2 倍**（輸入、輸出、5 分鐘與 1 小時快取寫入，以及快取命中 tokens）。
- **Web search**：[Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) 工具呼叫以**標準（1 倍）費率**計費。

用量會以基礎模型的 Google Cloud SKU 計費，並附帶快速模式標籤。
區域與全球 token 費率請參閱 [Agent Platform 定價
頁面](https://cloud.google.com/model-garden/partner-models/pricing#anthropics-claude-models)。

## 限制與錯誤處理

使用快速模式時，請留意下列限制：

- **不支援 Provisioned Throughput**：快速模式不支援 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)，一律使用隨用隨付。傳送附帶 `X-Vertex-AI-LLM-Request-Type: dedicated` 標頭的快速模式請求，會回傳 `HTTP 429`（`RESOURCE_EXHAUSTED`）錯誤。
- **不支援批次預測**：快速模式是為互動式即時推論設計，不支援[批次
  預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch)。
- **提示詞快取隔離**：[提示詞
  快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching)不會在標準速度與快速模式請求之間共用。以標準速度寫入的快取條目，在快速模式下不會產生快取命中。同樣地，快速模式的快取條目在標準速度下也不會產生快取命中。
- **不靜默降級**：若附帶 `"speed": "fast"` 的請求無法以快速模式提供服務，Agent Platform 會回傳錯誤，而不會退回標準速度。

下表彙整了無效或不受支援的
快速模式請求所回傳的錯誤：

| HTTP 狀態與代碼 | 錯誤訊息 | 原因與修復方式 |
|---|---|---|
| `400 INVALID_ARGUMENT` | `Fast mode (speed: fast) is not supported for this model.` | 目標模型不提供快速模式，或其快速模式已在較新模型版本推出 30 天後下架。請以[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-models)為目標，或移除 `"speed": "fast"`。 |
| `400 INVALID_ARGUMENT` | `Invalid value for speed; expected "standard" or "fast".` | `speed` 欄位包含不受支援的值，或不是字串。請指定 `"fast"` 或 `"standard"`。 |
| `400 INVALID_ARGUMENT` | `Invalid request body: duplicate keys or malformed JSON.` | JSON 請求主體包含重複的金鑰（例如重複的 `"speed"` 金鑰）或格式錯誤的 JSON 語法。請傳送有效的 JSON，且只包含單一 `"speed"` 金鑰。 |
| `400 INVALID_ARGUMENT` | `Fast mode is not supported for batch prediction.` | 請求以 `"speed": "fast"` 提交至批次預測工作。批次工作負載請移除 `"speed": "fast"`。 |
| `400 FAILED_PRECONDITION` | `Fast mode is not available in this location.` | 快速模式未部署於所請求的區域。請將請求路由至其中一個[支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-locations)。 |
| `404 NOT_FOUND` | `Publisher Model ... was not found` | 請求 URL 以監控指標標籤 (`claude-fable-5-2-fast`) 為目標，而非可呼叫的模型 ID。請以基礎模型 ID (`claude-fable-5-2`) 為目標，並在請求主體中傳入 `"speed": "fast"`。 |
| `429 RESOURCE_EXHAUSTED` | `Too many requests. Exceeded the provisioned throughput` | 請求同時包含 `"speed": "fast"` 與 `X-Vertex-AI-LLM-Request-Type: dedicated` 標頭。快速模式不支援 Provisioned Throughput，一律使用隨用隨付；請移除 `X-Vertex-AI-LLM-Request-Type: dedicated`（或將其設為 `shared`）。 |
| `429 RESOURCE_EXHAUSTED` | Quota exceeded for `anthropic-claude-fable-fast` | 您的專案在該位置已超過其快速模式 QPM、輸入 TPM 或輸出 TPM 配額。請以指數退避方式重試，或為 `anthropic-claude-fable-fast` 申請提高配額。 |

## 處理快速模式錯誤

由於 Agent Platform 不會靜默降級快速模式請求，
當快速模式無法使用時，由您的應用程式決定後續處理方式。例如，快速模式會在[下一個版本推出 30 天後
下架](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode#supported-models)，或某個位置可能不提供快速模式。下列
Python 範例會比對特定的快速模式錯誤訊息，讓
不相關的 `HTTP 400` 錯誤仍能浮現。

### 退回標準速度

對於可容忍較高延遲的工作負載，攔截快速模式
可用性錯誤，並以標準速度重試請求：

```python
import anthropic
from anthropic import AnthropicVertex
from anthropic.types import Message

# Errors that mean fast mode isn't available for this model or location.
_FAST_MODE_UNAVAILABLE = (
    "Fast mode (speed: fast) is not supported for this model.",
    "Fast mode is not available in this location.",
)


def generate_with_standard_fallback(
    project_id: str = "PROJECT_ID",
    region: str = "LOCATION",
    model: str = "claude-fable-5-2",
) -> Message:
    client = AnthropicVertex(project_id=project_id, region=region)
    messages = [{"role": "user", "content": "PROMPT"}]
    try:
        return client.messages.create(
            model=model,
            max_tokens=1024,
            messages=messages,
            extra_body={"speed": "fast"},
        )
    except anthropic.BadRequestError as e:
        if not any(msg in str(e) for msg in _FAST_MODE_UNAVAILABLE):
            raise
        # Fast mode isn't available: retry at standard speed.
        return client.messages.create(
            model=model,
            max_tokens=1024,
            messages=messages,
        )
```

請替換下列內容：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `LOCATION`：[支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-locations)，例如 `global`（預設：`global`）。
- `PROMPT`：要傳送給模型的提示詞文字。

### 改用下一個模型版本

如要在您的模型版本下架後繼續使用快速模式，請以下一個版本並以快速模式重試請求：

```python
import anthropic
from anthropic import AnthropicVertex
from anthropic.types import Message

_FAST_MODE_NOT_SUPPORTED = (
    "Fast mode (speed: fast) is not supported for this model."
)


def generate_with_next_version(
    project_id: str = "PROJECT_ID",
    region: str = "LOCATION",
    model: str = "CURRENT_MODEL",
    next_model: str = "NEXT_MODEL",
) -> Message:
    client = AnthropicVertex(project_id=project_id, region=region)
    messages = [{"role": "user", "content": "PROMPT"}]
    try:
        return client.messages.create(
            model=model,
            max_tokens=1024,
            messages=messages,
            extra_body={"speed": "fast"},
        )
    except anthropic.BadRequestError as e:
        if _FAST_MODE_NOT_SUPPORTED not in str(e):
            raise
        # Fast mode is retired on this version: use the next version.
        return client.messages.create(
            model=next_model,
            max_tokens=1024,
            messages=messages,
            extra_body={"speed": "fast"},
        )
```

請替換下列內容：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `LOCATION`：[支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-locations)，例如 `global`（預設：`global`）。
- `CURRENT_MODEL` 與 `NEXT_MODEL`：您使用的模型版本（例如 `claude-fable-5-2`）與同一模型系列的下一個版本。
- `PROMPT`：要傳送給模型的提示詞文字。

下一個版本的模式僅處理模型下架錯誤。若該
位置不提供快速模式，下一個版本也無法解決此錯誤。
請改為將請求路由至[支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt#supported-locations)。

## 後續步驟

- [使用 Claude 模型請求預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt)
- [Anthropic Claude 模型的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt)
- [提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt)
- [控管 Model Garden 模型的存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)
