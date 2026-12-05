---
title: "模型版本"
original_title: "Model versions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions"
lastmod: "2026-12-04T00:47:13+00:00"
---

本文件定義與 Google Cloud Gemini Enterprise Agent Platform 上正式發布的 Gemini 與嵌入模型之生命週期階段及重要日期相關的關鍵術語，同時提供這些模型的建議升級版本，並指引可用的遷移路徑。

<br />

## 最新可用模型

下表列出正式發布 (GA) 的模型及其淘汰日期。淘汰時程可能會延長，但不會提前至所列日期之前。

> [!NOTE]
> **注意：** 這些表格未包含 Preview 模型。每個 Preview 模型的文件頁面都會列出其版本 ID 與發布日期。如需可用 Preview 模型的詳細資訊，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)頁面的 Preview 部分。

### 發布後至少可用 12 個月的模型

下表列出在首次發布後至少可用 12 個月的模型：

### Gemini 模型


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-4-argon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) | October 13, 2026 | October 13, 2027 or later |   |
| [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | September 24, 2026 | September 25, 2027 or later |   |
| [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | September 2, 2026 | September 2, 2027 or later |   |
| [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) | July 21, 2026 | July 21, 2027 or later |   |
| [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | May 19, 2026 | May 19, 2027 or later |   |
| [`gemini-3.1-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) | May 7, 2026 | May 7, 2027 or later |   |
| [`gemini-2.5-pro`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) | June 17, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) |
| [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | June 17, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) | July 22, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) or [Gemma 4](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma4) |
| [`gemini-live-2.5-flash-native-audio`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | December 12, 2025 | December 13, 2026 | [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) |

<br />

### Gemini 圖片模型


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | June 23, 2026 | June 28, 2027 or later |   |
| [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | May 28, 2026 | May 28, 2027 or later |   |
| [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | May 28, 2026 | May 28, 2027 or later |   |
| [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | October 2, 2025 | March 15, 2027 | [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) |

<br />

### Gemini Omni 模型


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) | November 5, 2026 | November 5, 2027 or later |   |

<br />

### Veo 模型


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) | November 17, 2025 | May 4, 2027 or later | [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) |
| [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) | November 17, 2025 | May 4, 2027 or later | [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) |

<br />

### 嵌入模型


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-embedding-2`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) | April 22, 2026 |   |   |
| [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 20, 2025 | No sooner than May 20, 2028 |   |
| [`text-embedding-005`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | November 18, 2024 | April 1, 2027 |   |
| [`text-embedding-004`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 14, 2024 | April 1, 2027 |   |
| [`text-multilingual-embedding-002`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 14, 2024 | April 1, 2027 |   |
| [`multimodalembedding@001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt) | February 12, 2024 | April 1, 2027 |   |

<br />

### 可用期間較短的模型

短期可用模型會持續運作，直到替代模型發布並宣布淘汰日期為止。當我們排定模型淘汰時，會在下表中公布固定日期，讓您至少有 45 天的時間進行遷移。即使替代模型已經推出，模型仍會持續運作，直到我們宣布其淘汰日期為止。

下表列出可用期間較短的模型：


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-4-neon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) | November 18, 2026 | No retirement date announced |   |
| [`gemini-4-neon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) | November 23, 2026 | No retirement date announced |   |
| [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) | November 12, 2026 | No retirement date announced |   |
| [`gemini-4-carbon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | November 10, 2026 | No retirement date announced |   |
| [`gemini-4-carbon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) | November 10, 2026 | No retirement date announced |   |
| [`gemini-4-argon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) | October 13, 2026 | No retirement date announced |   |
| [`gemini-3.8-flash-cyber`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) | September 16, 2026 | No retirement date announced |   |
| [`gemini-3.7-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | August 13, 2026 | January 28, 2027 | [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) |
| [`gemini-3.6-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | July 21, 2026 | January 28, 2027 | [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) |
| [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) | October 6, 2026 | No retirement date announced |   |

<br />

### 已淘汰的模型

#### 下表列出已淘汰的模型（按一下即可展開）

| Model ID | Release date | Retirement date | Recommended upgrade |
|---|---|---|---|
| `veo-3.0-generate-001` | July 29, 2025 | June 30, 2026 | [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) |
| `veo-3.0-fast-generate-001` | July 29, 2025 | June 30, 2026 | [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) |
| `veo-2.0-generate-001` | May 27, 2025 | June 30, 2026 | [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) |
| `imagen-4.0-generate-001` | August 14, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-4.0-ultra-generate-001` | August 14, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-3.0-generate-002` | January 29, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-3.0-generate-001` | December 10, 2024 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@006` | March 27, 2024 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@005` | November 22, 2023 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@004` |   | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@003` |   | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@002` | August 17, 2023 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `gemini-2.0-flash` | February 5, 2025 | June 1, 2026 | [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| `gemini-2.0-flash-lite` | February 25, 2025 | June 1, 2026 | [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| `gemini-1.5-pro-001` | May 24, 2024 | May 24, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.5-pro-002` | September 24, 2024 | September 24, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.5-flash-001` | May 24, 2024 | May 24, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `gemini-1.5-flash-002` | September 24, 2024 | September 24, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `textembedding-gecko@003\*` | December 12, 2023 | May 24, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `textembedding-gecko-multilingual@001` | November 2, 2023 | May 24, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `gemini-1.0-pro-001` | February 15, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.0-pro-002` | April 9, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.0-pro-vision-001` | February 15, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `text-bison` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `chat-bison` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `code-gecko` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `textembedding-gecko@002` | November 2, 2023 | April 21, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `textembedding-gecko@001` | June 7, 2023 | April 21, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `imagetext` | June 7, 2023 | September 24, 2025 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |

## 遷移至最新可用模型

如要了解如何遷移至最新的穩定版模型，請參閱
[遷移至最新的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt)。
本指南提供一組遷移步驟，旨在將模型遷移可能涉及的部分潛在風險降到最低，並協助您以最佳方式使用新模型。

不過，如果您沒有時間按照指南操作，只需要快速解決模型到達淘汰日期所造成的錯誤，請進行下列事項：

1. 將應用程式更新為指向建議的升級版本。
2. 測試所有關鍵任務功能，確認一切運作符合預期。
3. 按照平常的方式部署更新。

## 後續步驟

Resource

### [部署與端點位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)


了解 Agent Platform 中模型的部署與端點位置。
