---
title: "網路安全驗證計畫"
original_title: "Cyber Verification Program"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Anthropic 對前沿 Claude 模型套用即時網路安全防護措施，以防止其被濫用於惡意網路行動。Anthropic 的[網路驗證計畫](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet)（CVP）是一個信任框架，讓通過驗證的組織能將 Claude 模型用於合法的防禦性網路安全任務，並解除預設的雙重用途限制。

本文件說明 CVP 在 Gemini Enterprise Agent Platform 上的運作方式、支援的模型，以及如何為您的專案註冊並設定模型。

## 網路安全防護措施的運作方式

Anthropic 的即時評估分類器會檢查提示詞與生成內容，以防範網路安全相關風險。在 Claude Opus 4.7、Claude Opus 4.8、Claude Sonnet 5 與 Claude Opus 5 上，這些防護措施將活動分為兩個層級：

- **禁止使用**：幾乎沒有或完全沒有合法防禦用途的高風險惡意活動，例如勒索軟體開發、命令與控制（C2）基礎架構生成、惡意軟體撰寫，或自動化的大量資料外洩。**禁止的活動對所有使用者永久封鎖。網路驗證計畫絕不會解除對禁止活動的限制。**
- **高風險雙重用途**：對授權安全作業至關重要、但也可能被威脅行為者濫用的活動。範例包括漏洞發現、可利用性分析、概念驗證漏洞利用驗證、紅隊演練與攻擊者攻擊路徑模擬。雙重用途活動預設會被封鎖，但通過驗證的組織可透過網路驗證計畫調整這些防護措施。

對於 Claude Opus 5.5、Claude Sonnet 5.5、Claude Mythos 5.1 以及今後的新模型，CVP 提供三個存取層級，而非單一存取等級：

- Defense Access
- Red Team Access
- Specialized Access

如需這些層級與 Anthropic 使用政策的詳細資訊，請參閱[Claude 上的即時網路安全防護措施](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet)。

## 支援的模型

Agent Platform 上的網路驗證計畫支援下列 Anthropic 模型：

- **Claude Opus 4.7 及後續版本、Claude Sonnet 5 及後續版本、Claude Haiku 5.5 及後續版本，以及所有 Claude Mythos 模型**：需要同時啟用進階 AI 功能（`advancedAiEnabled: true`）與與 Anthropic 的資料共用（`dataSharingEnabledProvider: ANTHROPIC`）。這包括先前僅需進階 AI 功能的 Claude Opus 4.7、Claude Opus 4.8 與 Claude Sonnet 5。
- **Claude Fable 模型**：CVP 不會降低 Fable 模型的封鎖程度。每個 CVP 存取層級改為包含 Claude Mythos 的存取權。
- **Claude Haiku 4.5、Claude Sonnet 4.5、Claude Sonnet 4.6、Claude Opus 4.5 與 Claude Opus 4.6**：不在 CVP 的涵蓋範圍內。這些模型沒有網路驗證計畫選項。

## 事前準備

註冊網路驗證計畫之前，請確保您符合下列先決條件：

- 一個已啟用 Agent Platform API 的 Google Cloud 專案。
- 專案上的下列 Identity and Access Management（IAM）權限：

  - 若要接受進階 AI 安全增補條款：`aiplatform.consents.update`，包含在 [Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin)（`roles/aiplatform.admin`）角色中。
  - 若要設定發布者模型設定：`aiplatform.endpoints.setPublisherModelConfig`，包含在 [Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin)（`roles/aiplatform.admin`）角色中。
- **瞭解資料保留**：將模型註冊至 CVP，即表示該模型在 Google 的[進階 AI 安全增補條款](https://cloud.google.com/terms/advanced-ai-safety-addendum)下被指定為「進階 AI」。依據 Anthropic 的安全政策，傳送至已啟用 CVP 的模型的提示詞與回應會保留最多 30 天，以供濫用監控。詳情請參閱[進階 AI 安全](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced_ai_safety)。

- **瞭解資料共用**：Anthropic 要求所有註冊至 CVP 的模型都必須啟用資料共用，以供濫用監控。註冊模型需要同時同意資料保留，並設定與 Anthropic 的資料共用。詳情請參閱[記錄並共用請求與回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging#enable-data-sharing)。

## 如何註冊

在 Agent Platform 上註冊網路驗證計畫分為三個步驟：

1. 在 Google Cloud console 中[接受進階 AI 安全增補條款](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program.md.txt#accept-addendum)。
2. [填寫 Anthropic 的網路使用案例申請表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program#complete-use-case-form)。
3. 在 Google Cloud console 中，或使用 `setPublisherModelConfig` API，在每個目標模型與位置上[啟用進階 AI 並與 Anthropic 共用資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program.md.txt#enable-advanced-ai)。

### 步驟 1：接受進階 AI 安全增補條款

獲得授權的管理員必須為每個 Google Cloud 專案接受一次進階 AI 安全增補條款。

若要接受增補條款，請執行下列操作：

1. 在 Google Cloud console 中，前往 **Model Garden**。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 選取符合資格的 Claude 模型。請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program.md.txt#supported-models)。

3. 在模型詳細資料頁面上，找到 **Cyber Verification Program (Optional)** 卡片。

4. 按一下 **Steps to enroll** 展開註冊檢查清單。

5. 在 **Step 1: Accept the Advanced AI Safety Addendum** 中，檢閱增補條款，然後選取確認核取方塊，表明您有權使您的組織受增補條款約束。

6. 按一下 **Accept**。

> [!NOTE]
> **注意：** 接受程序必須透過 Google Cloud console 中的 Model Garden 進行。此步驟沒有可用的 API 方法。

### 步驟 2：填寫 Anthropic 的網路使用案例表單

您的安全團隊的授權代表必須直接向 Anthropic 提交申請：

1. 登入 Anthropic 的[驗證入口網站](https://portal.anthropic.com/link?account_source=gcp&program=cvp)。
2. 開啟 **Linked accounts**，選取 **Link account**，然後選擇 **Google Cloud**。
3. 輸入您的專案 ID（不是專案編號）。
4. 執行顯示的 `gcloud` 指令，選取 **I've granted access**，然後選取 **Verify**。
5. 開啟 **Programs**，選擇 **Cyber Verification Program**，然後選取 **Apply**。
6. 描述您的防禦性安全工作流程與使用案例（例如授權的滲透測試、漏洞研究或安全作業）。
7. 提交表單。
8. Anthropic 核准您的申請後，返回驗證入口網站並開啟 **Cyber Verification Program** 頁面。
9. 在 **Access on linked accounts** 下，為該專案開啟您獲核准的存取等級。

### 步驟 3：在模型上啟用進階 AI 與資料共用

接受進階 AI 安全增補條款並獲得 Anthropic 核准後，在您要用於防禦性網路安全工作的每個 Claude 模型上設定必要的設定。設定必須依專案、位置、發布者與模型分別套用。

#### 使用 Google Cloud console

1. 在 Google Cloud console 中，前往 **Model Garden**，然後選取該 Claude 模型。
2. 選取 **Cyber Verification Program**。
3. 在 **Enable advanced AI mode** 下，開啟 **Enable advanced AI capabilities**。
4. 在 **Turn on Human Review** 下，開啟 **Share request-response log with partner?**，輸入 `Anthropic` 確認，然後按一下 **Enable**。
5. 按一下 **Complete CVP setup**。
6. 對每個要搭配 CVP 使用的模型重複這些步驟。

若模型的頁面沒有顯示 **Cyber Verification Program** 選項，或您偏好使用 API，請使用下一節的 API 呼叫。對於 Claude Mythos 模型，這些設定已預先就緒，是使用該模型的條件之一。

#### 使用 API

在 `v1beta1` 端點上呼叫 `setPublisherModelConfig`，同時啟用 `advancedAiEnabled` 與與 Anthropic 的資料共用（`dataSharingEnabledProvider`）：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:setPublisherModelConfig" \
  -d '{
    "publisherModelConfig": {
      "claudeFeatureConfig": {
        "advancedAiEnabled": true
      },
      "dataSharingEnabledProvider": "ANTHROPIC"
    },
    "updateMask": "claudeFeatureConfig.advancedAiEnabled,dataSharingEnabledProvider"
  }'
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">MODEL_ID</var>：Claude 模型識別碼（例如 `claude-opus-5-5` 或 `claude-sonnet-5`）。

### 重要的 API 注意事項

- **使用 `v1beta1`**：`setPublisherModelConfig` 方法在 `v1beta1` API 介面上受支援。
- **務必包含 `updateMask`**：`updateMask` 欄位至關重要。若省略 `updateMask`，該呼叫會取代整個 `PublisherModelConfig` 物件，因而意外清除 `loggingConfig` 或 `dataSharingEnabledProvider` 等其他設定。
- **長時間執行的操作**：此方法會傳回 `google.longrunning.Operation`。請輪詢該操作，直到傳回 `done: true` 為止。
- **設定範圍**：發布者模型設定的範圍為每個專案、位置、發布者與模型。若您在多個區域使用模型，請為每個端點分別設定。本頁的範例設定的是全球端點。若是其他位置，請同時變更主機名稱與 URL 的 `locations/` 區段。若是多區域端點（`us` 或 `eu`），請使用 `aiplatform.LOCATION.rep.googleapis.com`。若是區域端點（例如 `us-east5`），請使用 `LOCATION-aiplatform.googleapis.com`。

### 驗證模型設定

若要驗證特定模型的兩項設定是否都已啟用，請呼叫 `fetchPublisherModelConfig` 方法：

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:fetchPublisherModelConfig"
```

若兩項設定都已啟用，回應如下：

```json
{
  "claudeFeatureConfig": {
    "advancedAiEnabled": true
  },
  "dataSharingEnabledProvider": "ANTHROPIC"
}
```

## 疑難排解

本節說明如何解決註冊或使用網路驗證計畫時可能遇到的常見問題。

### 請求在網路安全任務上仍被封鎖

若您呼叫的專案、模型與位置未啟用進階 AI 或資料共用，請求仍會成功，但 Anthropic 的預設網路安全防護措施會套用。

若您的提示詞持續觸發防護措施的拒絕：

1. **確認活動類別**：驗證該任務是合法的雙重用途任務，而非禁止的使用案例。禁止的活動（例如勒索軟體程式碼撰寫或惡意軟體開發）對所有使用者永久封鎖，無法在 CVP 下解除。
2. **驗證 Anthropic 的核准**：確認 Anthropic 已針對您組織的 CVP 申請寄出核准確認電子郵件，且您獲核准的存取等級已在驗證入口網站的 **Access on linked accounts** 下為該專案開啟。
3. **檢查專案一致性**：確保推論請求來自與您在 Anthropic 申請中提交、且已接受增補條款的相同 Google Cloud 專案 ID。
4. **確認模型層級設定**：對您呼叫的確切模型 ID 與區域呼叫 `fetchPublisherModelConfig`，確認 `advancedAiEnabled: true` 與 `dataSharingEnabledProvider: ANTHROPIC` 都已設定。模型設定的範圍為每個模型、每個位置與每個專案。
5. **提交誤判申訴**：若您認為合法的防禦性提示詞被錯誤封鎖，請使用 [Anthropic 的網路封鎖報告與申訴表單](https://claude.com/form/cyber-block-false-positive-report-cvp-rejection-appeal)提交申訴。

### 接受增補條款時權限遭拒

若您在 Model Garden 中嘗試接受增補條款時收到權限錯誤，請確保您的帳戶擁有 `aiplatform.consents.update` 權限。請聯絡您的專案管理員，指派 Agent Platform Administrator 角色（`roles/aiplatform.admin`）。

### API 回應缺少欄位

若呼叫 `fetchPublisherModelConfig` 傳回空物件（`{}`），表示該模型尚未套用任何自訂發布者模型設定。請以適當的 `updateMask` 重新執行 `setPublisherModelConfig`。

## 後續步驟

- 閱讀 [Agent Platform 中 Claude 的安全分類器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/safety)。
- 檢閱 [Agent Platform 中的濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring)。
- 瞭解[負責任的 AI 實務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
