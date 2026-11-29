---
title: "API 錯誤"
original_title: "API errors"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/api-errors"
lastmod: "2026-11-20T00:25:38+00:00"
---

本指南列出使用 Agent Platform API 生成式 AI 元件時可能會遇到的錯誤。這些錯誤遵循 Google Cloud API 的[錯誤模型](https://docs.cloud.google.com/apis/design/errors)，該模型建議我們針對生成式 AI 模型提供原因與解決方案的指引。

## API 錯誤

下表提供 API 錯誤碼與說明。

| HTTP 錯誤碼 | 標準錯誤碼 | 原因 | 範例 | 解決方案 |
|---|---|---|---|---|
| 400 | `INVALID_ARGUMENT / FAILED_PRECONDITION` | 請求未通過 API 驗證，或您嘗試存取需要列入允許清單的模型，或該模型遭機構政策禁止。 | 請求超過模型的輸入 token 上限。 | 查看模型專屬的限制。請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。 |
| 401 | `UNAUTHENTICATED` | 因 OAuth token 缺失、無效或過期，請求未通過驗證。 | 請求的驗證憑證無效。 | 確認 Authorization 標頭含有有效的存取 token。若您使用 Google Cloud CLI，請執行 `gcloud auth print-access-token` 來產生有效的 token。 |
| 403 | `PERMISSION_DENIED` | 用戶端沒有足夠的權限呼叫 API。 | 服務帳戶沒有權限存取存放圖片或影片資源的 Cloud Storage 值區。 | 1. 確認已啟用所有必要的 API，且服務帳戶具備存取所選 Agent Platform 服務的適當權限。請參閱 [存取權控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control.md.txt)。2. Agent Platform 每項產品、每個專案的服務帳戶 (P4SA) 已獲授存取輸入中參照的資源所需的權限。 |
| 404 | `NOT_FOUND` | 在指定的網址找不到有效的物件。 | 在儲存空間網址中找不到圖片檔案。 | 檢查並修正檔案位置。 |
| 429 | `RESOURCE_EXHAUSTED` | 視錯誤訊息而定，錯誤可能由下列原因造成：1. API 配額超過上限。2. 因共用伺服器容量導致伺服器過載。3. 使用 `logprobs` 的請求已達每日上限。 | Gemini API 超過每分鐘請求上限。 | 1. 查看 [Agent Platform 生成式 AI 配額上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。如有需要，請申請提高配額。2. 幾秒後重試。如果錯誤在長時間（數小時）後仍然存在，請聯絡 [Agent Platform 支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。3. 考慮購買 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt)。 |
| 499 | `CANCELLED` | 請求由用戶端取消。 |   |   |
| 500 | `UNKNOWN / INTERNAL` | 伺服器因過載或相依性失敗而發生錯誤。 | 請求遭到節流，因為服務暫時過載。 | 幾秒後重試。如果錯誤在長時間（數小時）後仍然存在，請聯絡 [Agent Platform 支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。 |
| 503 | `UNAVAILABLE` | 服務暫時無法使用。 | 伺服器未回應傳入的請求。 | 無法使用的狀態可能只是暫時的。不過，如果錯誤仍然存在，請聯絡 [Agent Platform 支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。 |
| 504 | `DEADLINE_EXCEEDED` | 請求未在期限內完成。若用戶端設定的期限短於伺服器的預設期限，可能會造成 504 錯誤。 | 用戶端將期限設為 10 秒，對於請求完成而言太短。 | 移除期限設定以使用伺服器預設值，或設定較長的期限。 |

## 處理錯誤

避免流量突增。流量突增是指請求數量在非常短的時間內突然大幅增加。流量突增有時會對配額強制執行造成問題，也可能提高伺服器過載的機率。

重試事件時請謹慎。建議重試不超過兩次。最小延遲為一秒，後續請求的等待時間以指數方式遞增。詳情請參閱[重試策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy.md.txt)。

## 後續步驟

- Gemini Enterprise Agent Platform 上的生成式 AI 有一些限制。詳情請參閱[模型限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt#limitations)。
- 使用 [Vertex AI Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt) 或 [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt) 試試快速入門教學。
- 在 [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中探索預先訓練的模型。
- 瞭解[配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt)。
- 瞭解[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。
