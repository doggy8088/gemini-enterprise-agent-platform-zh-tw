---
title: "Agent Platform Memory Bank"
original_title: "Agent Platform Memory Bank"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!IMPORTANT]
> **重要：** Agent Platform Memory Bank 是生成式 AI 功能，須遵守 [Generative AI Service Specific Terms](https://cloud.google.com/terms/service-terms)。

Agent Platform Memory Bank 可讓您根據使用者與代理程式之間的對話，動態產生長期記憶。這些記憶是能跨多個工作階段持續保存的個人化資訊，讓您的代理程式能因應脈絡與連續性進行調整，並提供個人化的回應。

## 功能

Memory Bank 協助您管理記憶，讓您能個人化代理程式與使用者互動的方式，並管理脈絡視窗。Memory Bank 會為每個範圍維護一組隔離的記憶集合。每則記憶都是獨立且自成一體的資訊，可用來擴充代理程式可用的脈絡。舉例來說：

```python
{
  "name": "projects/.../locations/.../reasoningEngines/.../memories/...",
  "scope": {
    "agent_name": "My agent",
    "user": "my user ID"
  },
  "fact": "I use Memory Bank to manage my memories."
}
```

Memory Bank 包含以下功能：

- **[記憶產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)**：使用大型語言模型 (LLM) 建立、精煉與管理記憶。

  - **記憶擷取**：只從來源資料中擷取最有意義的資訊，保存為記憶。

  - **記憶整合**：將新擷取的資訊與既有記憶整合，讓記憶能隨著新資訊的匯入而演進。您也可以將[預先擷取的記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#consolidate-pre-extracted-memories)（例如您的代理程式或人工參與流程認為有意義的資訊）與既有記憶整合。

  - **非同步產生**：在[背景](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#background-memory-generation)產生記憶，讓您的代理程式不必等待記憶產生完成。

  - **持續事件匯入**：透過[事件匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events.md.txt)串流與管理對話事件，此功能會依您設定的批次規則自動觸發記憶產生。

  - **可自訂擷取**：透過提供特定的[主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#memory-topics)與少樣本範例，[設定 Memory Bank 視為有意義的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#customization-config)。

  - **多模態理解**：處理多模態資訊，以產生並保存文字洞察。

- **代管儲存與擷取**：享有全代管、持久且可存取的記憶儲存空間。

  - **跨身分的資料隔離**：記憶整合與擷取會隔離至[特定身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#scope-based)。

  - **持久且可存取的儲存空間**：儲存可從多種環境存取的記憶，包括 [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#ae-runtime)、[您的本機環境或其他部署選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#other-runtime)。

  - **相似度搜尋**：使用[限定於特定身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#similarity-search)的相似度搜尋來擷取記憶。

  - **自動到期**：為記憶設定存留時間 (TTL)，確保過時的資訊會自動刪除。[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#ttl-config)您的 Memory Bank 執行個體，讓 TTL 自動套用至插入或產生的記憶。

  - **記憶修訂版本**：自動建立並維護[記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions)，讓您能檢視記憶如何隨著新資訊匯入而轉變。

  - **限制性權限**：使用 [IAM 條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions)限制哪些主體可以讀取或寫入特定範圍的記憶。

- **代理程式整合**：將 Memory Bank 連結至您的代理程式，讓它能協調編排產生與擷取記憶的呼叫。

  - **Agent Development Kit (ADK) 整合**：使用內建的 ADK 工具與 `VertexAiMemoryBankService`，[從您的 ADK 代理程式協調編排呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)，從 Memory Bank 讀取與寫入。

  - **其他框架**：將您的 Memory Bank 程式碼包裝在工具與回呼中，以協調編排記憶的產生與擷取。

## 使用案例

您可以使用 Memory Bank，將無狀態的代理程式互動轉變為有狀態且具脈絡的體驗，讓代理程式能隨時間記住、學習並調整。Memory Bank 非常適合需要以下能力的應用程式：

- **長期個人化**：建構依個別使用者量身打造的體驗。Memory Bank 將記憶限定於特定身分，讓代理程式能跨多個工作階段記住使用者的偏好、歷史記錄與關鍵細節。

  - 範例：一個客服代理程式，能記住使用者過去支援票證中的關鍵資訊與產品偏好，不必再次詢問。
- **由 LLM 驅動的知識擷取**：當您需要自動辨識並保存對話或多模態內容中最重要的資訊，且不需人工介入時使用。

  - 範例：一個研究代理程式，閱讀一系列技術論文，並建立一份整合關鍵發現、方法論與結論的記憶。
- **動態且演進的脈絡**：當您需要非靜態的知識來源時使用 Memory Bank。Memory Bank 專為持續整合來自代理程式的新資訊而設計，隨著新資料可用，精煉並更新已儲存的記憶。這能確保代理程式所依據的脈絡永遠是最新且正確的。相較之下，RAG 擁有靜態的外部知識庫，而 Memory Bank 能根據代理程式提供的脈絡演進。

## 使用範例

![Agent Platform Memory Bank 概念總覽](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/memory-bank.png)

您可以將 Memory Bank 與 Agent Platform Sessions 搭配使用，透過以下流程從已儲存的工作階段產生記憶：

1. **(Sessions) `CreateSession`**：在每次對話開始時，建立新的工作階段。代理程式使用的對話歷史記錄會限定於此工作階段。工作階段包含使用者與代理程式互動的訊息與動作的時序序列 (`SessionEvents`)。所有工作階段都必須有使用者 ID；此工作階段擷取出的記憶（參見 `GenerateMemories`）會對應至此使用者。

2. **(Sessions) `AppendEvent`**：當使用者與代理程式互動時，事件（例如使用者訊息、代理程式回應、工具動作）會上傳至 Sessions。這些事件會保存對話歷史記錄，並建立可用來產生記憶的對話記錄。

3. **(Sessions) `ListEvents`**：當使用者與代理程式互動時，代理程式會擷取對話歷史記錄。

4. **(Memory Bank)** 產生或建立記憶：

   - **`GenerateMemories`**：在指定的間隔（例如每個工作階段結束時或每個回合結束時），代理程式可觸發使用對話歷史記錄來產生記憶。有關使用者的事實會自動從對話歷史記錄中擷取，以便在目前或未來的工��階段中使用。

   - **`CreateMemory`**：您的代理程式可以直接將記憶寫入 Memory Bank。舉例來說，代理程式可以決定何時應寫入記憶，以及應儲存哪些資訊（將記憶作為工具）。當您希望代理程式對擷取哪些事實有更多控制權時，請使用 `CreateMemory`。

5. **(Memory Bank) `RetrieveMemories`**：當使用者與您的代理程式互動時，代理程式可以擷取已儲存的、關於該使用者的記憶。您可以擷取所有記憶（簡單擷取），或只擷取與目前對話最相關的記憶（相似度搜尋擷取）。接著您可以將擷取到的記憶插入提示詞中。

## 快速入門

使用以下快速入門開始使用 Memory Bank：

- [**使用 REST API 的快速入門**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart)：依照 REST API 快速入門，直接對 Sessions 與 Memory Bank 發出 API 呼叫。

- [**使用 ADK 的快速入門**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)：如果您希望 ADK 代理程式為您協調編排對 Sessions 與 Memory Bank 的呼叫，請依照 ADK 快速入門。

## Memory Bank 治理

本節說明使用 Memory Bank 時的資料治理考量，例如安全責任與資料落地。

### 提示詞注入的安全風險

除了 [Agent Platform 共用責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility)所列的安全責任外，使用長期記憶時，還須考量可能影響代理程式的提示詞注入與記憶汙染風險。記憶汙染是指錯誤資訊被儲存到 Memory Bank 中，代理程式之後可能在未來的工��階段中依據這些錯誤或惡意資訊運作。

若要降低記憶汙染的風險，您可以採取以下做法：

- **Model Armor**：使用 [Model Armor](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview) 檢查傳送至 Memory Bank 或來自代理程式的提示詞。

- **對抗性測試**：透過模擬攻擊，主動測試您的 LLM 應用程式是否存在提示詞注入弱點，這通常稱為「紅隊演練」。

- **沙箱執行**：如果代理程式能執行外部或關鍵系統，或與其互動，這些動作應在具有嚴格存取控制與人工審查的沙箱環境中執行。

如需更多資訊，請參閱 [Google's Approach for Secure AI Agents](https://research.google/pubs/an-introduction-to-googles-approach-for-secure-ai-agents/)。

### 資料落地

為遵守歐盟《一般資料保護規則》(GDPR) 等法規架構與區域資料主權要求，您必須確保在 Memory Bank 中產生與儲存的記憶，遵守嚴格的資料落地與隔離邊界。

雖然 Memory Bank 在一個執行個體內提供[跨身分的範圍資料隔離](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#scope-based)，您仍必須套用角色型存取控制 (RBAC) 與身分與存取管理政策，以強制執行區域邊界，並防止不同區域執行個體之間的跨境記憶汙染。

#### 區域執行個體部署與資料落地

建立 Memory Bank 執行個體時，請選擇區域或多區域位置（例如歐盟使用 `eu`，美國使用 `us`），確保靜態資料保留在該特定地理邊界內。

機器學習 (ML) 處理位置取決於基礎模型的區域可用性。如果您選取的模型或位置無法使用區域端點（例如 Gemini 3 模型或亞洲單一區域），ML 處理將使用全球 Gemini 端點。如需更多資訊，請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)與[多區域與全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#multi-regional-global-endpoints)。

#### 防止跨境記憶汙染

跨境汙染是指位於某個司法管轄區（例如美國）的代理程式執行階段、代理程式身分、服務帳戶或應用程式，寫入或擷取位於另一個司法管轄區（例如歐盟）的 Memory Bank 執行個體中的記憶。

為防止跨境汙染並維持法規遵循，您可以設定以下 IAM 控制：

- **專用的區域代理程式身分或服務帳戶**：為每個司法管轄區建立獨立的、區域專屬的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或服務帳戶（例如美國工作負載使用 `agent-us@PROJECT_ID.iam.gserviceaccount.com`，歐盟工作負載使用 `agent-eu@PROJECT_ID.iam.gserviceaccount.com`）。確保區域代理程式身分與服務帳戶只被授予位於相同地理司法管轄區的 Memory Bank 執行個體的 IAM 角色，防止區域執行階段存取跨境執行個體。

  - **最小權限的專門角色**：只授予主體其工作負載所需的特定 Memory Bank 角色（例如唯讀擷取使用 `roles/aiplatform.memoryViewer`，或寫入與產生存取使用 `roles/aiplatform.memoryEditor`），並綁定至適當的區域資源。如需可用角色的詳細資訊，請參閱[專門的 Memory Bank IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#memory-roles)。
- **組織政策**：使用 `gcp.resourceLocations` [組織政策限制](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations)，在組織、資料夾或專案層級強制執行位置限制。這會限制 Memory Bank 資源的建立與使用只能在已核准的合規區域，並防止未經授權使用全球端點。

如需實作條件式存取政策的更多資訊，請參閱[使用 IAM Conditions 控制 Agent Platform Memory Bank 的存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt)。

### 客戶自行管理的加密金鑰 (CMEK)

根據預設，Google Cloud 使用 Google 擁有且代管的加密金鑰，加密靜態的記憶與記憶修訂版本。若要使用您在 Cloud Key Management Service (Cloud KMS) 中管理的加密金鑰來保護 Memory Bank 資料，請在建立父項 Agent Runtime 執行個體時指定 `encryption_spec`（`kms_key_name`）。如需專案與金鑰設定要求，請參閱 [CMEK for Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

使用 CMEK 搭配 Memory Bank 時，適用以下限制：

- **全球端點與已部署執行階段的限制**：當 Memory Bank（或 Sessions）設定為使用 `global` 端點（`location="global"`）時，您無法使用 CMEK，因為 Cloud Key Management Service 要求加密金鑰必須位於地理資料落地邊界內。若要使用 CMEK，請在[支援的區域或多區域位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)建立獨立的父項執行個體（不部署代理程式執行階段程式碼），並搭配相符的 Cloud KMS 金鑰（多區域執行個體，`us` 使用 `us` 金鑰，`eu` 使用 `europe` 金鑰）。如果父項執行個體也在 Agent Runtime 上部署代理程式，您必須使用單一區域位置，因為已部署的執行階段不支援在多區域端點（`us` 或 `eu`）上使用 CMEK。
- **加密金鑰無法更新**：執行個體一旦以 Cloud KMS 金鑰建立，您就無法變更該執行個體的加密金鑰。若要使用不同的金鑰，請建立新的執行個體。

### VPC Service Controls (VPC Service Controls)

Memory Bank 支援 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以保護您儲存的記憶免於資料外洩。在建立 Memory Bank 執行個體之前，請將 Agent Platform API（`aiplatform.googleapis.com`）加入您的 VPC Service Controls 服務範圍，並將您的專案加入該範圍。如果您已部署的代理程式透過服務範圍內的 Agent Gateway 路由傳出流量，請參閱 [Agent Gateway 的 VPC Service Controls 遵循](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#vpc-sc-compliance)與 [Sessions 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#vpc-sc)。

## 後續步驟

快速入門

### [Memory Bank API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt)


開始使用 Memory Bank API 來管理長期記憶。

快速入門

### [使用 Agent Development Kit 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)


建構一個能回想使用者偏好的 ADK 代理程式。

指南

### [設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)


瞭解如何設定 Memory Bank。
