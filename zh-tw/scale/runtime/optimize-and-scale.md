---
title: "最佳化與擴充"
original_title: "Optimize and scale"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Runtime 提供部署參數，讓您最佳化並擴充代理程式的效能。透過設定這些參數，您可以有效處理難以預測或尖峰式的流量模式。

本頁說明如何為 Agent Runtime 最佳化與擴充效能的最佳做法，涵蓋以下情境：

- [冷啟動問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale.md.txt#cold-start-problem)
- [非同步工作程序利用率不足](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale.md.txt#underutilized-workers)

這些情境示範如何使用[部署參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#customized-resource-controls)解決常見的效能瓶頸，特別是實際應用中難以預測、尖峰式的流量模式。

## 冷啟動問題

當請求到達時，若沒有閒置的執行個體或容器可供處理，Agent Runtime 就必須啟動新的執行個體，這種情況稱為*冷啟動*（cold start）。冷啟動會為請求帶來顯著的延遲。

舉例來說，將 300 個並行請求傳送至使用預設 `min_instances=1` 的代理程式，可能得到以下結果：

- **冷啟動**（首次執行）：平均延遲約 4.7 秒。

- **暖啟動**（緊接著第二次執行）：平均延遲約 0.4 秒。

超過四秒的額外開銷，幾乎完全來自為處理負載而啟動的新執行個體。

請嘗試以下方法來緩解冷啟動問題：

- 將 `min_instances` 設為足以處理基準流量的值。舉例來說，將範例代理程式的 `min_instances=10`，可將冷啟動的平均延遲降至約 1.4 秒。對於流量尖峰或高流量的應用程式，請將 `min_instances` 設為能處理一般負載的值，以免需要從 1 開始擴充。可接受的值範圍請參閱 [`ReasoningEngineSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec.md.txt#DeploymentSpec) REST 資源參考文件。

- 使用佇列向 Agent Runtime 傳送穩定、持續且可預測的負載。舉例來說，對以 Agent Development Kit (ADK) 為基礎的代理程式（`min_instances=10`、預設 `concurrency` 為 9）進行持續 60 秒、每分鐘 1,500 次查詢（每秒 25 次查詢）的負載測試，可能得到以下結果：

  - 平均延遲持續維持在約 1.6 秒的低水準。

穩定、持續的負載能讓服務保持*暖機*狀態，進而達到最佳效能。

## 非同步工作程序利用率不足

依預設，`container_concurrency` 是為同步程式碼設定的，每個 Agent Platform 執行個體一次只能處理一個請求。非同步代理程式（例如以 [ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt) 為基礎的代理程式）則可以同時處理多個 I/O 密集型請求（例如 LLM 或工具呼叫）。

舉例來說，將 300 個並行請求傳送至以 ADK 為基礎、`min_instances=10` 且使用預設 `container_concurrency=9` 的代理程式，可能得到以下結果：

- 雖然延遲中位數約為 4 秒，但最大延遲會飆升至 60 秒。這表示服務緩慢擴充的同時，請求大量排隊等待。

若要緩解非同步工作程序利用率不足的問題，請提高 `container_concurrency`，讓每個 Agent Platform 執行個體能處理多個請求。每個代理程式處理程序可處理的並行請求數為 `container_concurrency / 9`。數值 9 代表每個容器內平行執行的代理程式處理程序數量。

舉例來說，將 300 個並行請求傳送至同一個以 ADK 為基礎的代理程式（`min_instances=10`、`container_concurrency=36`），可能得到以下結果：

- 最大延遲從 60 秒降至約 7 秒。這顯示現有執行個體能更有效地吸收流量尖峰。

對於非同步代理程式（例如以 ADK 為基礎的代理程式），建議先將 `container_concurrency` 設為 9 的倍數（例如 36）。這樣能提升對流量尖峰的回應能力，並減少擴充帶來的延遲。

請注意，將 `container_concurrency` 設得太高，可能有記憶體不足（OOM）錯誤的風險。

## 後續步驟

Guide

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署至 Agent Platform 託管執行階段的代理程式。

Guide

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


透過 Agent Platform Runtime 使用代理程式。

Resource

### [配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt)


瞭解 Agent Platform 的配額與限制。
