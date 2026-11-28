---
title: "Memory Bank"
original_title: "Memory Bank"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/memory-bank"
lastmod: "2026-11-20T00:25:38+00:00"
---

本文件說明如何解決在 Agent Platform 上使用 Agent Platform Memory Bank 時的常見問題，提供未產生任何記憶時的疑難排解步驟，並說明如何確認作業是否完成。

<br />

## 未產生任何記憶

記憶產生程序包含一個關鍵步驟：判斷來源內容中的資訊是否具有足夠意義、值得保存。回應為空表示程序已成功執行，但未找到符合保存條件的資訊。如果您預期會產生記憶，本指南可協助您找出潛在的錯誤或設定錯誤。

如需排解未產生記憶的原因，請依序執行下列步驟：

### 檢查是否已觸發記憶產生

首先，請確認記憶產生程序確實已啟動。記憶產生是透過呼叫 `GenerateMemories`（`client.agent_engines.memories.generate(...)`）來啟動。

如果您使用 ADK 的 `VertexAiMemoryBankService`，記憶產生不會自動觸發。您必須確認代理程式或應用程式已明確呼叫 `add_session_to_memory` 方法來觸發此程序。

`add_session_to_memory` 方法以 [`Session`](https://google.github.io/adk-docs/runtime/#session) 物件作為輸入，並使用該工作階段的事件作為記憶產生的資料來源。只有當工作階段物件中已填入事件時，此方法才會呼叫您的 Memory Bank 執行個體。如果您的 ADK 應用程式或代理程式已呼叫 `add_session_to_memory`，但記憶產生未被觸發，可能是 `Session` 物件的事件尚未填入。即使您曾與該工作階段互動，也可能發生這種情況，尤其是使用 `adk.Runner` 時。如需解決此問題，請將工作階段及其事件擷取至您呼叫 `add_session_to_memory` 的環境：

```python
session = await session_service.get_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session.id
)
# Confirm that events are populated.
print(session.events)
memory_service.add_session_to_memory(session)
```

### 確認記憶產生的 LRO 已完成

記憶產生是一項[長時間執行的作業 (LRO)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)，可能需要幾秒鐘才能完成。實際延遲取決於輸入對話的長度，以及所處理資訊的複雜程度。

使用 Agent Engine SDK 時，記憶產生[預設](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#background-memory-generation)為阻斷式作業。因此，`client.generate_memories(...)` 會阻斷程式碼的執行，直到記憶產生的 LRO 完成為止。

使用 ADK 的 `VertexAiMemoryBankService` 時，`add_session_to_memory` 為非阻斷式作業。它只會觸發記憶產生，不會等待 LRO 完成。

### 查看作業回應中的錯誤

LRO 回應中可能包含類似的錯誤訊息，表示記憶產生未成功。例如：

    RuntimeError: Failed to generate memory: {'code': 3, 'message': 'Failed to extract memories: Please use a valid role: user, model.'}

常見錯誤包括：

- 使用隨用隨付方案時，Gemini 的資源耗盡錯誤。採用[動態共用配額 (DSQ)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) 時，您的用量沒有預先定義的配額限制。如需協助確保 Memory Bank 的高可用性，並為正式環境工作負載取得可預測的服務水準，請參閱 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota.md.txt)。

- 來源資料無效，例如在 `Content` 中使用了 `model` 與 `user` 以外的角色。

### 判斷對話是否具有意義

如果程序已觸發、成功完成且未產生任何錯誤，很可能是 Memory Bank 判定來源對話中沒有任何資訊具有足夠意義、值得保存。

Memory Bank 使用[「記憶主題」](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#memory-topics)來判斷哪些資訊具有意義。如果您的對話內容與任何已設定的主題都不相符，就不會產生記憶。

如果您認為某些資訊應該被保存，您可以[自訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#customization-config) Memory Bank 執行個體的設定，使其更符合您的預期。

[設定記憶主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-memory-topics)可讓您定義應該保存哪些資訊。[設定少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-few-shots)則能透過教導 Memory Bank 執行個體哪些資訊應該保存、以及應以何種措辭保存的細微差異，協助它適應您的預期。您可以將自訂 Memory Bank 想成兩個步驟：告知與示範。記憶主題是*告知* Memory Bank 應該保存哪些資訊；少樣本範例則是*示範*何種資訊應該產生特定的記憶，協助它學習您期望它理解的模式、細微差異與措辭。
