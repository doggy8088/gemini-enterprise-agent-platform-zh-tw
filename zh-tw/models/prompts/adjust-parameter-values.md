---
title: "調整參數值"
original_title: "Adjust parameter values"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/adjust-parameter-values"
lastmod: "2026-11-20T00:24:58+00:00"
---

您傳送給模型的每次呼叫都包含參數值，用來控制模型產生回應的方式。模型會針對不同的參數值產生不同的結果。請嘗試不同的參數值，找出最適合該工作的值。不同模型可用的參數可能有所不同。最常見的參數如下：

- Max output tokens
- Temperature
- Top-P
- Top-K
- Seed

## Max output tokens


回應中可產生的 token 數量上限。一個 token
約為四個字元。100 個 token 大約相當於 60 到 80 個單字。

如需較短的回應，請指定較低的值；如需可能較長的
回應，請指定較高的值。

<br />

## Temperature


Temperature 用於回應產生過程中的取樣，取樣會在套用 `topP`
和 `topK` 時進行。Temperature 控制 token 選取的隨機程度。
較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，
較高的 temperature 則能帶來更多樣或更具創意的結果。temperature 為 `0`
表示一律選取機率最高的 token。在這種情況下，給定
提示詞的回應大多是確定性的，但仍可能有少量變化。

如果模型傳回的回應太過通用、太短，或模型給出備用
回應，請嘗試提高 temperature。如果模型進入無限產生狀態，將
temperature 提高到至少 `0.1` 可能會改善結果。
`1.0` 是 temperature 的建議起始值。

<br />

Gemini 模型支援 0.0 到 2.0 之間的 temperature 值。模型的預設
temperature 為 1.0。

## Top-P


Top-P 會改變模型選取輸出 token 的方式。系統會從機率最高到機率最低依序選取 token，
直到其機率總和等於 top-P 值為止。舉例來說，若 token A、B、C 的機率分別為
0.3、0.2 和 0.1，而 top-P 值為 `0.5`，模型會
使用 temperature 從 A 或 B 中選出下一個 token，並將 C 排除在
候選之外。

如需隨機程度較低的回應，請指定較低的值；如需隨機程度較高的
回應，請指定較高的值。

<br />

## Top-K


Top-K 會改變模型選取輸出 token 的方式。top-K 為
`1` 表示下一個選取的 token 是模型詞彙表中所有
token 中機率最高的一個（也稱為貪婪解碼），top-K 為
`3` 則表示下一個 token 會使用 temperature 從三個機率最高的
token 中選出。

在每個 token 選取步驟中，系統會取樣機率最高的 top-K 個 token。
接著再依據 top-P 進一步篩選 token，最終的 token 則使用 temperature 取樣選出。

如需隨機程度較低的回應，請指定較低的值；如需隨機程度較高的
回應，請指定較高的值。

<br />

## Seed


當 seed 固定為特定值時，模型會盡力為重複的請求提供
相同的回應。不過並不保證輸出具有確定性。
此外，即使使用相同的 seed 值，變更模型或參數設定（例如 temperature）也可能
導致回應有所差異。根據預設，系統會使用隨機的 seed 值。


This is a preview feature.

<br />

## 後續步驟

- 瞭解如何使用 [Gemini Enterprise Agent Platform 提示詞最佳化工具 (Preview)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt)，為搭配 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 使用而最佳化提示詞。
