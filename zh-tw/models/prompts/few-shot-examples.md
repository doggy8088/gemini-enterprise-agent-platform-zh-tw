---
title: "少樣本範例"
original_title: "Few-shot examples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-examples"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以在提示詞中加入範例，向模型展示理想回應的樣貌。模型會嘗試從範例中辨識模式與關係，並在產生回應時加以套用。含有範例的提示詞稱為 *few-shot* 提示詞，未提供任何範例的提示詞則稱為 *zero-shot 提示詞*。少樣本提示詞常用來規範模型回應的輸出格式、用詞、範圍或整體模式。使用具體且多樣的範例，能幫助模型縮小聚焦範圍，產生更準確的結果。

在提示詞中加入少樣本範例，有助於提升提示詞的可靠性與效果。不過，您應該一律搭配清楚的指示來說明範例。若缺少清楚的指示，模型可能會從範例中學到非預期的模式或關係，導致不佳的結果。

此策略的重點如下：

- 在提示詞中加入提示詞與回應的範例，能幫助模型學習如何回應。
- 使用類似 XML 的標記來標示範例。
- 嘗試不同的範例數量。視模型而定，範例太少可能無法有效改變模型行為；範例太多則可能導致模型過度擬合。
- 在各範例之間使用一致的格式

## Zero-shot 與 few-shot 提示詞

下列 zero-shot 提示詞要求模型從文字中擷取技術規格，並以 JSON 格式輸出：

|---|
| **Prompt:** ``` Extract the technical specifications from the text below in JSON format. Google Pixel 7, 5G network, 8GB RAM, Tensor G2 processor, 128GB of storage, Lemongrass ``` **Response:** ``` { "Network": "5G", "RAM": "8GB", "Processor": "Tensor G2", "Storage": "128GB", "Color": "Lemongrass" } ``` (gemini-pro) |

假設您的用途需要特定的格式，例如使用小寫的鍵名。您可以在提示詞中加入範例，向模型展示如何格式化 JSON。下列少樣本提示詞示範了 JSON 鍵為小寫的輸出格式：

|---|
| **Prompt:** ``` Extract the technical specifications from the text below in a JSON format. <EXAMPLE> INPUT: Google Nest Wifi, network speed up to 1200Mpbs, 2.4GHz and 5GHz frequencies, WP3 protocol OUTPUT: { "product":"Google Nest Wifi", "speed":"1200Mpbs", "frequencies": ["2.4GHz", "5GHz"], "protocol":"WP3" } </EXAMPLE> Google Pixel 7, 5G network, 8GB RAM, Tensor G2 processor, 128GB of storage, Lemongrass ``` **Response:** ``` { "product": "Google Pixel 7", "network": "5G", "ram": "8GB", "processor": "Tensor G2", "storage": "128GB", "color": "Lemongrass" } ``` (gemini-pro) |

請注意，範例使用類似 XML 的格式來分隔提示詞的各個組成部分。如要進一步瞭解如何使用類似 XML 的格式來最佳化少樣本提示詞的格式，請參閱[結構化提示詞](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/structure-prompts)。

## 找出最佳的範例數量

您可以嘗試在提示詞中提供不同數量的範例，以獲得最理想的結果。像 Gemini 這類模型通常能用少量範例就掌握模式，不過您可能需要實驗看看多少範例才能得到理想結果。同時，如果加入太多範例，模型可能會開始對範例[過度擬合](https://developers.google.com/machine-learning/glossary#overfitting)回應。
