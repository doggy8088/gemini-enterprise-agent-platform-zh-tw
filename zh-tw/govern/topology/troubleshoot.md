---
title: "疑難排解"
original_title: "Troubleshoot"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/troubleshoot"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用本文件中的資訊，協助您找出並解決查詢沒有傳回結果或似乎缺少資料的問題。

## 驗證需求

檢視查看拓撲與底層資料所需的需求。

- [Gemini Enterprise Agent Platform **Topology** 頁面的需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt#requirements)
- [Agent Registry 中拓撲的需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology.md.txt#requirements)

您也可以參閱 App Topology 的[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt#limitations)，瞭解其他注意事項。

## 查詢未傳回資料

如果查詢未傳回資料，請嘗試從預先定義的查詢著手，或放寬查詢範圍。一次只做一項變更，以便追蹤哪些變更能改善查詢結果。

1. 嘗試建議的查詢。預先定義的查詢建議旨在傳回與大多數環境相關的結果。如果建議的查詢可行，請嘗試修改它，以更符合您的需求。

2. 測試更廣泛的查詢。例如，如果查詢使用 `Where` 子句篩選節點，請移除 `Where` 子句後再次執行查詢。如果更廣泛的查詢可行，原本的查詢可能對可用資料而言過於具體。

3. 檢查查詢邏輯。避免結合過多限制條件，以免不慎排除所有結果。例如，如果測試專案沒有作用中的部署，尋找作用中部署裡的 `Critical` 弱點將不會產生任何結果。

## 資料遺失或看起來過時

如果某些資料似乎遺失或看起來過時，請嘗試下列步驟：

1. 等待幾分鐘，讓資料同步完成。最近建立或更新的資源可能需要幾分鐘才會出現在查詢結果中。例如，如果使用者剛部署了新的工作負載或更新了 IAM 政策，這些變更反映在查詢結果中之前可能會有延遲。
2. 某些類型的資料不受支援，或資料同步的延遲可能較長。請參閱[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt#limitations)清單。
