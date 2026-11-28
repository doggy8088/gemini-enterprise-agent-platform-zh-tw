---
title: "使用 Gemini Deep Research 代理程式"
original_title: "Use Deep Research"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product is in Preview. This product is a Pre-GA offering,
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service
> Specific Terms](https://cloud.google.com/terms/service-terms#1), and the [Additional
> Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos). Pre-GA products and features
> may have limited support, and changes to pre-GA products and features may
> not be compatible with other pre-GA versions. For more information, see the
> [launch
> stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> Pre-GA offerings are in various stages of internal testing and review. As
> such, do not use proprietary, sensitive, or other confidential data with
> these models. These models are made available to Customers solely for
> limited testing and evaluation, and may not be used for commercial or
> production purposes.

<br />

Gemini Deep Research 代理程式是一個受管理的 AI 代理程式，旨在規劃、
執行並綜合複雜的多步驟研究工作流程。此代理程式由
Gemini 驅動，能在多元的資訊版圖中導覽，包括
公開網路與私人企業資料，以產生全面且
附有出處的報告，加速明智的決策。

> [!NOTE]
> 若要查看如何使用 Gemini Deep Research 代理程式的範例，
> 請在下列其中一個環境中執行「Introduction to Gemini Deep Research Agent」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fdeep-research%2Fintro_deep_research.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/deep-research/intro_deep_research.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)

本頁說明如何使用 Gemini Deep Research 代理程式，包括其主要
功能與限制、如何開始研究工作，以及如何處理
逾時與錯誤處理。

## 何時使用 Deep Research

Deep Research 是一個代理程式，不只是一個模型。它最適合
採用非同步分析方式的工作負載，而非
低延遲聊天。

在規劃專案時，請考量 Deep Research 的下列優勢：

- **迭代流程**：Deep Research 不像
  標準聊天模型那樣產生即時回應，而是遵循有條理的
  多步驟工作流程：規劃 \> 多來源搜尋 \>
  迭代 \> 輸出。

- **進階工作負載**：Deep Research 專為
  處理複雜工作而設計，例如盡職調查、市場分析
  與競爭版圖分析。

- **廣泛的資料接地**：Gemini Deep Research 代理程式可以同時查詢並綜合
  各種資料來源的資訊。這包括遠端 MCP 伺服器、
  機構內部知識，以及從上傳檔案或
  資料夾直接取得的上下文。

- **精美的報告**：它能產生全面且附有出處的報告，並可
  包含可直接用於簡報的視覺內容。這些內容包括財務圖表、
  內嵌資訊圖表與市場定位矩陣，皆使用 HTML 與圖片模型產生。

- **高度可引導性**：您可以直接在提示詞中大幅自訂最終輸出。
  這包括設定特定語氣（例如
  技術性或高階主管風格）、定義嚴格的格式，或請求
  結構化資料表。

下表從延遲、輸出，以及各自最適合的用途等
多個指標，比較 Gemini Deep Research 代理程式與標準
Gemini 模型：

| 功能 | 標準 Gemini 模型 | Gemini Deep Research 代理程式 |
|---|---|---|
| 延遲 | 秒 | 分鐘 |
| 流程 | 產生 → 輸出 | 規劃 → 多來源搜尋 → 迭代 → 輸出 |
| 輸出 | 對話風格的文字與程式碼 | 附有內嵌圖表與圖片的詳細出處報告 |
| 最適合 | 聊天機器人、資訊擷取、摘要 | 市場分析、深入研究、競爭版圖分析 |

## 主要功能

Deep Research 提供下列功能與
能力：

- **以多個來源接地**，包括：
  - 遠端 MCP 伺服器
  - [使用 Agent Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt)
  - [使用 Google Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) 或 [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt)，兩者皆以適合企業工作負載的嚴格隱私與篩選標準為後盾
  - 內嵌檔案與資料夾上傳（例如 PDF 與試算表），讓您可以將上下文直接放入研究工作流程並取得出處
- **圖片與圖表輸出**：產生包含可直接用於簡報之素材的詳細報告，例如內嵌資訊圖表、市場定位矩陣圖表與財務績效圖表
- **內嵌出處標示**

## 如何使用 Deep Research

您可以使用 Google Gen AI SDK 或直接 REST API
請求，透過全域端點
（**v1beta1**）存取 Gemini Deep Research 代理程式。使用範例請參閱 [Introduction to
Gemini Deep Research Agent 筆記本（位於
GitHub）](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)。

## 事前準備

<br />

## 開始 Deep Research 工作

研究工作涉及迭代搜尋、擷取與分析，可能需要數
分鐘才能完成。您必須將 `background` 設為 `True`，以非同步方式執行 Gemini Deep Research 代理程式。

您可以搭配或不搭配串流使用 Gemini Deep Research 代理程式：

- **輪詢（非串流）**：將 `background=True`（並可選擇性地設定 `stream=False`）。API 會立即傳回 `Interaction` 物件。您可以使用 `id` 屬性輪詢互動，直到狀態從 `in_progress` 轉換為 `completed` 或 `failed`。
- **串流**：將 `background=True` 與 `stream=True`，即可在研究進行時接收即時更新。詳情請參閱[串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt#streaming)。

您也可以將代理程式設定為使用[延遲層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling)，
該層級會自動將背景工作排程至離峰時段，並提供 50%
折扣費率。若要使用延遲層級，在建立工作時 `stream` 必須設為 `False`。

### Python

```python

import time
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

interaction = client.interactions.create(
  input="Analyze competitive positioning for solar energy providers.",
  agent="deep-research-preview-04-2026",
  background=True,
  stream=False,
  service_tier="deferred"
)

print(f"Research started: {interaction.id}")

while True:
  interaction = client.interactions.get(interaction.id)
  if interaction.status == "completed":
    print(interaction.steps[-1].content[0].text)
    break
  elif interaction.status == "failed":
    print(f"Research failed: {interaction.error}")
    break
  time.sleep(10)
      
```

### REST

```sh
PROJECT_ID=PROJECT_ID;
curl --max-time 3600 --keepalive-time 10 -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/global/interactions" \
    -d '{
      "input": "Research the history of Google TPUs.",
      "agent": "deep-research-preview-04-2026",
      "background": true,
      "stream": false,
      "service_tier": "deferred"
    }'
```

API 會立即傳回 `interaction_id`。您可以使用此 ID 輪詢
狀態，或重新連線至串流。

## 串流

Deep Research 支援串流，可即時接收
研究進度的更新，包括思考摘要、文字輸出與
產生的圖片。使用串流時，請將 `background=True` 與 `stream=True`。

下列範例會開始一項研究工作，並以自動重新連線方式處理串流。它會追蹤 `interaction_id` 與
`last_event_id`，以便連線中斷時能從
中斷處恢復。

```python

from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

interaction_id = None
last_event_id = None
is_complete = False

def process_stream(stream):
  global interaction_id, last_event_id, is_complete
  for event in stream:
    if event.event_type == "interaction.created":
      interaction_id = event.interaction.id
    if event.event_id:
      last_event_id = event.event_id
    if event.event_type == "step.delta":
      if event.delta.type == "text":
        print(event.delta.text, end="", flush=True)
      elif event.delta.type == "thought":
        print(f"Thought: {event.delta.text}", flush=True)
    elif event.event_type in ("interaction.completed", "error"):
      is_complete = True

stream = client.interactions.create(
  input="Research the history of Google TPUs.",
  agent="deep-research-preview-04-2026",
  background=True,
  stream=True,
  agent_config={"type": "deep-research", "thinking_summaries": "auto"},
)

process_stream(stream)

while not is_complete and interaction_id:
  status = client.interactions.get(interaction_id)
  if status.status != "in_progress":
    break
  stream = client.interactions.get(
    id=interaction_id, stream=True, last_event_id=last_event_id,
  )
  process_stream(stream)
```

## 重新連線至互動串流

若要恢復中斷的串流，請使用原始的
`interaction_id` 送出 GET 請求。API 會先重播工作階段開始以來的所有過去事件，再繼續提供即時更新。

### Python

```python

response = client.interactions.get(
  id = 'INTERACTION_ID',
  stream=True
)
for chunk in response:
  print(chunk)
      
```

### REST

```sh
PROJECT_ID=PROJECT_ID;
INTERACTION_ID=INTERACTION_ID

curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/global/interactions/${INTERACTION_ID}"
```

## 工具

Deep Research 支援多種內建與外部工具。
依預設（未提供 tools 參數時），代理程式可存取
Google Search 與 URL Context。您可以明確指定工具，以限制
或擴充代理程式的功能。支援的工具包括下列各項：

| 工具 | Key | 備註 |
|---|---|---|
| Google Search | `google_search` | 搜尋公開網路。預設啟用。 |
| MCP servers | `mcp_server` | 連線至遠端 MCP 伺服器以存取外部工具。 |
| Web Grounding for Enterprise | `enterprise_web_search` | 具備額外法規遵循控制的網路搜尋。 |
| Gemini Enterprise Agent Platform 上的 Agent Search | `vertex_ai_search` | 搜尋您的網站資料或文件集。 |

### Google Search

下列設定將 Google Search 啟用為唯一的工具：

```python

interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="What are the latest developments in quantum computing?",
  tools=[{"type": "google_search"}],
  background=True,
  stream=True
)
```

### MCP servers

在工具設定中提供伺服器名稱與 URL。您也可以傳入
驗證憑證，並限制代理程式可呼叫的工具。

請參閱下列參考資料：

| 欄位 | 類型 | 必填 | 說明 |
|---|---|---|---|
| `type` | string | 是 | 必須為 `"mcp_server"`。 |
| `name` | string | 否 | MCP 伺服器的顯示名稱。 |
| `url` | string | 否 | MCP 伺服器端點的完整 URL。 |
| `headers` | object | 否 | 隨每個傳送至伺服器的請求一併送出的鍵值對 HTTP 標頭（例如驗證 token）。 |
| `allowed_tools` | array | 否 | 限制代理程式可呼叫該伺服器的哪些工具。 |

請參閱下列範例：

```python

interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="How to deploy an app to Cloud Run on Google Cloud?",
  tools=[
    {
      "type": "mcp_server",
      "name": "Google Cloud Developer Knowledge",
      "url": "https://developerknowledge.googleapis.com/mcp",
      "headers": {"Authorization": "Bearer token"},
    }
  ],
  background=True,
  stream=True
)
```

### Web Grounding for Enterprise

Web Grounding for Enterprise 讓機構能以
安全、合規且最新的網路資料為生成式 AI 回應接地。它讓開發人員與企業
能將 AI 模型連線至網際網路，同時不損害資料隱私或
法規遵循。

請參閱下列範例：

```python

interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="Research on the latest trend on AI",
  tools=[
    {
      "type": "google_search",
      "search_type": ["enterprise_web_search"],
    }
  ],
  background=True,
  stream=True
)
```

## 多模態輸入

Deep Research 支援多模態輸入，包括圖片
與文件（PDF），讓代理程式能分析視覺內容，
並在所提供輸入的上下文中進行網路研究。

請參閱下列範例：

```python

prompt = """
Analyze the interspecies dynamics and behavioral risks present
in the provided image of the African watering hole. Specifically, investigate
the symbiotic relationship between the avian species and the pachyderms
shown, and conduct a risk assessment for the reticulated giraffes based on
their drinking posture relative to the specific predator visible in the
foreground.
"""

interaction = client.interactions.create(
  input=[
    {"type": "text", "text": prompt},
    {
      "type": "image",
      "uri": "https://storage.googleapis.com/generativeai-downloads/images/generated_elephants_giraffes_zebras_sunset.jpg"
    }
  ],
  agent="deep-research-preview-04-2026",
  background=True,
  stream=True
)

print(f"Research started: {interaction.id}")

while True:
  interaction = client.interactions.get(interaction.id)
  if interaction.status == "completed":
    print(interaction.steps[-1].content[0].text)
    break
  elif interaction.status == "failed":
    print(f"Research failed: {interaction.error}")
    break
  time.sleep(10)
```

## 文件處理

您可以直接將文件作為多模態輸入傳入。代理程式會分析
所提供的文件，並以其內容為依據進行接地研究。

請參閱下列範例：

```python

interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input=[
    {"type": "text", "text": "What is this document about?"},
    {
      "type": "document",
      "uri": "https://arxiv.org/pdf/1706.03762",
      "mime_type": "application/pdf",
    },
  ],
  background=True,
  stream=True
)
```

## 可引導性與格式

您可以透過在提示詞中提供特定的格式
指示，引導代理程式的輸出。這讓您可以將報告組織成特定的
章節與小節、納入資料表，或針對
不同受眾調整語氣，例如「technical」、「executive」或「casual」。

在輸入文字中明確定義輸出。請參閱下列範例：

```python

prompt = """
Research the competitive landscape of EV batteries.

Format the output as a technical report with the following structure:
1. Executive Summary
2. Key Players (Must include a data table comparing capacity and chemistry)
3. Supply Chain Risks
"""

interaction = client.interactions.create(
    input=prompt,
    agent="deep-research-preview-04-2026",
    background=True,
    stream=True
)
```

## API 參考資料

本節提供使用
Gemini Deep Research 代理程式的 API 參考資訊。

詳情請參閱
[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)。

### 方法：interactions.create

**完整名稱：** `projects.locations.interactions.create`

啟動新的 Deep Research 工作階段。

#### 端點

post `https://aiplatform.googleapis.com/v1beta1/{parent}/interactions`

#### 請求主體參數

請求主體參數可包括下列各項：

| 參數 | 類型 | 說明 |
|---|---|---|
| `agent` | `string` | 必填。指定代理程式 ID 代碼（例如 `deep-research-preview-04-2026`）。 |
| `background` | `boolean` | 必填。以非同步方式執行互動。必須設為 `true`。 |
| `stream` | `boolean` | 選填。啟用串流。預設為 `false`。 |
| `input` | `array` 或 `string` | 必填。包含使用者輸入的清單。僅支援單一物件。 |
| `tools` | `array` | 覆寫預設工具。支援 `google_search`、`external_data_mcp`、`vertex_search` 等。 |
| `service_tier` | `string` | 設為 `deferred` 以使用[延遲層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)，該層級會自動將背景工作排程至離峰時段。 |

## 逾時與錯誤處理

當您與代理程式互動時，可能會遇到連線逾時或
系統錯誤。本節說明如何辨識並解決軟性逾時
與硬性失敗。

### 軟性逾時

軟性逾時是指 Interactions API 連線中斷，而代理程式
仍在處理請求的情況。代理程式會繼續在
背景執行該請求。

若要恢復工作階段並查看重播的事件，請使用
您的 `interaction_id` 重新連線至串流。請參閱[重新連線至互動串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt#reconnect)。

### 硬性失敗

硬性失敗是指代理程式或內部系統錯誤完全終止
代理程式上下文的情況。這些錯誤通常會傳回 `HTTP 500` 狀態
碼。常見原因包括超過 120 分鐘的執行時間上限，或
遭遇系統故障。

若要解決此失敗，請停止目前的工作階段，並在開始新工作階段之前
先完善您的查詢。

## 最佳做法

讓自主代理程式存取網路與您的檔案，會帶來
獨特的動態特性。在實作專案時，請考量下列最佳做法：

- **針對未知情況給予提示**：明確指示代理程式如何處理
  缺少的資料。例如，告訴它在某個數字無法取得時要加以說明，
  而不是自行估算。

- **避免提示詞注入風險**：確保上傳的檔案來自
  信任的來源，因為惡意檔案可能包含旨在
  操縱代理程式輸出的隱藏文字。

- **避免資料外洩**：在要求代理程式
  摘要敏感的內部資料，同時又讓它能存取
  瀏覽公開網路時，務必格外謹慎。

- **驗證出處**：雖然已套用企業級篩選，仍請務必
  驗證回應中提供的出處，確保網路來源
  值得信賴。

## 限制

在規劃專案時，請考量下列限制：

- **僅限單輪**：僅支援單輪查詢。不支援使用
  API 的 `previous_interaction_id` 欄位。

- **企業安全性**：在 Preview 期間，不支援客戶管理的加密金鑰
  （CMEK）與 VPC Service Controls。多區域資料落地
  限制正在評估中。

- **快取**：此服務預設啟用隱含快取。
  無法將其關閉。

- **資料保留**：提示詞與產生的輸出會保留七天
  以供標準處理。使用「使用 Google Search 接地」時，
  Google 會將提示詞、上下文資訊與產生的輸出保留
  三天，以供偵錯與測試。若您使用
  「使用 Google Search 接地」，便無法關閉此資訊的
  儲存。若您需要零資料保留，建議使用
  Web Grounding for Enterprise。

## 定價

Deep Research 使用 Gemini 的進階推理
功能來執行多步驟的代理程式研究工作。帳單包括模型
使用量（tokens）與工具執行（搜尋與接地）。

對於背景工作，您可以使用[延遲
層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling)
以取得折扣。

詳情請參閱
[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

### 成本追蹤

依預設，Gemini Deep Research 代理程式會自動將
`is_deep_research` 使用者標籤套用到其操作。在 Google Cloud 中，標籤是
用於組織資源並追蹤整個基礎架構成本的
輕量鍵值對。

- **自動標籤**：您不需要在 API 請求中手動設定此標籤；
  代理程式預設會為所有已執行的工作納入 `is_deep_research` 標籤。

- **帳單篩選**：Deep Research 帳單報表可
  使用 `is_deep_research` 帳單標籤進行篩選。

- **全面追蹤**：`is_deep_research` 帳單標籤同時適用於
  您的模型使用量（輸入與輸出 tokens）與工具執行
  （搜尋與接地使用量）。這有助於您彙總並計算
  非同步研究工作流程的總成本。

> [!NOTE]
> **注意：** 如需瞭解在整個 Google Cloud 環境中使用標籤進行資源組織與成本分攤的更廣泛策略，請參閱 [Resource Manager 的標籤文件](https://docs.cloud.google.com/resource-manager/docs/labels-overview)。

## 配額

為了因應更高的流量、並行背景工作或更繁重
的研究負載，您可以直接在 Google Cloud 專案中，請求提高 Agent Platform API
的配額。

若要提高配額，請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 **Quotas \& system limits** 頁面。

   [前往 Quotas and system limits](https://console.cloud.google.com/iam-admin/quotas)
2. 確認您已選取正在執行 Deep Research
   工作負載的正確專案。

3. 在篩選搜尋框中，搜尋 **Agent Platform API**
   （`aiplatform.googleapis.com`），以找到相關的代理程式與
   互動配額。

4. 選取您需要調整的特定配額限制。

5. 按一下 **Edit quotas**。

6. 在 **Quota changes** 對話框的 **New value** 欄位中，輸入您
   請求的限制。請在請求說明中提供清楚的理由。
   提及您具體的 Deep Research 使用案例、
   背景執行需求與預期流量模式，有助於
   加速核准流程。

7. 按一下 **Submit request**。

> [!NOTE]
> **注意：** 配額提高請求通常需要幾個工作天才能處理。強烈建議您監控使用量，並在正式環境上線或預期使用量激增之前，提前主動提出提高請求。

## 法規遵循與安全性

本節說明您的資料如何保留與快取，並列出
Preview 期間不支援的安全控制。

### 資料保留

提示詞與產生的輸出會保留七（7）天，以供標準
處理。

如 [Service Specific Terms](https://cloud.google.com/terms/service-terms) 第 19 節「Generative AI Services: Grounding with Google Search」
所述，
Google 會儲存客戶可能提供的提示詞與上下文資訊，以及
產生的輸出三（3）天，目的在於建立接地的
結果與搜尋建議，而這些儲存的資訊可能會用於
支援「使用 Google Search 接地」之系統的偵錯與測試。
若您使用「使用 Google Search 接地」，便無法停用此資訊的儲存。
若您需要零資料保留，我們建議使用
[Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt)。

### 快取

Deep Research 預設啟用[隱含快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)，
且無法關閉。

### 安全控制

下列安全控制在 Preview 期間不支援：

- 客戶管理的加密金鑰（CMEK）
- VPC Service Controls (VPC-SC)
- Access Transparency (AXT)
- 資料落地
- 多區域資料落地

## 後續步驟

參考資料

### [Interactions API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)


瞭解可讓您與代理程式互動的 Interactions API。

教學課程

### [筆記本：Introduction to Gemini Deep Research Agent](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)


透過 GitHub 上的這個 Deep Research Python 筆記本開始使用。
