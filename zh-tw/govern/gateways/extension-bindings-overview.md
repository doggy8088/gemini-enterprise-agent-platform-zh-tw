---
title: "Extension Bindings 總覽"
original_title: "Extension Bindings Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview"
lastmod: "2026-11-28T10:08:40+00:00"
---

> [!WARNING]
> **註冊搶先預覽存取權**
>
> Agent Gateway 對 extension bindings 可擴充政策的支援即將推出。功能與時程可能有所變更。如要申請搶先存取權，
> [請在此註冊搶先預覽存取權](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

<br />

隨著代理程式從最初的原型擴展至企業部署，整合內部控制、專有資料管道與企業安全政策的需求也迅速成長。有時，複雜的授權決策無法僅以標準 IAM 政策輕易表達。

為因應這些需求，Agent Gateway 推出一套新的政策框架，讓您能以 Google 服務、自訂授權引擎或第三方安全平台支援強制執行，並將相同政策統一套用至所有 Gateway。本文件概述代理式風險的關鍵應用情境，並說明如何設定可擴充政策。

## 代理式風險的政策可擴充性應用情境

對於機率型的 AI 工作負載，標準的確定性控制往往不足。可擴充的服務管道能協助組織注入針對獨特代理式風險量身打造的進階邏輯：

- **內容淨化與安全防護措施：** 防範提示詞注入、越獄、有毒輸出，以及機密資訊外洩（例如使用 Model Armor）。
- **資料外洩防護 (DLP)：** 即時監控酬載與串流區塊，防止專有程式碼或 PII 外洩至外部系統。
- **零信任身分治理：** 在允許代理程式存取敏感後端或外部工具之前，驗證憑證並強制執行存取控制（例如使用 IAP）。
- **客製化企業合規：** 強制執行專為內部架構設計的自訂資料遮蔽規則、token 轉換或合規機制。

## Agent Gateway 的政策可擴充性框架

Agent Gateway 讓您可以附加 *extension bindings*，將授權決策委派給專門的政策引擎，例如身分提供者、內容安全篩選器或自訂的第三方安全平台。
[![Gemini Enterprise Agent Platform 中的政策可擴充性框架。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/policies-in-geap.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/policies-in-geap.png) Gemini Enterprise 中的政策可擴充性框架（點按放大）。

政策可擴充性框架以角色與資源分離的方式運作：

- **消費者 (Consumers)：** 希望以最少的設定工作，為自己的 Gateway 加入安全與治理擴充功能的 Agent Gateway 操作人員。

- **生產者 (Producers)：** 建構並發布服務擴充功能供他人使用的內部平台團隊、第一方 Google 服務（例如 IAP 與 Model Armor），以及第三方 ISV 合作夥伴。

- **`ExtensionBinding`：** 由消費者建立的資源，將 `ProducerExtension` 綁定至目標 Agent Gateway，並附帶決定擴充功能何時被呼叫的比對條件。這是消費者開始使用擴充功能時唯一需要建立的資源。

- **`ProducerExtension`：** 由生產者建立的資源，將與 `ext_proc` 相容的授權引擎封裝為單一受管理單元。它封裝了所有底層執行參數與連線設定，消費者無需設定低階的資料平面機制。

### 內建的第一方 Google 擴充功能

第一方 (1P) Google 服務（例如 IAP 與 Model Armor）提供預先封裝的擴充功能，並採用簡化的營運模式。
[![Google 服務的 Extension Bindings。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/1pdeployment.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/1pdeployment.svg) Google 服務的 Extension Bindings。

- **消費者：** 應用程式開發人員與安全操作人員擔任消費者。如要啟用零信任授權或提示詞注入防護，您可以直接從消費者專案建立 `ExtensionBinding` 資源，指向 Google 預先定義的服務端點 URI。
- **生產者：** Google 擔任生產者。Google 在全球建構、託管並管理底層服務基礎架構與擴充功能端點（例如 `iap.googleapis.com` 或 `modelarmor.us.rep.googleapis.com`）。您無需建立或管理 `ProducerExtension` 資源。

### 企業與合作夥伴（2P/3P）擴充功能

對於自訂治理邏輯，政策可擴充性提供靈活的雙邊整合模式，涵蓋企業團隊與安全合作夥伴。
[![2P/3P 服務的 Extension Bindings。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/2p3pdeployment.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/2p3pdeployment.svg) 2P/3P 服務的 Extension Bindings。

- **生產者：** 內部平台工程團隊 (2P) 或第三方 ISV 安全供應商 (3P) 擔任生產者。生產者建構與 Envoy `ext_proc` 通訊協定相容的 gRPC 服務，將其託管於專屬的生產者專案（例如 Application Load Balancer 後方的 Cloud Run 服務），使用 Private Service Connect (PSC) Service Attachment 公開，並發布 `ProducerExtension` 資源。

- **消費者：** 各消費者專案的應用程式開發人員與安全管理員擔任消費者。在獲得生產者[透過 PSC 授予存取權](https://docs.cloud.google.com/vpc/docs/private-service-connect-security#connection-preference)後，消費者在自己的專案中建立 `ExtensionBinding`，參照特定的 `ProducerExtension` 資源 URI，對其工作負載強制執行自訂控制（例如語意治理政策或第三方防火牆規則）。

## 部署模式

Extension Bindings 支援靈活的部署模式，可在所有流量路徑上強制執行一致的治理，確保無論代理程式部署於何處，您的治理政策都能以相同方式運作。`ExtensionBinding` API 統一適用於[所有 Agent Gateway 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#deployment-models)。

### 端對端流量攔截路徑

您可以套用 Extension Bindings，攔截代理式生態系統中下列通訊路徑的流量：

- **使用者 → 代理程式（輸入）：** 攔截來自一般使用者或用戶端應用程式、目標為 Agent Gateway 的傳入請求，以強制執行用戶端請求授權或提示詞注入淨化。
- **代理程式 → 工具／MCP（輸出）：** 攔截代理程式對 Model Context Protocol (MCP) 伺服器或外部 API 的傳出呼叫，以驗證權限並淨化工具輸入。
- **代理程式 → LLM 模型（輸出）：** 在提示詞抵達基礎模型之前先行掃描，並篩選模型回應，防止資料遺失或有毒輸出。
- **代理程式 → 代理程式（A2A 輸出）：** 當自主代理程式跨專案協作時，控制代理程式之間的通訊並強制執行政策邊界。

### 用戶端至代理程式

[![具備 Extension Bindings 的用戶端至代理程式流量流程。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/client-to-agent.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/client-to-agent.svg) 具備 Extension Bindings 的用戶端至代理程式流量流程。

### 代理程式至任意位置

[![具備 Extension Bindings 的代理程式至任意位置流量流程。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-to-anywhere.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-to-anywhere.svg) 具備 Extension Bindings 的代理程式至任意位置流量流程（點按放大）。

## 消費者：將擴充功能綁定至 Agent Gateway

消費者（例如應用程式開發人員或安全操作人員）透過建立 `ExtensionBinding`，將治理與安全邏輯附加至其 Agent Gateway。此資源將目標工作負載綁定至擴充功能，並宣告*比對條件*，精確定義擴充功能應在何時被呼叫（例如攔截傳送至特定外部工具或 MCP 伺服器的流量）。您可以直接以內嵌方式指定比對條件（如本節範例所示），或寫在[個別的 YAML 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview.md.txt#match-conditions)中。

視擴充功能提供者而定，使用方式分為兩條路徑：

### 第一方消費者設定

對於 IAP (IAP) 或 Model Armor 等 Google 服務，Google 在全球管理後端基礎架構與註冊。身為消費者，您**不需要**指向特定的 `ProducerExtension` 資源 URI。您可以直接將這些服務綁定至您的工作負載，方法是將其預先定義的端點字串（例如 `iap.googleapis.com` 或 `modelarmor.us.rep.googleapis.com`）作為 `ExtensionBinding` 中的目標傳入。

#### 將 IAP 擴充功能綁定至 Agent Gateway

下列範例示範一個 `ExtensionBinding` 資源，將第一方 Google 服務 (IAP) 綁定至消費者專案中的 Agent Gateway。依據所指定的 `matchConditions` 欄位，此擴充功能會在流量傳送至 MCP 伺服器時被呼叫。

1. 使用下列設定建立 YAML 檔案：

   ```yaml
   name: EXTENSION_BINDING_NAME
   target:
     resources:
     - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
   matchConditions:
   - to:
       destination:
         resources:
         - prefix: "urn:mcp"
   producerExtension: "iap.googleapis.com"
   ```

   請替換下列項目：
   - `EXTENSION_BINDING_NAME`：extension binding 資源的名稱。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `LOCATION`：Gateway 與 extension binding 的位置。
   - `AGENT_GATEWAY_NAME`：目標 Agent Gateway 的名稱。
2. 匯入 extension binding 設定：

   ```bash
   gcloud beta service-extensions extension-bindings import EXTENSION_BINDING_NAME \
    --location=LOCATION \
    --source=EXTENSION_BINDING_FILE_PATH
   ```

   將 `EXTENSION_BINDING_FILE_PATH` 替換為 YAML 設定檔案的路徑。

#### 將 Model Armor 擴充功能綁定至 Agent Gateway

如要保護您的代理程式免於提示詞注入、有毒內容與機密資料外洩，您可以直接將 Model Armor 綁定至您的工作負載。依據所指定的 `matchConditions` 欄位，此擴充功能會在流量傳送至 MCP 伺服器時被呼叫。

1. 使用下列設定建立 YAML 檔案：

   ```yaml
   name: EXTENSION_BINDING_NAME
   target:
     resources:
     - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
   matchConditions:
   - to:
       destination:
         resources:
         - prefix: "urn:mcp"
   producerExtension: "modelarmor.us.rep.googleapis.com"
   failOpen: true
   producerMetadata:
     model_armor_settings: '[{
       "request_template_id": "projects/TEMPLATE_PROJECT_ID/locations/LOCATION/templates/REQUEST_TEMPLATE_ID",
       "response_template_id": "projects/TEMPLATE_PROJECT_ID/locations/LOCATION/templates/RESPONSE_TEMPLATE_ID"
     }]'
   ```

   請替換下列項目：
   - `EXTENSION_BINDING_NAME`：extension binding 資源的名稱。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `LOCATION`：資源的位置。
   - `AGENT_GATEWAY_NAME`：目標 Agent Gateway 的名稱。
   - `TEMPLATE_PROJECT_ID`：您的 Model Armor 範本所在的專案 ID。
   - `REQUEST_TEMPLATE_ID`：用於評估請求的 Model Armor 範本 ID。
   - `RESPONSE_TEMPLATE_ID`：用於評估回應的 Model Armor 範本 ID。
2. 匯入 extension binding 設定：

   ```bash
   gcloud beta service-extensions extension-bindings import EXTENSION_BINDING_NAME \
    --location=LOCATION \
    --source=EXTENSION_BINDING_FILE_PATH
   ```

   將 `EXTENSION_BINDING_FILE_PATH` 替換為 YAML 設定檔案的路徑。

### 2P/3P 消費者設定

身為由其他內部團隊 (2P) 或外部第三方供應商 (3P) 建立的服務擴充功能的消費者，您的責任是確保您的消費者專案已獲明確授權可使用該服務。存取權由生產者透過其 Private Service Connect Service Attachment 設定控制。獲得存取權後，在您的 `ExtensionBinding` 中參照生產者提供的特定 `ProducerExtension` 資源 URI，即可綁定工作負載。

#### 綁定自訂授權引擎

下列範例示範一個 `ExtensionBinding` 資源，將來自 2P/3P 生產者專案的自訂擴充功能綁定至消費者專案中的 Agent Gateway。依據所指定的 `matchConditions` 欄位，此擴充功能會在流量傳送至代理程式時被呼叫。

1. 使用下列設定建立 YAML 檔案：

   ```yaml
   name: EXTENSION_BINDING_NAME
   target:
     resources:
     - "projects/CONSUMER_PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
   matchConditions:
   - to:
       destination:
         resources:
         - prefix: "urn:agent"
   producerExtension: "projects/PRODUCER_PROJECT_ID/locations/LOCATION/producerExtensions/PRODUCER_EXTENSION_NAME"
   ```

   請替換下列項目：
   - `EXTENSION_BINDING_NAME`：extension binding 資源的名稱。
   - `CONSUMER_PROJECT_ID`：託管 Agent Gateway 的消費者專案的專案 ID。
   - `LOCATION`：資源的位置。
   - `AGENT_GATEWAY_NAME`：目標 Agent Gateway 的名稱。
   - `PRODUCER_PROJECT_ID`：託管 `ProducerExtension` 的生產者專案的專案 ID。
   - `PRODUCER_EXTENSION_NAME`：`ProducerExtension` 資源的名稱。
2. 匯入 extension binding 設定：

   ```bash
   gcloud beta service-extensions extension-bindings import EXTENSION_BINDING_NAME \
    --location=LOCATION \
    --source=EXTENSION_BINDING_FILE_PATH
   ```

   將 `EXTENSION_BINDING_FILE_PATH` 替換為 YAML 設定檔案的路徑。

### Extension binding 附加點

視您的治理需求而定，extension bindings 可以在資源階層的不同層級設定：

- **Agent Gateway 層級：** 將政策直接附加至 Agent Gateway 資源，治理所有通過該 Gateway 的流量。
- **專案層級：** 建立全域套用至專案內某一類型所有資源的 `ExtensionBindings`，簡化企業管理員強制執行全專案合規的管理工作。

#### 將 Model Armor 擴充功能綁定至專案中的所有 Agent Gateway

1. 使用下列設定建立 YAML 檔案：

   ```yaml
   name: EXTENSION_BINDING_NAME
   target:
     scope:
       parent: "projects/PROJECT_NUMBER"
       resourceTypes: "AGENT_GATEWAY"
   matchConditions:
   - to:
       destination:
         resources:
         - prefix: "urn:mcp"
   producerExtension: "modelarmor.us.rep.googleapis.com"
   failOpen: true
   producerMetadata:
     model_armor_settings: '[{
       "request_template_id": "projects/TEMPLATE_PROJECT_ID/locations/LOCATION/templates/REQUEST_TEMPLATE_ID",
       "response_template_id": "projects/TEMPLATE_PROJECT_ID/locations/LOCATION/templates/RESPONSE_TEMPLATE_ID"
     }]'
   ```

   請替換下列項目：
   - `EXTENSION_BINDING_NAME`：extension binding 資源的名稱。
   - `PROJECT_NUMBER`：您的 Google Cloud 專案的專案編號。
   - `TEMPLATE_PROJECT_ID`：您的 Model Armor 範本所在的專案 ID。
   - `LOCATION`：資源的位置。
   - `REQUEST_TEMPLATE_ID`：用於評估請求的 Model Armor 範本 ID。
   - `RESPONSE_TEMPLATE_ID`：用於評估回應的 Model Armor 範本 ID。
2. 匯入 extension binding 設定：

   ```bash
   gcloud beta service-extensions extension-bindings import EXTENSION_BINDING_NAME \
    --location=LOCATION \
    --source=EXTENSION_BINDING_FILE_PATH
   ```

   將 `EXTENSION_BINDING_FILE_PATH` 替換為 YAML 設定檔案的路徑。

對於符合特定工作負載的請求，專案層級與任何資源層級的 extension bindings 都會執行。如果同一個擴充功能同時在資源層級與專案層級設定，它將被呼叫兩次。

### 呼叫擴充功能的比對條件

比對條件決定您的擴充功能何時被呼叫。您可以直接以內嵌方式指定比對條件（如本頁前述範例所示），或寫在 YAML 檔案中。

本節提供常見情境的 YAML 檔案設定範例，依據流量流程、目標資源 URN 或目的地主機區分：

- **輸出至 MCP 工具伺服器（代理程式 → 工具）：** 攔截從代理程式傳送至遠端 Model Context Protocol (MCP) 工具伺服器的流量：

  ```yaml
  # Invoke extension for all agent traffic to remote MCP servers
  - to:
      destination:
        resources:
        - prefix: "urn:mcp"
  ```
- **輸入流量（使用者 → 代理程式）：** 攔截來自一般使用者或用戶端應用程式、目標為受 Agent Gateway 治理之代理程式的傳入請求（例如在輸入時強制執行用戶端請求授權或提示詞注入淨化）：

  ```yaml
  # Invoke extension on incoming user requests targeting agents
  - to:
      destination:
        resources:
        - prefix: "urn:agent"
  ```
- **輸出至 LLM 模型（代理程式 → LLM 模型）：** 透過比對目的地主機，攔截從代理程式傳送至基礎 LLM 模型或模型伺服器的請求：

  ```yaml
  # Invoke extension on traffic sent to a specific model server
  - to:
      destination:
        hosts:
        - exact: "myexamplemodelserver.com"
  ```

## 生產者：建構並發布擴充功能

> [!NOTE]
> **注意：** 僅自訂 2P（內部企業平台）與 3P（第三方 ISV）服務生產者需要進行生產者設定。

身為自訂（2P 或 3P）生產者，請將您以 `ext_proc` 為基礎的服務擴充功能實作託管於 Private Service Connect Attachment 後方。Attachment 就緒後，建立 `ProducerExtension` 資源，指定您的擴充功能運作的請求處理階段、要使用的授權主體 (authority)，以及您 `ext_proc` 服務的 PSC attachment URI：

請注意，PSC attachment 必須啟用全域存取。

```bash
gcloud beta service-extensions producer-extensions create PRODUCER_EXTENSION_NAME \
  --phase authz \
  --extension-settings=service=projects/PRODUCER_PROJECT_ID/regions/REGION/serviceAttachments/PSC_ATTACHMENT_NAME,authority="example.provider.net"
```

請替換下列項目：

- `PRODUCER_EXTENSION_NAME`：`ProducerExtension` 資源的名稱。
- `PRODUCER_PROJECT_ID`：生產者專案的專案 ID。
- `REGION`：Private Service Connect Service Attachment 的區域。
- `PSC_ATTACHMENT_NAME`：Private Service Connect Service Attachment 的名稱。

### 在 Cloud Run 上託管自訂擴充功能

對於希望執行自訂 `ext_proc` gRPC 服務、又不想管理專屬叢集或 VM 的生產者，Cloud Run 是理想的無伺服器替代方案。

如要將您的無伺服器擴充功能發布為 `ProducerExtension`，請使用 Private Service Connect (PSC) 公開它。由於 `ProducerExtension` 資源需要已啟用全域存取的 PSC Service Attachment URI，而 Service Attachment 的目標是負載平衡器轉送規則而非直接指向 Cloud Run 服務，因此請在您的 Cloud Run 服務前方放置 Application Load Balancer（使用 Serverless NEG 後端）。
[![Cloud Run 上 2P 服務的 Extension Bindings。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/2prundeployment.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/2prundeployment.svg) Cloud Run 上 2P 服務的 Extension Bindings。

以下是在 Cloud Run 上託管擴充功能的高階部署工作流程：

1. **在 Cloud Run 上部署您的擴充功能：** 將您的自訂 `ext_proc` gRPC 擴充功能以容器化服務形式託管於 Cloud Run。

   > [!NOTE]
   > **注意：** 在 Cloud Run 上託管擴充功能時，Cloud Run 服務必須監聽明文 gRPC 通訊埠。Cloud Run 服務也必須設定為[接受 HTTP/2 流量](https://docs.cloud.google.com/run/docs/configuring/http2.md.txt)，且必須[允許未經驗證的存取](https://docs.cloud.google.com/run/docs/authenticating/public.md.txt)。

2. **建立 Serverless NEG：** 部署指向在 Cloud Run 上執行的擴充功能的 Serverless Network Endpoint Group (NEG)。

3. **以 Serverless NEG 後端設定負載平衡器：** 在您的 VPC 網路內設定已啟用全域存取的區域 Application Load Balancer，並以 Serverless NEG 作為其後端。

4. **以 PSC 發布您的服務：** 建立 Private Service Connect Service Attachment，直接指向已啟用全域存取的負載平衡器轉送規則。這會產生唯一的 Service Attachment URI（例如 `projects/.../regions/.../serviceAttachments/...`）。

5. **建立您的 Producer Extension：** 使用產生的 URI 具現化您的 `ProducerExtension` 資源。

6. **授權消費者建立 PSC 端點：** 授予您的消費者建立連至您 Service Attachment 的 PSC 端點的存取權。

7. **綁定消費者工作負載：** 消費者現在可以參照 `ProducerExtension` 資源 URI，將其 Gateway 綁定至您的擴充功能。

## 附錄：自訂擴充功能的脈絡中繼資料

為了協助您的自訂擴充功能做出具脈絡感知能力的授權與處理決策，Google Cloud 資料平面會將生命週期與資源脈絡直接傳遞至 `ext_proc` 伺服器。

這些資訊會以無型別中繼資料的形式，封裝在 `ext_proc` gRPC `ProcessingRequest` 的 [`metadata_context`](https://www.envoyproxy.io/docs/envoy/latest/api-v3/service/ext_proc/v3/external_processor.proto#envoy-v3-api-field-service-ext-proc-v3-processingrequest-metadata-context) 欄位中。此中繼資料位於 `com.google.serviceextensions.invocation_info` 命名空間下，並使用標準的 `google.protobuf.Struct` 格式。

您可以將此中繼資料解碼或轉換為 JSON，供下游處理使用。以下概述一個目標為 Agent Gateway、流量傳送至 MCP 伺服器的請求的 JSON 格式範例：

```json
{
 "binding_selector" : {
   "target" : "//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME",
   "project_number" : PROJECT_NUMBER,
   "to_resource": "urn:mcp:projects-PROJECT_NUMBER:projects:PROJECT_NUMBER:locations:LOCATION:agentregistry:services:SERVER_ID"
 }
}
```

JSON 的結構定義如下：

```protobuf
message ServiceExtensionsInvocationInfo {
  message ExtensionBindingSelector {
    // The target (gateway ID, etc) in fully qualified name format.
    // For example:
    // "//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
    string target = 1;
    // Project number associated with the target.
    uint64 project_number = 2;
    // The destination resource within the Agent Registry that traffic is directed to.
    string to_resource = 3;
  }
  ExtensionBindingSelector binding_selector = 1;
}
```
