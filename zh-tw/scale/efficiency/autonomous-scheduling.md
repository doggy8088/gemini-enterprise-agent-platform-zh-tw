---
title: "自主排程"
original_title: "Autonomous Scheduling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling"
lastmod: "2026-12-04T00:47:26+00:00"
---

部署多步驟代理式工作流程（例如大規模文件綜整與長時間執行的研究）時，在即時模型上執行背景代理程式，可能造成不必要的基礎架構壓力，並觸發資源耗盡 (429) 錯誤。

Gemini Enterprise Agent Platform 提供*延遲層級*，這是一種
專為可容忍延遲的工作負載設計、以輸送量最佳化的排程器。排程器不會以處理即時聊天查詢的
同等即時急迫性對待長時間執行的自主工作，而是將您
複雜的多步驟代理程式工作流程排入離峰時段佇列，以追求高成功率
與整體輸送量。

當您使用延遲層級提交請求時，API 會以非同步方式接受工作
並立即傳回互動 ID。延遲層級具有下列特點：

- **折扣費率**：與標準請求相比，您可享有模型推論價格 50% 的折扣
  ，藉此在正式環境中管理代理程式成本。如需更多資訊，請參閱
  [Pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

- **更高的輸送量**：延遲層級將您繁重的非同步工作負載移至
  離峰時段，減輕 429 錯誤（模型容量限制）與速率限制，讓 Standard Tier 配額能留給您的即時正式環境需求。

- **完成逾時**：延遲層級的目標是在 24 小時內完成 95% 的工作。
  如果工作未在此期限內完成，就會過期
  並轉換為 `failed` 狀態。實際在佇列中花費的時間
  取決於目前區域叢集的容量與需求。

## 使用案例

延遲層級適合可容忍數小時周轉時間的使用案例，例如下列範例：

- **金融**：每日或每週的股票與市場研究。

- **法律與法規遵循**：多文件的法規與併購
  盡職調查。

- **策略**：持續的競爭情報與趨勢綜整。

- **安全性**：程式碼庫弱點掃描與修復。

## 支援的代理程式

您可以為下列代理程式設定自主代理程式排程。選取
代理程式即可跳至其設定說明：

- [Agent Development Kit (ADK) 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#schedule-adk-agent)
- [Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#schedule-deep-research)

如要直接在 Gemini 模型上執行自訂或第三方代理程式迴圈，
請參閱[使用 Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)。

## 排程 ADK 代理程式

在 [ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt) 中，您是在每次呼叫時於 `RunConfig` 上設定 `service_tier`
參數，而不是在代理程式或模型上設定固定層級。設定 `service_tier=ServiceTier.DEFERRED` 會將每次
模型呼叫排入離峰容量集區，而預設的
`ServiceTier.STANDARD` 則以同步方式執行。這種逐次執行的設定，讓單一代理程式
定義能同時服務互動式請求與離線批次工作流程。

當您為 ADK 代理程式送出延遲請求時，
ADK 會為您自動處理背景提交、輪詢與擷取：

1. ADK 以啟用背景執行的方式提交模型請求，後端傳回狀態為 `queued` 或 `in_progress` 的互動 ID。
2. 當互動仍處於待處理狀態時，ADK 會以指數退避方式輪詢後端。
3. 當互動達到最終狀態時，ADK 會將已完成的互動轉換為標準模型回應事件，供您透過 runner 介面取用。

本節涵蓋排程 ADK
代理程式的下列工作：

- 在啟用延遲層級之前，[檢視需求與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#adk-limitations)。
- 使用 `RunConfig(service_tier=ServiceTier.DEFERRED)`，[在延遲層級上執行 ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#run-adk-deferred)。
- 在 Agent Runtime、Cloud Run 或 Google Kubernetes Engine (GKE) 上[部署延遲 ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#deploy-adk-deferred)。
- [強制執行用戶端期限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt#adk-client-deadline)，限制用戶端等待時間。

如需 ADK 中 `ServiceTier` 設定的更多資訊，
請參閱 ADK 文件中的
[Deferred scheduling](https://adk.dev/agents/models/google-gemini/deferred-schedule/)。

### ADK 代理程式的限制

在延遲層級上排程
ADK 代理程式時，請考量下列需求與限制：

- **需要 Interactions API**：服務層級僅適用於已設定使用 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 的模型，例如 `Gemini(use_interactions_api=True)`。標準內容生成模型與 `ManagedAgent` 會忽略 `service_tier`。
- **與 token 串流不相容**：延遲執行無法與 `RunConfig` 中的 `StreamingMode.SSE` 併用。呼叫 `/run_sse` 時，請省略 `streaming` 或設定 `"streaming": false`。同時傳入 `"streaming": true` 與 `"service_tier": "deferred"` 會傳回 HTTP `422 Unprocessable Entity`。
- **HTTP 連線限制**：在 `adk api_server` 上，`/run` 與 `/run_sse` 會在佇列等待期間保持 HTTP 連線開啟。如果 Proxy 或平台逾時關閉連線（例如 Cloud Run 的 60 分鐘限制），用戶端輪詢就會停止。後端互動仍會執行至完成並產生費用。
- **逐輪佇列延遲**：在多輪或工具呼叫工作流程中，每個模型輪次都會提交個別的互動請求。每個輪次都會產生各自的離峰佇列等待。
- **重啟後無法接續進行中的工作**：ADK 不會將進行中的互動 ID 保存至工作階段儲存空間，也不會重新接回已中斷的互動。停止用戶端處理程序會放棄待處理的輪詢迴圈，後續呼叫會啟動新的互動。

### 在延遲層級上執行 ADK 代理程式

如要在延遲層級上排程 ADK 代理程式，請將 Gemini 模型設定為 `use_interactions_api=True`，並在呼叫 runner 時傳入
`RunConfig(service_tier=ServiceTier.DEFERRED)`：

```python
import asyncio

from google.adk.agents import LlmAgent
from google.adk.agents import RunConfig
from google.adk.apps import App
from google.adk.models import ServiceTier
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.genai import types

root_agent = LlmAgent(
    name="batch_agent",
    model=Gemini(
        model="gemini-3.5-flash",
        use_interactions_api=True,
        client_kwargs={
            "enterprise": True,
            "project": "PROJECT_ID",
            "location": "global",
        },
    ),
    instruction="Process input documents and produce summaries.",
)

app = App(
    name="batch_app",
    root_agent=root_agent,
)

runner = InMemoryRunner(app=app)


async def main() -> None:
  session = await runner.session_service.create_session(
      app_name=app.name,
      user_id="user_123",
      session_id="session_456",
  )

  run_config = RunConfig(service_tier=ServiceTier.DEFERRED)

  async for event in runner.run_async(
      user_id="user_123",
      session_id=session.id,
      new_message=types.Content(
          role="user",
          parts=[
              types.Part.from_text(
                  text="Summarize quarterly performance metrics."
              )
          ],
      ),
      run_config=run_config,
  ):
    if event.content and event.content.parts:
      for part in event.content.parts:
        if part.text:
          print(part.text)


asyncio.run(main())
```

將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID。

當互動狀態為 `queued` 或 `in_progress` 時，`runner.run_async()`
在互動完成之前不會產生任何事件。如要確認延遲層級
已啟用，請在應用程式記錄中檢查下列訊息：

- 在 `INFO` 層級，interactions 傳輸層會記錄 `Interaction INTERACTION_ID is queued; waiting for the
  result.` 與 `Interaction INTERACTION_ID reached status
  completed.`。啟用偵錯記錄時，請求處理器也會記錄 `Using service_tier from run_config: ServiceTier.DEFERRED`。
- 如果模型上未設定 `use_interactions_api=True`，ADK 會忽略 `service_tier`，以標準生成方式繼續，並記錄一則警告，指出該模型未使用 Interactions API。

### 部署延遲 ADK 代理程式

您是依每個請求設定 `service_tier`，而不是在代理程式定義上設定，因此
同一個 ADK 代理程式套件 (`use_interactions_api=True`) 可同時服務
即時與延遲工作負載。您可以將此套件部署至
Agent Runtime、Cloud Run 或 GKE。

下表比較延遲
ADK 工作負載的部署選項：

| Deployment option | When to use | Execution model | Maximum timeout | How to request the deferred tier |
|---|---|---|---|---|
| [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt) | 非同步背景工作：Agent Platform 管理工作階段、無須保持 HTTP 連線開啟即可執行，並將結果直接寫入 Cloud Storage | 代管背景工作 (`run_query_job`) | 168 小時（7 天；每個模型輪次 24 小時） | 在 `input` 內放入 `"run_config": {"service_tier": "deferred"}` |
| [Cloud Run service](https://docs.cloud.google.com/run/docs/deploying.md.txt) | 無伺服器 HTTPS 端點，同時服務互動式請求與在 60 分鐘內完成的延遲工作負載 | 無伺服器 HTTP 或 SSE (`adk deploy cloud_run`) | 60 分鐘（3,600 秒） | 在 `/run` 或 `/run_sse`（搭配 `"streaming": false`）請求主體中放入 `"service_tier": "deferred"` |
| [Cloud Run job](https://docs.cloud.google.com/run/docs/create-jobs.md.txt) | 無 HTTP 連線的無伺服器批次工作負載，可能等待超過 60 分鐘（每個模型輪次最長 24 小時） | 無伺服器批次容器 (`gcloud run jobs`) | 168 小時（7 天） | `RunConfig(service_tier=ServiceTier.DEFERRED)` |
| [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/kubernetes-engine-overview.md.txt) | 需要自訂網路、Pod 生命週期控制，或不受無伺服器請求逾時限制的 Kubernetes 工作負載 | Kubernetes Pod (`adk deploy gke`) | 無限制（依 Pod 與 Ingress 設定） | 在 `/run` 或 `/run_sse`（搭配 `"streaming": false`）請求主體中放入 `"service_tier": "deferred"` |

如果您的模型使用 `global` 端點，而部署環境在
區域端點（例如 `us-central1`）中執行，請將
`client_kwargs={"location": "global"}` 傳入 `Gemini(...)`。請確認您的執行階段
服務帳戶在專案上具有 Agent Platform User
(`roles/aiplatform.user`) 角色。

選取部署目標，查看設定說明：

### Agent Runtime

將代理程式部署至
[Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt) 時，請設定
`agent_framework="google-adk"`，並在
`requirements` 中納入 `google-adk>=2.10.0`。請將代理程式設定的執行階段身分（優先使用隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專屬[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)；只有在代理程式使用預設服務代理程式時，才使用預設的 AI Platform Reasoning Engine Service Agent `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）同時授予 bucket 上的 Storage Object Creator（`roles/storage.objectCreator`）與 Storage Object Viewer（`roles/storage.objectViewer`），讓工作可以讀取已暫存的輸入查詢並寫入輸出（只有在使用預設的 `gcp-sa-aiplatform-re` 服務代理程式時，僅授予 `roles/storage.objectCreator` 就已足夠，因為該服務代理程式在代理程式的專案中已有 `storage.objects.get`）。

> [!CAUTION]
> **注意：** 預設的 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 服務代理程式，是專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用的。專案中任何獲准部署或更新代理程式的主體，都能存取授予它的資源，因此請優先使用隔離的代理程式身分或專屬自訂服務帳戶，並將儲存空間角色的範圍限縮至專屬 bucket，而非整個專案。

如要提交非同步延遲的[長時間執行查詢
工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent#start-long-running-query-job)，
請呼叫 `client.runtimes.run_query_job()`，並在 `input` 內傳入
`"run_config": {"service_tier": "deferred"}`：

```python
import json
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

job = client.runtimes.run_query_job(
    name=(
        "projects/PROJECT_ID"
        "/locations/LOCATION"
        "/reasoningEngines/RESOURCE_ID"
    ),
    config={
        "query": json.dumps({
            "class_method": "async_stream_query",
            "input": {
                "user_id": "USER_ID",
                "session_id": "SESSION_ID",
                "message": "Summarize quarterly performance metrics.",
                "run_config": {"service_tier": "deferred"},
            },
        }),
        "output_gcs_uri": (
            "gs://BUCKET_NAME"
            "/OUTPUT_FILE.jsonl"
        ),
    },
)
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：代理程式部署所在的支援區域，例如 `us-central1`。
- `RESOURCE_ID`：已部署 `reasoningEngine` 資源的數字 ID。
- `USER_ID` 與 `SESSION_ID`：此次呼叫的使用者與工作階段識別碼。
- `BUCKET_NAME` 與 `OUTPUT_FILE`：Agent Runtime 將串流事件寫成以換行分隔的 JSON（`application/x-ndjson`，每行一個 JSON 物件）時所用的 Cloud Storage bucket 與物件前置字元。

> [!CAUTION]
> **注意：** 在 Agent Runtime 上，請將 `service_tier` 放在 `input.run_config` 內 (`"run_config": {"service_tier": "deferred"}`)。將 `service_tier` 放在工作酬載的最上層會被忽略，並以 `standard` 層級執行。

### Cloud Run

依預期的佇列持續時間，設定 Cloud Run 服務或 Cloud Run 工作：

- **Cloud Run service (`adk deploy cloud_run`)**：將
  `adk api_server` 部署在 HTTPS 端點 (`/run` 與 `/run_sse`) 之後。部署時傳入
  `-- --timeout=3600`，讓 Cloud Run 不會在
  預設的 5 分鐘逾時後關閉 HTTP 連線：

  ```bash
  adk deploy cloud_run \
    --project=PROJECT_ID \
    --region=LOCATION \
    --service_name=SERVICE_NAME \
    AGENT_DIR \
    -- --no-allow-unauthenticated --timeout=3600
  ```

  請替換下列項目：
  - `PROJECT_ID`：您的 Google Cloud 專案 ID。
  - `LOCATION`：Cloud Run 區域，例如 `us-central1`。
  - `SERVICE_NAME`：您的 Cloud Run 服務名稱。
  - `AGENT_DIR`：代理程式原始碼目錄的路徑。

  呼叫 `/run` 或 `/run_sse` 之前，請以 `POST
  /apps/APP_NAME/users/USER_ID/sessions` 建立工作階段，
  其中 `APP_NAME` 預設為您的代理程式目錄
  名稱。如要請求延遲執行，請在 JSON 請求
  主體的最上層欄位中納入 `"service_tier": "deferred"`。呼叫 `/run_sse` 時，請省略 `streaming` 或設定
  `"streaming": false`（傳入 `"streaming": true` 會傳回 HTTP `422
  Unprocessable Entity`）：

  ```json
  {
    "app_name": "batch_app",
    "user_id": "user_123",
    "session_id": "session_456",
    "new_message": {
      "role": "user",
      "parts": [{"text": "Summarize batch results."}]
    },
    "service_tier": "deferred",
    "streaming": false
  }
  ```
- **Cloud Run job (`gcloud run jobs deploy`)**：執行容器至
  完成，無 HTTP 請求生命週期，並支援最長 168 小時（7 天）的 `--task-timeout`
  。請在工作進入點中將
  `RunConfig(service_tier=ServiceTier.DEFERRED)` 傳入 `runner.run_async()`，並以 `--task-timeout=86400s`（24 小時）部署。

### GKE

使用 `adk deploy gke` 將 ADK 代理程式封裝並部署至 GKE
叢集：

```bash
adk deploy gke \
  --project=PROJECT_ID \
  --region=LOCATION \
  --cluster_name=CLUSTER_NAME \
  --service_name=SERVICE_NAME \
  AGENT_DIR
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：區域 GKE 叢集所在的區域，例如 `us-central1`。
- `CLUSTER_NAME`：您的 GKE 叢集名稱。
- `SERVICE_NAME`：代理程式的 Kubernetes 服務名稱。
- `AGENT_DIR`：代理程式原始碼目錄的路徑。

呼叫 `/run` 或 `/run_sse` 之前，請以 `POST
/apps/APP_NAME/users/USER_ID/sessions` 建立工作階段，其中
`APP_NAME` 預設為您的代理程式目錄名稱。如要
請求延遲執行，請在 JSON 請求主體的最上層欄位中納入 `"service_tier": "deferred"`。呼叫 `/run_sse` 時，請省略
`streaming` 或設定 `"streaming": false`（傳入 `"streaming": true` 會傳回
HTTP `422 Unprocessable Entity`）：

```json
{
  "app_name": "batch_app",
  "user_id": "user_123",
  "session_id": "session_456",
  "new_message": {
    "role": "user",
    "parts": [{"text": "Summarize batch results."}]
  },
  "service_tier": "deferred",
  "streaming": false
}
```

對 `/run` 與 `/run_sse` 的請求會在佇列等待與模型執行期間保持 HTTP 連線開啟。請提高 GKE Ingress 與
負載平衡器後端的逾時，以因應預期的佇列延遲。如果
用戶端連線關閉或逾時，伺服器會取消本機輪詢。後端
互動仍會執行並產生費用，但不會傳回
輸出。

### 強制執行用戶端期限

ADK 不會對佇列等待套用用戶端逾時，
而是仰賴後端的 24 小時完成逾時。如要在應用程式中限制總
等待時間，請以
`asyncio.timeout()` 包住 `runner.run_async()`：

```python
import asyncio
import logging

from google.adk.agents import RunConfig
from google.adk.models import ServiceTier
from google.genai import types

logger = logging.getLogger(__name__)


# Continues from the earlier example using existing runner and session objects:
async def run_with_deadline(runner, session) -> None:
  message = types.Content(
      role="user",
      parts=[
          types.Part.from_text(text="Generate quarterly financial summary.")
      ],
  )
  run_config = RunConfig(service_tier=ServiceTier.DEFERRED)

  try:
    async with asyncio.timeout(300):
      async for event in runner.run_async(
          user_id="user_123",
          session_id=session.id,
          new_message=message,
          run_config=run_config,
      ):
        if event.content and event.content.parts:
          for part in event.content.parts:
            if part.text:
              print(part.text)
  except TimeoutError:
    logger.error(
        "Client timeout exceeded after 300 seconds. The deferred interaction"
        " continues to run and incur billing on the backend, so its output"
        " cannot be retrieved."
    )
```

強制執行用戶端逾時會在下一個睡眠間隔停止用戶端輪詢迴圈，但不會取消後端的工作。即使在用戶端逾時之後，
互動仍會在伺服器上繼續執行至完成並產生費用。

## 排程 Gemini Deep Research Agent

使用 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 建立、
監控、取消延遲的 Deep Research
工作，並擷取其結果。

### 建立延遲工作

下列範例示範如何使用延遲層級，透過 `client.interactions.create()` [啟動 Deep Research
工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research#start-research-task)：

```python
import time
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

PROMPT = "Analyze the latest market trends in renewable energy storage."
DEEP_RESEARCH_AGENT = "deep-research-preview-04-2026"

interaction = client.interactions.create(
    input=PROMPT,
    agent=DEEP_RESEARCH_AGENT,  # Agent identifier
    service_tier="deferred",  # Run on deferred tier for off-peak scheduling
    background=True,  # Return immediately instead of waiting for the answer
    store=True,  # Persist interaction state to poll or stream later
    stream=False,  # `stream` must be set to False during task creation
)

print(f"Interaction ID: {interaction.id}")
print(f"Status:         {interaction.status}")
print(f"Service tier:   {interaction.service_tier}")
```

將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID。

此方法會立即傳回 `status="queued"` 或 `status="in_progress"`
以及 `service_tier="deferred"`。

### 監控工作進度

在等待離峰容量並實際執行期間，互動
`status` 為 `queued` 或 `in_progress`。當代理程式執行規劃、搜尋
與分析步驟時，新項目會附加至 `steps` 清單。

您可以透過程式定期輪詢互動，或串流更新，來追蹤工作狀態。

### 輪詢

定期（例如每 15--30 秒）輪詢互動，直到
互動達到下列其中一種最終狀態：`completed`、`failed`、
`cancelled` 或 `incomplete`。

```python
TERMINAL_STATES = ("completed", "failed", "cancelled", "incomplete")
POLL_INTERVAL_SECONDS = 15
TIMEOUT_MINUTES = 60

started = time.time()
deadline = started + TIMEOUT_MINUTES * 60

while True:
  current = client.interactions.get(interaction.id)
  elapsed = int(time.time() - started)
  steps = getattr(current, "steps", None) or []
  print(f"[{elapsed:>4}s] status={current.status} steps={len(steps)}")

  if current.status in TERMINAL_STATES:
    break
  if time.time() >= deadline:
    raise TimeoutError(
        f"Still {current.status} after {TIMEOUT_MINUTES} min. The interaction "
        "continues running server-side; re-run the check to resume polling."
    )
  time.sleep(POLL_INTERVAL_SECONDS)

print(f"\nFinished in {int(time.time() - started)}s with status={current.status}.")
```

### 串流

您可以呼叫 `client.interactions.get()` 並設定
`stream=True`，訂閱即時更新。互動進入 `in_progress` 狀態後，
串流會在中間想法、文字差異與狀態更新發生時推送這些事件。

如果連線在工作仍為 `queued` 或 `in_progress` 時中斷，
請使用 `client.interactions.get()` 並設定 `stream=True` 重新連線至串流，
並將最後收到的事件 ID 傳入 `last_event_id`。如果省略
`last_event_id`，API 會從頭重播每個事件。

```python
INTERACTION_ID = interaction.id  # from the create step
MAX_RECONNECTS = 5
STREAM_TIMEOUT = 300  # seconds

print(
    f"streaming interaction: {INTERACTION_ID} (status={interaction.status})\n"
)

def render(event):
  """Prints one SSE event. Returns True once the interaction has finished."""
  if event.event_type == "step.delta":
    delta = event.delta
    if delta.type == "text":
      print(delta.text, end="", flush=True)
    elif delta.type == "thought_summary":
      summary = (getattr(delta.content, "text", "") or "").strip()
      if summary:
        print(f"\n[thinking] {summary[:200]}", flush=True)
    elif delta.type.endswith("_call"):
      queries = getattr(getattr(delta, "arguments", None), "queries", None)
      print(
          f"\n[{delta.type}] {', '.join(queries) if queries else ''}",
          flush=True,
      )
  elif event.event_type == "interaction.status_update":
    print(f"[status] {event.status}", flush=True)
  elif event.event_type == "interaction.completed":
    print(f"\n\n[status] {event.interaction.status}", flush=True)
    return True
  elif event.event_type == "error":
    print(f"\n[error] {event.error.message}", flush=True)
    return True
  return False

last_event_id = None
finished = False

for attempt in range(MAX_RECONNECTS):
  try:
    # stream=True turns the GET into a live subscription. last_event_id=None on
    # the first pass, so the server starts from the beginning of the run.
    for event in client.interactions.get(
        INTERACTION_ID,
        stream=True,
        last_event_id=last_event_id,
        timeout=STREAM_TIMEOUT,
    ):
      last_event_id = event.event_id or last_event_id
      finished = render(event) or finished
  except Exception as e:  # pylint: disable=broad-except
    # A dropped connection loses nothing: the run continues server-side and the
    # next iteration reattaches from last_event_id.
    print(f"\n[stream dropped: {type(e).__name__}] reattaching...", flush=True)

  if finished:
    break
  # The server also closes the stream when the run ends, without an error.
  if client.interactions.get(
      INTERACTION_ID, timeout=STREAM_TIMEOUT
  ).status not in ("queued", "in_progress"):
    break
else:
  print(f"\n[gave up after {MAX_RECONNECTS} reconnects]")

print(f"\n\nStreamed interaction: {INTERACTION_ID}")
```

### 取消工作

您可以在工作狀態為 `queued`、`in_progress` 或
`requires_action` 時取消工作。取消工作時，其狀態會轉換為
`cancelled`。

如要取消工作，請使用 `client.interactions.cancel()`：

```python
client.interactions.cancel(interaction.id)
```

### 擷取最終輸出與 token 用量

當互動達到 `completed` 狀態時，完整逐字稿會出現在
`steps` 清單中。最終答案是最後一個 `model_output` 步驟的文字內容。

由於互動已儲存 (`store=True`)，您可以隨時在任何工作階段中使用互動 ID 擷取結果：

```python
def get_final_text(completed_interaction):
  """Returns the text of the last model_output step."""
  for step in reversed(getattr(completed_interaction, "steps", None) or []):
    if getattr(step, "type", None) != "model_output":
      continue
    text = "".join(
        part.text
        for part in (getattr(step, "content", None) or [])
        if getattr(part, "text", None)
    )
    if text:
      return text
  return ""


final = client.interactions.get(interaction.id)
print(f"Status: {final.status}\n")
print(get_final_text(final) or "(No text output)")

if final.usage:
  print(
      f"\nToken usage:\n"
      f"  Input tokens:  {final.usage.total_input_tokens}\n"
      f"  Output tokens: {final.usage.total_output_tokens}\n"
      f"  Total tokens:  {final.usage.total_tokens}"
  )
```

## 後續步驟

探索非同步模型呼叫、有狀態互動與代管研究代理程式的相關指南：

- 在[使用 Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)中，為自訂與第三方代理程式執行非同步模型呼叫。
- 在 [Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)中，檢視核心工作階段、工具與狀態概念。
- 在[使用
  Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research)中，規劃並綜整多步驟研究工作流程。
