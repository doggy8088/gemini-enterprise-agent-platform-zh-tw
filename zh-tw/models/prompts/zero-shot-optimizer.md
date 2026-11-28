---
title: "零樣本最佳化工具"
original_title: "Zero-shot optimizer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/zero-shot-optimizer"
lastmod: "2026-11-20T00:24:58+00:00"
---

**零樣本最佳化工具**讓您能自動調整並改善使用者撰寫的提示詞。提示詞往往因為用語含糊、缺少上下文，或包含無關資訊，而無法產生您想要的模型回應。這個最佳化工具會分析並改寫既有的提示詞，使其更清楚、更有效，並更符合模型的能力，進而帶來更高品質的回應。

零樣本最佳化工具在下列情況特別有用：

- **因應模型更新：**當您升級到較新版本的模型時，既有的提示詞可能不再有最佳表現。

- **提升提示詞的可理解性：**當提示詞的措辭複雜或可能被誤解時，這個工具可以重新改寫，使其達到最大的清楚度與精確度，降低產生不理想結果的機會。

使用這個最佳化工具有兩種方式：

- **指示產生**：您不必從頭撰寫複雜的系統指示，只要用白話描述您的目標或工作即可。最佳化工具接著會產生一組完整且結構良好的系統指示，協助您達成目標。

- **提示詞調整**：您已經有一個可用的提示詞，但模型的輸出不一致、稍微偏離主題，或缺少您想要的細節。最佳化工具可以協助改善提示詞，獲得更好的輸出。

這個最佳化工具支援以 Gemini 支援的所有語言進行提示詞最佳化，並可透過 [Agent Platform
SDK](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/libraries) 使用。

## 事前準備

為確保 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)具備最佳化提示詞所需的權限，請管理員在專案中將下列 IAM 角色授予該服務帳戶，以及一個具有 Agent Platform User (`roles/aiplatform.user`) 角色的使用者帳戶：

> [!IMPORTANT]
> **重要事項：**您必須將這些角色授予 Compute Engine 預設服務帳戶，以及一個具有 Agent Platform User (`roles/aiplatform.user`) 角色的使用者帳戶。若未將角色授予正確的主體，可能會導致權限錯誤。

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)
- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`)

如需進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

您的管理員也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)，將所需權限授予 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)與您的使用者帳戶。

## 最佳化提示詞

```python
# Import libraries
import vertexai
import logging

# Google Colab authentication
from google.colab import auth
PROJECT_NAME = "PROJECT"
auth.authenticate_user(project_id=PROJECT_NAME)

# Initialize the Agent Platform client
client = vertexai.Client(project=PROJECT_NAME, location='us-central1')

# Input original prompt to optimize
prompt = """You are a professional chef. Your goal is teaching how to cook healthy cooking recipes to your apprentice.

Given a question from your apprentice and some context, provide the correct answer to the question.
Use the context to return a single and correct answer with some explanation.
"""

# Optimize prompt
output = client.prompt_optimizer.optimize_prompt(prompt=prompt)

# View optimized prompt
print(output.model_dump_json(indent=2))
```

這個 `output` 物件的類型為 `OptimizeResponse`，提供有關最佳化程序的資訊。其中最重要的部分是 `suggested_prompt`，內含最佳化後的提示詞，您可以用它從模型獲得更好的結果。其他欄位，尤其是 `applicable_guidelines`，有助於瞭解您的提示詞為何以及如何被改善，幫助您日後撰寫更好的提示詞。以下是輸出範例：

```json
{
  "optimization_mode": "zero_shot",
  "applicable_guidelines": [
    {
      "applicable_guideline": "Structure",
      "suggested_improvement": "Add role definition.",
      "text_before_change": "...",
      "text_after_change": "Role: You are an AI assistant...\n\nTask Context:\n..."
    },
    {
      "applicable_guideline": "RedundancyInstructions",
      "suggested_improvement": "Remove redundant explanation.",
      "text_before_change": "...",
      "text_after_change": ""
    }
  ],
  "original_prompt": "...",
  "suggested_prompt": "Role: You are an AI assistant...\n\nTask Context:\n..."
}
```

### 為較小的模型進行最佳化

像 Gemma 3n E4B 這類較小的模型，其遵循指示的能力與較大的模型不同。對大型模型表現良好的提示詞，對這些較小的模型可能不是最佳選擇。零樣本最佳化工具提供 `gemini_nano` 模式來解決這個問題。`gemini_nano` 模式會調整您的提示詞，使其專門符合較小模型的特性，協助產生更契合較小模型能力的提示詞。

下列範例示範如何為較小的模型最佳化提示詞：

```python
client = vertexai.Client(project=PROJECT_NAME, location='us-central1')
prompt = 'Generate system instructions for analyzing medical articles'

# optimize_prompt returns OptimizeResponse type, which has 2 fields: raw_text_response and parsed_response
# raw_text_response is guaranteed and always will be given to the user.
# parsed_response is not guaranteed. If parsing is possible, the parsed response is stored in this field.
#    parsed_response contains the following 4 fields:
#    optimization_type, applicable_guidelines, original_prompt, suggested_prompt
response = client.prompt_optimizer.optimize_prompt(
    prompt=prompt,
    config=vertexai.types.OptimizeConfig(
        optimization_target=vertexai.types.OptimizeTarget.OPTIMIZATION_TARGET_GEMINI_NANO
        )
    )

# print(response.raw_text_response)
print(response.parsed_response.suggested_prompt)
```
