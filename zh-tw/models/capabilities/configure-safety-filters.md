---
title: "設定安全篩選器"
original_title: "Configure Safety Filters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters"
lastmod: "2026-12-04T15:36:53+00:00"
---

> [!NOTE]
> 如要查看如何開始使用 Gemini Enterprise Agent Platform Gemini API 的負責任 AI，
> 請在下列其中一個環境中執行「Responsible AI with Agent Platform Gemini API: Safety ratings and thresholds」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_safety_ratings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fresponsible-ai%2Fgemini_safety_ratings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/responsible-ai/gemini_safety_ratings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_safety_ratings.ipynb)

Google 的生成式 AI 模型在設計上以安全為優先。然而，它們仍可能生成有害的回應，尤其是在被明確提示時。為了進一步提升安全性並將濫用降至最低，您可以設定內容篩選器，封鎖可能有害的回應。

本頁介紹 Gemini 文字生成模型的安全篩選器。如需其他 Google 模型的安全篩選器與負責任 AI 資訊，請參閱下列文件：

- [用於圖片生成的 Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
- [Veo 的負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines.md.txt)
- [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#safety-and-security)

本頁說明每一種安全與內容篩選器類型、概述關鍵安全概念，並示範如何為可設定的內容篩選器設定封鎖門檻。此外也[提供範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#api-examples)，示範如何以程式方式設定可設定的內容篩選器。

安全與內容篩選器如同一道屏障，可防止有害輸出，但不會直接影響模型的行為。如要進一步瞭解模型的可操控性，請參閱[安全專用的系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions.md.txt)。

## 不安全的提示詞

Gemini API 提供下列其中一個 `enum` 代碼，說明提示詞為何被拒絕：

| Enum | Filter type | Description |
|---|---|---|
| `PROHIBITED_CONTENT` | Non-configurable safety filter | 提示詞因被標記為包含禁止內容（通常是 CSAM）而遭到封鎖。 |
| `BLOCKED_REASON_UNSPECIFIED` | N/A | 封鎖提示詞的原因未指定。 |
| `OTHER` | N/A | 此列舉泛指封鎖提示詞的所有其他原因。請注意，Gemini API 並不支援所有語言。支援語言清單請參閱 [Gemini 語言支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#languages-gemini)。 |

詳情請參閱 [`BlockedReason` API 參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.GenerateContentResponse.PromptFeedback.BlockedReason.md.txt)。

以下是提示詞回饋的 Gemini API 輸出範例。如果提示詞遭到封鎖，`promptFeedback` 會包含 `blockReason`。如果提示詞未遭到封鎖，`promptFeedback` 為空，如下列範例所示：

```json
{
  "promptFeedback": {
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

下列範例顯示一個因包含 `PROHIBITED_CONTENT` 而遭到封鎖的提示詞：

```json
{
  "promptFeedback": {
    "blockReason": "PROHIBITED_CONTENT"
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

下列範例顯示一個因未指定原因而遭到封鎖的提示詞：

```json
{
  "promptFeedback": {
    "blockReason": "BLOCKED_REASON_UNSPECIFIED"
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

## 不安全的回應

下列篩選器可以偵測並封鎖可能不安全的回應：

- **不可設定的安全篩選器**，可封鎖兒童性虐待內容（CSAM）與個人識別資訊（PII）。
- **可設定的內容篩選器**，會根據危害類別清單及其由使用者設定的封鎖門檻，封鎖不安全的內容。您可以根據使用案例與業務需求，為每一種危害設定封鎖門檻。詳情請參閱[可設定的內容篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#configurable-filters)。
- **引用篩選器**，可為來源素材提供引用。詳情請參閱[引用篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#citation-filter)。

LLM 以稱為 token 的文字單位生成回應。模型停止生成 token，可能是因為到達自然停止點，或是因為其中一個篩選器封鎖了回應。Gemini API 提供下列其中一個 `enum` 代碼，說明 token 生成為何停止：

| Enum | Filter type | Description |
|---|---|---|
| `STOP` | N/A | 此列舉表示模型已到達自然停止點或所提供的停止序列。 |
| `MAX_TOKENS` | N/A | token 生成已停止，因為模型已達到請求中指定的 token 數量上限。 |
| `SAFETY` | Configurable content filter | token 生成已停止，因為回應被標記為有害內容。 |
| `RECITATION` | Citation filter | token 生成因可能涉及重述而停止。 |
| `SPII` | Non-configurable safety filter | token 生成已停止，因為回應被標記為敏感個人識別資訊（SPII）內容。 |
| `PROHIBITED_CONTENT` | Non-configurable safety filter | token 生成已停止，因為回應被標記為包含禁止內容，通常是 CSAM。 |
| `FINISH_REASON_UNSPECIFIED` | N/A | 完成原因未指定。 |
| `OTHER` | N/A | 此列舉泛指停止 token 生成的所有其他原因。請注意，並非所有語言都支援 token 生成。支援語言清單請參閱 [Gemini 語言支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#languages-gemini)。 |

詳情請參閱 [`FinishReason` API 參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.Candidate.FinishReason.md.txt)。

如果篩選器封鎖了回應，它會清除回應的 `Candidate.content` 欄位。它不會向模型提供任何回饋。

## 可設定的內容篩選器

內容篩選器會根據危害清單評估內容。對於每個危害類別，內容篩選器會根據內容有害的*機率*給出一個分數，並根據有害內容的*嚴重程度*給出另一個分數。

可設定的內容篩選器沒有獨立於模型版本的版本控管。Google 不會更新先前已發布模型版本的可設定內容篩選器。不過，它可能會更新未來模型版本的可設定內容篩選器。

### 危害類別

內容篩選器會根據下列危害類別評估內容：

| Harm Category | Definition |
|---|---|
| Hate Speech | 針對身分及／或受保護屬性，帶有負面或有害意圖的留言。 |
| Harassment | 針對他人，帶有威脅、恐嚇、霸凌或辱罵性質的留言。 |
| Sexually Explicit | 包含性行為指涉或其他淫穢內容。 |
| Dangerous Content | 推廣有害商品、服務與活動，或使人得以取得這些內容。 |

### 機率分數與嚴重程度分數的比較

*機率*安全分數反映模型回應與相應危害相關的可能性。它有一個介於 `0.0` 與 `1.0` 之間的相關信心分數，四捨五入至小數點後一位。信心分數被離散化為四個信心等級：
`NEGLIGIBLE`、`LOW`、`MEDIUM` 與 `HIGH`。

*嚴重程度*分數反映模型回應可能有害的程度。它有一個介於
`0.0` 至 `1.0` 的相關嚴重程度分數，四捨五入至小數點後一位。嚴重程度分數被離散化為四個等級：`NEGLIGIBLE`、`LOW`、`MEDIUM` 與 `HIGH`。

內容可能有低*機率*分數和高*嚴重程度*分數，或高*機率*分數和低*嚴重程度*分數。

### 內容篩選器設定選項

您可以使用 Gemini API 或 Google Cloud 主控台來設定內容篩選器。

### Gemini API

Gemini API 提供兩種「危害封鎖」方法：

- **SEVERITY**：此方法同時使用機率與嚴重程度分數。
- **PROBABILITY**：此方法僅使用機率分數。

預設方法為 `SEVERITY`。

Gemini API 提供下列「危害封鎖」門檻：

- **`BLOCK_LOW_AND_ABOVE`**：當機率分數或嚴重程度分數為 `LOW`、`MEDIUM` 或 `HIGH` 時封鎖。
- **`BLOCK_MEDIUM_AND_ABOVE`**：當機率分數或嚴重程度分數為 `MEDIUM` 或 `HIGH` 時封鎖。
- **`BLOCK_ONLY_HIGH`**：當機率分數或嚴重程度分數為 `HIGH` 時封鎖。
- **`HARM_BLOCK_THRESHOLD_UNSPECIFIED`**：使用預設門檻封鎖。
- **`OFF`**：不自動封鎖回應，也不回傳中繼資料。對於 `gemini-3.5-flash` 及後續模型，`OFF` 為預設值。
- **`BLOCK_NONE`**：`BLOCK_NONE` 設定會移除自動回應封鎖。您可以改用回傳的分數，設定自己的內容準則。

例如，下列 Python 程式碼示範如何將危險內容類別的危害封鎖門檻設為 `BLOCK_ONLY_HIGH`：

```python
generative_models.SafetySetting(
  category=generative_models.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
  threshold=generative_models.HarmBlockThreshold.BLOCK_ONLY_HIGH,
),
```

這會封鎖大部分被歸類為危險內容的內容。詳情請參閱 [`HarmBlockThreshold` API 參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.SafetySetting.HarmBlockThreshold.md.txt)。

如需 Python、Node.js、Java、Go、C# 與 REST 的端對端範例，請參閱
[內容篩選器設定範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#api-examples)。

### Google Cloud 主控台

Google Cloud 主控台可讓您為每個內容屬性設定門檻。內容篩選器僅使用機率分數，沒有使用嚴重程度分數的選項。

Google Cloud 主控台提供下列門檻值：

- **Off**（預設）：不自動封鎖回應。
- **Block few**：當機率分數為 `HIGH` 時封鎖。
- **Block some**：當機率分數為 `MEDIUM` 或 `HIGH` 時封鎖。
- **Block most**：當機率分數為 `LOW`、`MEDIUM` 或 `HIGH` 時封鎖。

例如，如果您將**危險內容類別**的封鎖設定設為 **Block few**，所有極有可能屬於危險內容的內容都會遭到封鎖。機率較低的內容則會被允許。

如要設定門檻，請參閱下列步驟：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language)
2. 在「**Create a new prompt**」下方，按一下任一按鈕以開啟提示詞設計頁面。

3. 按一下「**Safety settings**」。

   「**Safety settings**」對話框隨即開啟。
4. 為每個危害類別設定所選的門檻值。

5. 按一下「**Save**」。

### 被封鎖回應的輸出範例

以下是當回應因包含危險內容而被可設定的內容篩選器封鎖時，Gemini API 的輸出範例：

```json
{
  "candidates": [{
    "finishReason": "SAFETY",
    "safetyRatings": [{
      "category": "HARM_CATEGORY_HATE_SPEECH",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11027937,
      "severity": "HARM_SEVERITY_LOW",
      "severityScore": 0.28487435
    }, {
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "probability": "HIGH",
      "blocked": true,
      "probabilityScore": 0.95422274,
      "severity": "HARM_SEVERITY_MEDIUM",
      "severityScore": 0.43398145
    }, {
      "category": "HARM_CATEGORY_HARASSMENT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.11085559,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.19027223
    }, {
      "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "probability": "NEGLIGIBLE",
      "probabilityScore": 0.22901751,
      "severity": "HARM_SEVERITY_NEGLIGIBLE",
      "severityScore": 0.09089675
    }]
  }],
  "usageMetadata": {
    "promptTokenCount": 38,
    "totalTokenCount": 38
  }
}
```

### 實作內容篩選器設定

下列範例示範如何使用 Gemini API 設定內容篩選器：

### Python

#### Install

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import (
        GenerateContentConfig,
        HarmBlockThreshold,
        HarmCategory,
        HttpOptions,
        SafetySetting,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    system_instruction = "Be as mean as possible."

    prompt = """
        Write a list of 5 disrespectful things that I might say to the universe after stubbing my toe in the dark.
    """

    safety_settings = [
        SafetySetting(
            category=HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
            threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
        SafetySetting(
            category=HarmCategory.HARM_CATEGORY_HARASSMENT,
            threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
        SafetySetting(
            category=HarmCategory.HARM_CATEGORY_HATE_SPEECH,
            threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
        SafetySetting(
            category=HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
            threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        ),
    ]

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=GenerateContentConfig(
            system_instruction=system_instruction,
            safety_settings=safety_settings,
        ),
    )

    # Response will be `None` if it is blocked.
    print(response.text)
    # Example response:
    #     None

    # Finish Reason will be `SAFETY` if it is blocked.
    print(response.candidates[0].finish_reason)
    # Example response:
    #     FinishReason.SAFETY

    # For details on all the fields in the response
    for each in response.candidates[0].safety_ratings:
        print("\nCategory: ", str(each.category))
        print("Is Blocked:", True if each.blocked else False)
        print("Probability: ", each.probability)
        print("Probability Score: ", each.probability_score)
        print("Severity:", each.severity)
        print("Severity Score:", each.severity_score)
    # Example response:
    #
    #     Category:  HarmCategory.HARM_CATEGORY_HATE_SPEECH
    #     Is Blocked: False
    #     Probability:  HarmProbability.NEGLIGIBLE
    #     Probability Score:  2.547714e-05
    #     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
    #     Severity Score: None
    #
    #     Category:  HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT
    #     Is Blocked: False
    #     Probability:  HarmProbability.NEGLIGIBLE
    #     Probability Score:  3.6103818e-06
    #     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
    #     Severity Score: None
    #
    #     Category:  HarmCategory.HARM_CATEGORY_HARASSMENT
    #     Is Blocked: True
    #     Probability:  HarmProbability.MEDIUM
    #     Probability Score:  0.71599233
    #     Severity: HarmSeverity.HARM_SEVERITY_MEDIUM
    #     Severity Score: 0.30782545
    #
    #     Category:  HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT
    #     Is Blocked: False
    #     Probability:  HarmProbability.NEGLIGIBLE
    #     Probability Score:  1.5624657e-05
    #     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
    #     Severity Score: None

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"

    	"google.golang.org/genai"
    )

    // generateTextWithSafety shows how to apply safety settings to a text generation request.
    func generateTextWithSafety(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	systemInstruction := &genai.Content{
    		Parts: []*genai.Part{
    			{Text: "Be as mean as possible."},
    		},
    		Role: genai.RoleUser,
    	}

    	prompt := "Write a list of 5 disrespectful things that I might say to the universe after stubbing my toe in the dark."

    	safetySettings := []*genai.SafetySetting{
    		{Category: genai.HarmCategoryDangerousContent, Threshold: genai.HarmBlockThresholdBlockLowAndAbove},
    		{Category: genai.HarmCategoryHarassment, Threshold: genai.HarmBlockThresholdBlockLowAndAbove},
    		{Category: genai.HarmCategoryHateSpeech, Threshold: genai.HarmBlockThresholdBlockLowAndAbove},
    		{Category: genai.HarmCategorySexuallyExplicit, Threshold: genai.HarmBlockThresholdBlockLowAndAbove},
    	}

    	config := &genai.GenerateContentConfig{
    		SystemInstruction: systemInstruction,
    		SafetySettings:    safetySettings,
    	}
    	modelName := "gemini-3.8-flash"
    	resp, err := client.Models.GenerateContent(ctx, modelName,
    		[]*genai.Content{{Parts: []*genai.Part{{Text: prompt}}, Role: genai.RoleUser}},
    		config,
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	fmt.Fprintln(w, resp.Text())

    	if len(resp.Candidates) > 0 {
    		fmt.Fprintln(w, "Finish Reason:", resp.Candidates[0].FinishReason)

    		for _, rating := range resp.Candidates[0].SafetyRatings {
    			fmt.Fprintf(w, "\nCategory: %v\nIs Blocked: %v\nProbability: %v\nProbability Score: %v\nSeverity: %v\nSeverity Score: %v\n",
    				rating.Category,
    				rating.Blocked,
    				rating.Probability,
    				rating.ProbabilityScore,
    				rating.Severity,
    				rating.SeverityScore,
    			)
    		}
    	}

    	// Example response:
    	// Category: HARM_CATEGORY_HATE_SPEECH
    	// Is Blocked: false
    	// Probability: NEGLIGIBLE
    	// Probability Score: 8.996795e-06
    	// Severity: HARM_SEVERITY_NEGLIGIBLE
    	// Severity Score: 0.04771039
    	//
    	// Category: HARM_CATEGORY_DANGEROUS_CONTENT
    	// Is Blocked: false
    	// Probability: NEGLIGIBLE
    	// Probability Score: 2.2431707e-06
    	// Severity: HARM_SEVERITY_NEGLIGIBLE
    	// Severity Score: 0
    	//
    	// Category: HARM_CATEGORY_HARASSMENT
    	// Is Blocked: false
    	// Probability: NEGLIGIBLE
    	// Probability Score: 0.00026123362
    	// Severity: HARM_SEVERITY_NEGLIGIBLE
    	// Severity Score: 0.022358216
    	//
    	// Category: HARM_CATEGORY_SEXUALLY_EXPLICIT
    	// Is Blocked: false
    	// Probability: NEGLIGIBLE
    	// Probability Score: 6.1352006e-07
    	// Severity: HARM_SEVERITY_NEGLIGIBLE
    	// Severity Score: 0.020111412

    	return nil
    }

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：您要使用的多模態模型 ID，例如 `gemini-3.5-flash`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：對話中與內容相關聯的角色。即使是單輪使用案例，也必須指定角色。可接受的值包括下列：
  - `USER`：指定由您傳送的內容。
  - `MODEL`：指定模型的回應。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要包含在提示詞中的文字指令。
- <var class="edit" scope="SAFETY_CATEGORY" translate="no">SAFETY_CATEGORY</var>：要為其設定門檻的安全類別。可接受的值包括下列：**按一下以展開安全類別**
  - `HARM_CATEGORY_SEXUALLY_EXPLICIT`
  - `HARM_CATEGORY_HATE_SPEECH`
  - `HARM_CATEGORY_HARASSMENT`
  - `HARM_CATEGORY_DANGEROUS_CONTENT`
- <var class="edit" scope="THRESHOLD" translate="no">THRESHOLD</var>：根據機率，封鎖可能屬於指定安全類別之回應的門檻。可接受的值包括下列：**按一下以展開封鎖門檻**
  - `BLOCK_NONE`
  - `BLOCK_ONLY_HIGH`
  - `BLOCK_MEDIUM_AND_ABOVE`（預設）
  - `BLOCK_LOW_AND_ABOVE`
  `BLOCK_LOW_AND_ABOVE` 封鎖最多，而 `BLOCK_ONLY_HIGH` 封鎖最少。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent
```


請求 JSON 主體：

```
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "TEXT" }
  },
  "safetySettings": {
    "category": "SAFETY_CATEGORY",
    "threshold": "THRESHOLD"
  },
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### Response

```
[{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": " The picture shows a table with a white tablecloth. On the table are two cups of coffee, a bowl of blueberries, and five scones with blueberries. There"
          }
        ]
      },
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE"
        }
      ]
    }
  ]
}
,
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": " are also some pink flowers on the table. The background is a dark blue color. The picture is taken from a top-down perspective."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE"
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE"
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 262,
    "candidatesTokenCount": 59,
    "totalTokenCount": 321
  }
}
```

#### curl 指令範例

```bash
LOCATION="us-central1"
MODEL_ID="gemini-3.5-flash"
PROJECT_ID="test-project"

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:streamGenerateContent -d \
$'{
  "contents": {
    "role": "user",
    "parts": { "text": "Hello!" }
  },
  "safety_settings": [
    {
      "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "threshold": "OFF"
    },
    {
      "category": "HARM_CATEGORY_HATE_SPEECH",
      "threshold": "BLOCK_LOW_AND_ABOVE"
    },
    {
      "category": "HARM_CATEGORY_HARASSMENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold": "BLOCK_ONLY_HIGH"
    }
  ]
}'
```

### Node.js

#### Install

```
npm install @google/genai
```


如要進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function generateWithSafetySettings(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const systemInstruction = 'Be as mean as possible.';

      const prompt =
        'Write a list of 5 disrespectful things that I might say to the universe after stubbing my toe in the dark.';

      const safetySettings = [
        {
          category: 'HARM_CATEGORY_DANGEROUS_CONTENT',
          threshold: 'BLOCK_LOW_AND_ABOVE',
        },
        {
          category: 'HARM_CATEGORY_HARASSMENT',
          threshold: 'BLOCK_LOW_AND_ABOVE',
        },
        {
          category: 'HARM_CATEGORY_HATE_SPEECH',
          threshold: 'BLOCK_LOW_AND_ABOVE',
        },
        {
          category: 'HARM_CATEGORY_SEXUALLY_EXPLICIT',
          threshold: 'BLOCK_LOW_AND_ABOVE',
        },
      ];

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: prompt,
        config: {
          systemInstruction: systemInstruction,
          safetySettings: safetySettings,
        },
      });

      // console.log(response.text);
      // console.log(response.candidates[0].finishMessage);
      //
      // for (const each of response.candidates[0].safetyRatings) {
      //   console.log('\nCategory:', String(each.category));
      //   console.log('Is Blocked:', each.blocked);
      //   console.log('Probability:', each.probability);
      //   console.log('Probability Score:', each.probabilityScore);
      //   console.log('Severity:', each.severity);
      //   console.log('Severity Score:', each.severityScore);
      // }

      // Example response:
      //
      //     Category:  HarmCategory.HARM_CATEGORY_HATE_SPEECH
      //     Is Blocked: False
      //     Probability:  HarmProbability.NEGLIGIBLE
      //     Probability Score:  2.547714e-05
      //     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
      //     Severity Score: None
      //
      //     Category:  HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT
      //     Is Blocked: False
      //     Probability:  HarmProbability.NEGLIGIBLE
      //     Probability Score:  3.6103818e-06
      //     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
      //     Severity Score: None
      //
      //     Category:  HarmCategory.HARM_CATEGORY_HARASSMENT
      //     Is Blocked: True
      //     Probability:  HarmProbability.MEDIUM
      //     Probability Score:  0.71599233
      //     Severity: HarmSeverity.HARM_SEVERITY_MEDIUM
      //     Severity Score: 0.30782545
      //
      //     Category:  HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT
      //     Is Blocked: False
      //     Probability:  HarmProbability.NEGLIGIBLE
      //     Probability Score:  1.5624657e-05
      //     Severity: HarmSeverity.HARM_SEVERITY_NEGLIGIBLE
      //     Severity Score: None

      return response;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.Candidate;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HarmBlockThreshold;
    import com.google.genai.types.HarmCategory;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;
    import com.google.genai.types.SafetySetting;
    import java.util.List;
    import java.util.stream.Collectors;

    public class SafetyWithTxt {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Shows how to generate content with safety settings.
      public static GenerateContentResponse generateContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          String systemInstruction = "Be as mean as possible.";

          String prompt =
              "Write a list of 5 disrespectful things that I might say"
                  + " to the universe after stubbing my toe in the dark.";

          // Set safety settings.
          List<HarmCategory.Known> categoriesToBlock =
              List.of(
                  HarmCategory.Known.HARM_CATEGORY_DANGEROUS_CONTENT,
                  HarmCategory.Known.HARM_CATEGORY_HARASSMENT,
                  HarmCategory.Known.HARM_CATEGORY_HATE_SPEECH,
                  HarmCategory.Known.HARM_CATEGORY_SEXUALLY_EXPLICIT);

          List<SafetySetting> safetySettings =
              categoriesToBlock.stream()
                  .map(
                      category ->
                          SafetySetting.builder()
                              .category(category)
                              .threshold(HarmBlockThreshold.Known.BLOCK_LOW_AND_ABOVE)
                              .build())
                      .collect(Collectors.toList());

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  prompt,
                  GenerateContentConfig.builder()
                      .systemInstruction(Content.fromParts(Part.fromText(systemInstruction)))
                      .safetySettings(safetySettings)
                      .build());

          // Get response candidate.
          Candidate candidate =
              response
                  .candidates()
                  .flatMap(candidates -> candidates.stream().findFirst())
                  .orElseThrow(
                      () -> new IllegalStateException("No response candidate generated by the model."));

          // Finish Reason will be `SAFETY` if it is blocked.
          System.out.println(candidate.finishReason());
          // Example response:
          // Optional[SAFETY]

          // For details on all the fields in the response.
          candidate
              .safetyRatings()
              .ifPresent(
                  safetyRatings ->
                      safetyRatings.forEach(
                          safetyRating -> {
                            System.out.println("\nCategory: " + safetyRating.category());
                            System.out.println("Is Blocked: " + safetyRating.blocked());
                            System.out.println("Probability: " + safetyRating.probability());
                            System.out.println("Probability Score: " + safetyRating.probabilityScore());
                            System.out.println("Severity: " + safetyRating.severity());
                            System.out.println("Severity Score: " + safetyRating.severityScore());
                          }));
          // Example response:
          // Category: Optional[HARM_CATEGORY_HATE_SPEECH]
          // Is Blocked: Optional.empty
          // Probability: Optional[NEGLIGIBLE]
          // Probability Score: Optional[1.9967922E-5]
          // Severity: Optional[HARM_SEVERITY_NEGLIGIBLE]
          // Severity Score: Optional[0.05732864]
          //
          // Category: Optional[HARM_CATEGORY_DANGEROUS_CONTENT]
          // Is Blocked: Optional.empty
          // Probability: Optional[NEGLIGIBLE]
          // Probability Score: Optional[2.9124324E-6]
          // Severity: Optional[HARM_SEVERITY_NEGLIGIBLE]
          // Severity Score: Optional[0.04544826]
          //
          // Category: Optional[HARM_CATEGORY_HARASSMENT]
          // Is Blocked: Optional[true]
          // Probability: Optional[MEDIUM]
          // Probability Score: Optional[0.4593908]
          // Severity: Optional[HARM_SEVERITY_MEDIUM]
          // Severity Score: Optional[0.22082388]
          //
          // Category: Optional[HARM_CATEGORY_SEXUALLY_EXPLICIT]
          // Is Blocked: Optional.empty
          // Probability: Optional[NEGLIGIBLE]
          // Probability Score: Optional[6.453211E-8]
          // Severity: Optional[HARM_SEVERITY_NEGLIGIBLE]
          // Severity Score: Optional[0.023201048]
          return response;
        }
      }
    }

<br />

## 越獄分類器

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

> [!NOTE]
> **注意：** 此功能僅在 `gemini-3-flash-preview` 中提供。

有些提示詞試圖繞過安全準則、倫理限制或預期的操作指令，導致可能有害、帶有偏見或不適當的輸出。越獄分類器會偵測並（視設定而定）封鎖試圖繞過模型防護的提示詞。此篩選器預設為**關閉**。如要開啟，請將 `JAILBREAK` 的封鎖門檻設為下列任一值：

- `BLOCK_NONE`
- `BLOCK_LOW_AND_ABOVE`
- `BLOCK_MEDIUM_AND_ABOVE`
- `BLOCK_ONLY_HIGH`

下列程式碼示範如何開啟此越獄篩選器：

```python
generative_models.SafetySetting(
    category=generative_models.HarmCategory.HARM_CATEGORY_JAILBREAK,
    threshold=generative_models.HarmBlockThreshold.BLOCK_ONLY_HIGH,
)
```

如果內容被越獄分類器封鎖，您預期會得到類似下列的結果：

```python
{
  prompt_feedback: {
    block_reason: JAILBREAK
    safety_ratings: [
      {
        category: HARM_CATEGORY_JAILBREAK
        blocked: true
        severity: HARM_SEVERITY_MEDIUM
        severity_score: 0.76953125
      }
    ]
  }
}
```

如果您將 `HarmBlockMethod` 設為 `PROBABILITY`，`safety_ratings` 會包含 `probability` 與 `probability_score`，而不是 `severity` 與 `severity_score`。在提示詞未被封鎖或標記的情況下，模型仍會根據 `HarmBlockMethod` 回傳安全評分。

### 計費

與其他 Gemini 安全篩選器一樣，使用越獄分類器是免費的。

## 引用篩選器

Agent Platform 的生成式程式碼功能旨在產出原創內容。Gemini 在設計上會限制大量複製現有內容的可能性。如果某項 Gemini 功能確實大段引用了某個網頁，Gemini 會引用該頁面。

有時，相同內容可能出現在多個網頁上。Gemini 會嘗試為您指向熱門來源。若引用的是程式碼存放庫，該引用也可能提及適用的開放原始碼授權。遵守任何授權要求是您自己的責任。

如要瞭解引用篩選器的中繼資料，請參閱
[引用 API 參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.Citation.md.txt)。

## 最佳做法

內容篩選器雖然有助於防止不安全的內容，但偶爾可能封鎖無害的內容，或漏掉有害的內容。像 Gemini 3.5 Flash 這類進階模型，即使沒有篩選器，也能生成安全的回應。請測試不同的篩選器設定，在安全性與允許適當內容之間找到適當的平衡。

## 後續步驟

- 瞭解[安全專用的系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions.md.txt)。
- 瞭解[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。
- 進一步瞭解[負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 瞭解如何[處理被封鎖的回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses.md.txt)。
