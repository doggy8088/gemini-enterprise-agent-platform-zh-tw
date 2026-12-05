---
title: "微調"
original_title: "Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning"
lastmod: "2026-12-04T22:28:57+00:00"
---

[Video](https://www.youtube.com/watch?v=4A4W03qUTsw)

*模型微調*是讓 Gemini 以更高的精準度與正確性執行特定任務的關鍵流程。模型微調的做法，是提供模型一個訓練資料集，其中包含特定下游任務的一組範例。

本頁概述 Gemini 的模型微調，說明 Gemini 提供的微調選項，並協助你判斷各微調選項的適用時機。

## 模型微調的好處

模型微調是將大型模型客製化以符合你任務需求的有效方法，也是提升模型品質與效率的關鍵步驟。模型微調帶來以下好處：

- 針對你的特定任務提供更高品質
- 提升模型的穩健性
- 提示詞更短，進而降低推論延遲與成本

## 微調與提示詞設計的比較

- **以預先訓練的 Gemini 模型進行提示**：提示是一門技藝，重點在於設計有效的指令，引導 Gemini 等 AI 模型產生你想要的輸出。這包括設計能清楚傳達任務、所需格式與任何相關上下文的提示詞。只需少量設定即可運用 Gemini 的能力。最適合以下情況：
  - 標記資料有限：你只有少量標記資料，或無法負擔冗長的微調流程。
  - 快速原型開發：你需要快速測試概念或取得基準效能，不想在微調上投入太多。
- **Gemini 模型的客製化微調**：若想要更貼合需求的結果，Gemini 讓你能在自己的特定資料集上微調其模型。若要打造在你的特定領域表現出色的 AI 模型，可以考慮微調。這需要在你自己的標記資料集上重新訓練基礎模型，使其權重適應你的任務與資料。你可以讓 Gemini 適應你的使用案例。微調在以下情況最有效：
  - 你有標記資料：有相當規模的訓練資料集（例如 100 個以上的範例），讓模型能深入學習你任務的細節。
  - 複雜或獨特的任務：進階提示策略不足以應付，且必須有針對你的資料量身打造的模型時。

先從提示著手，找出最佳提示詞。接著再進行微調（如有需要），進一步提升效能或修正反覆出現的錯誤。雖然加入更多範例可能有幫助，但在加入更多資料之前，先評估模型在哪些地方出錯很重要。高品質、標記良好的資料對良好效能至關重要，勝過數量。此外，你用於微調的資料應反映模型在正式環境中會遇到的提示詞分布、格式與上下文。

相較於提示詞設計，微調具有以下優勢：

- 可對模型進行深度客製化，在特定任務上獲得更好的效能。
- 讓模型符合自訂語法、指令與領域特定的語意規則。
- 提供更一致、更可靠的結果。
- 能一次處理更多範例。
- 在推論時移除少樣本範例與提示詞中的冗長指令，節省成本

## 微調方法

參數高效微調與完整微調是客製化大型模型的兩種方法。兩種方法在模型品質與資源效率方面各有優勢與影響。

### 參數高效微調

參數高效微調又稱為轉接器微調，能有效率地讓大型模型適應你的特定任務或領域。參數高效微調在微調過程中，只更新模型參數中相對小的一部分子集。

如要了解 Gemini Enterprise Agent Platform 如何支援轉接器微調與供應服務，可在以下白皮書中找到詳細資訊：[Adaptation of Large Foundation Models](https://services.google.com/fh/files/misc/adaptation_of_foundation_models_whitepaper_google_cloud.pdf)。

### 完整微調

完整微調會更新模型的所有參數，適合讓模型適應高度複雜的任務，有機會達到更高的品質。不過，完整微調在微調與供應服務兩方面都需要更高的運算資源，整體成本也更高。

### 參數高效微調與完整微調的比較

與完整微調相比，參數高效微調更節省資源、更具成本效益，訓練所需的運算資源顯著較低，能以較小的資料集更快讓模型完成適應。參數高效微調的彈性也為多工學習提供了解法，無需大規模重新訓練。

## 支援的微調方法

Agent Platform 支援監督式微調、偏好微調與強化學習微調，用於客製化基礎模型。你也可以在多次訓練執行之間使用微調檢查點與持續微調。

下表比較主要的微調方法：

| 微調方法 | 運作方式 | 典型資料集大小 | 最適合 |
|---|---|---|---|
| **監督式微調 (SFT)** | 以標記的輸入-輸出示範進行訓練 | 數百到數千個標記範例 | 嚴格的輸出格式、分類、情感分析、實體擷取，以及領域特定的風格或語氣。 |
| **偏好微調** | 優化成對偏好（被選中與被拒絕的回應） | 數百到數千組偏好配對 | 讓模型行為符合主觀的人類偏好、有用程度或對話語氣。 |
| **強化學習微調 (RLFT)** | 產生候選推理軌跡與回應（`MINIMAL` 或 `HIGH` 思考層級），並將最多 16 個加權獎勵函式的分數最大化 | 數十到數百個帶有 `references` 中繼資料的提示詞 | 多步驟推理、複雜的領域規則、可驗證的任務（例如程式碼或 SQL 產生），以及在不降低推理品質的情況下優化思考模型。 |

### 監督式微調

監督式微調透過教導模型一項新技能來提升模型效能。使用包含數百個標記範例的資料，教導模型模仿目標行為或任務。每個標記範例都示範了你希望模型在推論時輸出的內容。

執行監督式微調工作時，模型會學習額外的參數，協助它編碼執行目標任務或學習期望行為所需的資訊。這些參數會在推論時使用。微調工作的輸出是一個新模型，結合了新學到的參數與原始模型。

當你的模型輸出不複雜且相對容易定義時，監督式微調文字模型是很好的選擇。監督式微調適用於分類、情感分析、實體擷取、內容不複雜的摘要，以及撰寫領域特定的查詢。

#### 支援監督式微調的模型

以下 Gemini 模型支援監督式微調：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需各資料類型使用監督式微調的詳細資訊，請參閱以下頁面：微調[文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text.md.txt)、[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image.md.txt)、[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio.md.txt)、[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video.md.txt)與[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document.md.txt)資料類型。

### 偏好微調

Agent Platform 的偏好微調以監督式微調為基礎，讓你使用人類回饋資料微調 Gemini 模型。

偏好微調讓模型能從主觀的使用者偏好中學習，這類偏好很難只靠特定標籤與監督式微調來定義。

#### 支援偏好微調的模型

以下 Gemini 模型支援偏好微調：

#### 點按展開支援的模型

- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需偏好微調的詳細資訊，請參閱 [Gemini 模型的偏好微調簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning)。

### 強化學習微調

強化學習微調 (RLFT) 透過程式化或以模型為基礎的獎勵函式所引導的試誤探索，讓 Gemini 模型完成適應。訓練期間，模型會為每個提示詞取樣多個候選回應與推理軌跡（`MINIMAL` 或 `HIGH` 思考層級），使用你的獎勵設定在 `[-1, 1]` 量尺上加以評估，並更新參數高效的 LoRA 轉接器，以將獎勵最大化。

與監督式微調在訓練時省略中間思考 token 不同，強化學習微調直接優化多步驟推理，且能以較小的資料集（通常是數十到數百個提示詞）良好泛化。你可以使用單一獎勵函式評估輸出，或使用最多 16 個獎勵函式的加權組合，涵蓋四種評分器類型：

- **字串比對**：將模型輸出與資料集 `references` 字典中的 ground-truth 欄位比對（完全字串或 JSON 比對，可選擇使用正規表示式擷取）。
- **以 Gemini 為基礎的自動評分器**：使用 LLM-as-a-judge 評量標準，回傳數值分數或結構化判定。
- **程式碼執行**：在受管理的沙箱環境中執行自訂 Python `evaluate(example, response)` 函式。
- **Cloud Run**：將候選回應傳送至託管在 Cloud Run 上的自訂 HTTP 端點，進行領域特定的驗證。

#### 支援強化學習微調的模型

以下 Gemini 模型支援強化學習微調：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)

如需強化學習微調的詳細資訊，請參閱[強化學習微調簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning)。

### 微調檢查點

微調檢查點讓你儲存微調進度、比較檢查點效能，並選擇效能最佳的檢查點：監督式微調可依訓練週期選擇，強化學習微調則可依步距間隔（`checkpointInterval`）選擇。

#### 支援微調檢查點的模型

以下 Gemini 模型支援微調檢查點：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需微調檢查點的詳細資訊，請參閱[在 Gemini 微調中使用檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints)與[強化學習微調的工作狀態、指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring)。

### 持續微調

持續微調讓你繼續微調已微調的模型或模型檢查點。你可以在已微調模型上執行額外的監督式微調訓練週期（`SFT -> SFT`）、在監督式微調檢查點之上套用強化學習微調，結合嚴格格式與更強的推理（`SFT -> RLFT`），或從先前的強化學習檢查點繼續訓練（`RLFT -> RLFT`）。

#### 支援持續微調的模型

以下 Gemini 模型支援持續微調：

#### 點按展開支援的模型

- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需持續微調的詳細資訊，請參閱[Gemini 模型的持續微調簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/continuous-tuning)與[以強化學習微調進行持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning)。

## 後續步驟

- 了解[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)。
- 了解[偏好微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning.md.txt)。
- 了解[強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning)。
- 如要開始微調，請參閱[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use)或[建立強化學習微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start)。
- 如要了解微調費用，請參閱[定價](https://cloud.google.com/model-garden/pricing#model-tuning)。
