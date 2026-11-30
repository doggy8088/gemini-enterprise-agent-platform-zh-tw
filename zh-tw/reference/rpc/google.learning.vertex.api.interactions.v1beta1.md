---
title: "Interactions v1beta1"
original_title: "Interactions v1beta1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1"
lastmod: "2026-09-26T03:40:45+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.VoicesHttpService` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.VoicesService` （介面）

## InteractionsService

可讓使用者與模型及代理互動的 API。

| CancelInteraction |
|---|
| `` rpc CancelInteraction(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.CancelInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.Interaction`) `` 取消互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`name` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.cancel` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| CancelInteractionHttp |
|---|
| `` rpc CancelInteractionHttp(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.CancelInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api#google.api.HttpBody`) `` 依 ID 取消互動。此方法僅適用於仍在執行中的背景互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| CreateInteraction |
|---|
| `` rpc CreateInteraction(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.CreateInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.Interaction`) `` 建立互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`parent` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.create` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| CreateInteractionHttp |
|---|
| `` rpc CreateInteractionHttp(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.CreateInteractionHttpRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api#google.api.HttpBody`) `` 建立新的互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`parent` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.create` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| CreateInteractionStream |
|---|
| `` rpc CreateInteractionStream(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.CreateInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.InteractionStreamingEvent`) `` 建立互動並以串流方式傳回回應。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`parent` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.create` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| DeleteInteraction |
|---|
| > [!WARNING] > 此項目已淘汰！ `` rpc DeleteInteraction(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.DeleteInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.DeleteInteractionResponse`) `` 刪除互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`name` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.delete` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| GetInteraction |
|---|
| `` rpc GetInteraction(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.GetInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.Interaction`) `` 完整型別的 proto，為 GetInteraction 的一元版本，會傳回 Interaction proto。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`name` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.get` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| GetInteractionHttp |
|---|
| `` rpc GetInteractionHttp(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.GetInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api#google.api.HttpBody`) `` 根據 `Interaction.id` 擷取單一互動的完整詳細資料。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| GetInteractionStream |
|---|
| `` rpc GetInteractionStream(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.GetInteractionRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.InteractionStreamingEvent`) `` 完整型別的 proto，為 GetInteraction 的串流版本，會傳回 Interaction proto。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`name` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.get` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| ListInteractions |
|---|
| `` rpc ListInteractions(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.ListInteractionsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.ListInteractionsResponse`) `` 列出互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`parent` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.list` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

| ListInteractionsHttp |
|---|
| `` rpc ListInteractionsHttp(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1#genai.vertex.v1beta1.ListInteractionsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api#google.api.HttpBody`) `` 列出互動。 授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 IAM 權限：`parent` 資源需要下列 [IAM](https://cloud.google.com/iam/docs) 權限： - `aiplatform.interactions.list` 如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。 |

## VoicesHttpService

用於管理自訂語音及列出 Gemini TTS 可用語音的 HTTP 轉碼服務。

## VoicesService

管理自訂語音並列出 Gemini TTS 的可用語音。

語音可透過兩種方式建立：依據參考音訊錄製內容進行 *replication*（複製），或使用自然語言描述進行 *prompting*（提示）。建立的語音會在合成時透過 `GenerationConfig.speech_config.voice_config.voice`（用於 `GenerateContent` / `BidiGenerateContent`）或 `GenerationConfig.speech_config.voice`（用於 `CreateInteraction`）參照。