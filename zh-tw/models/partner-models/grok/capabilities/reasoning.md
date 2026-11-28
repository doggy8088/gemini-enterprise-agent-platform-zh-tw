---
title: "推理"
original_title: "Reasoning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/capabilities/reasoning"
lastmod: "2026-11-20T00:25:09+00:00"
---

Grok 模型支援「思考」模式，讓模型在提供最終答案之前先進行逐步推理。這對於需要透明邏輯的任務很有幫助，例如數學證明、複雜的程式除錯，或多步驟的代理規劃。

## Grok 指引

- 推理 token 數量會輸出在 `reasoning_tokens` 欄位中，與 `completion_tokens` 分開計算。
- 回應中沒有 `reasoning_content` 欄位。所有回應文字都會輸出在 `content` 欄位中。
- Grok 推理模型不支援 `reasoning_effort`。

*請求範例：*

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/test-project/locations/global/endpoints/openapi/chat/completions -d '{
  "model": "xai/grok-4.1-fast-reasoning",
  "messages": [{
    "role": "user",
    "content": "Who are you?"
  }],
}'
```

*回應範例：*

```json
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null,
      "message": {
        "content": "I am Grok, an AI assistant built by xAI...",
        "role": "assistant"
      }
    }
  ],
  "created": 1775523905,
  "id": "knTMaJC0EJfM5OMP7I3xkAk",
  "model": "xai/grok-4.1-fast-reasoning",
  "object":"chat.completion",
  "system_fingerprint":"fp_39c5j0a324",
  "usage":{
    "completion_tokens":50,
    "completion_tokens_details":{
      "accepted_prediction_tokens":0,
      "audio_tokens":0,
      "reasoning_tokens":124,
      "rejected_prediction_tokens":0
    },
    "cost_in_usd_ticks":0,
    "num_sources_used":0,
    "prompt_tokens":663,
    "prompt_tokens_details":{"audio_tokens":0,"cached_tokens":654,"image_tokens":0,"text_tokens":663},
    "total_tokens":837
  }
}
```

## 後續步驟

- 了解 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/capabilities/function-calling.md.txt)。
- 了解 [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/capabilities/structured-output.md.txt)。
