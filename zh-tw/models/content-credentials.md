---
title: "內容憑證"
original_title: "Content credentials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials"
lastmod: "2026-11-24T18:06:31+00:00"
---

內容憑證（Content Credentials）能透明呈現媒體檔案的來源與歷史，例如圖片、影片檔案、音訊檔案與文件。

[Coalition for Content Provenance and Authenticity (C2PA)](https://www.c2pa.org/) 是一個開放標準組織，為內容憑證制定了名為「C2PA 中繼資料」的技術規格。這項技術利用經密碼學簽署的中繼資料，為媒體檔案的來源及其歷經的變更提供安全且可驗證的紀錄。由於經過密碼學簽署，這些資訊具備防竄改特性，可協助您驗證媒體素材的真實性。

內容憑證包含媒體檔案的建立過程、所用工具，以及曾進行的編輯等資訊。例如，如果您使用 AI 工具產生圖片，內容憑證會標示該圖片是由 AI 產生的。

## 如何使用內容憑證

如果您使用支援的 Google 模型產生媒體檔案（例如圖片），內容憑證會自動加入，並由 Google LLC 簽署。

另一方面，如果您在支援 C2PA 的應用程式中檢視附有內容憑證的檔案，您可以查看該檔案的歷史，例如用來建立與編輯檔案的裝置、應用程式或服務。

請注意，C2PA 並不會將媒體分類為「真實」或「虛假」。它著重於驗證資訊的來源，並確保內容未遭竄改。即使是 AI 產生的圖片，只要附有有效的內容憑證，說明其建立或修改方式，也會被視為「真實」。

此外，C2PA 並不保證內容憑證中各項聲明的真實性。媒體檔案的使用者須自行判斷檔案的來源或擁有者是否值得信任。

## 驗證內容憑證

如要驗證媒體檔案的內容憑證，請前往 [Content Credentials 網站](https://verify.contentauthenticity.org/)。如果媒體檔案全程只使用支援 C2PA 的工具建立、編輯與發布，其內容憑證即可通過驗證。使用非 C2PA 工具對符合 C2PA 規格的媒體檔案所做的任何修改，都會被視為竄改，導致驗證失敗。

## 支援的模型

下列模型支援內容憑證。使用所列模型建立或修改的所有圖片或影片，都會由 Google LLC 自動進行數位簽署。內容憑證中會將「Google Media Processing Services」指定為所用的應用程式或裝置。

- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [`gemini-omni-1.1-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt)
- [`gemini-omni-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)
- [`virtual-try-on-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt)
- [`veo-2.0-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-001)
- [`veo-2.0-generate-exp`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-exp)
- [`veo-2.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-preview)
- [`veo-3.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-0-generate#3.0-generate-preview)
- [`veo-3.0-fast-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-0-generate#3.0-fast-generate-preview)
- [`veo-3.0-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-0-generate#3.0-generate-001)
- [`veo-3.0-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-0-generate#3.0-fast-generate-001)
- [`veo-3.1-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-preview)
- [`veo-3.1-fast-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-preview)
- [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001)
- [`veo-3.1-lite-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview)
- [`lyria-3-clip-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/lyria/lyria-3.md.txt#lyria-3-clip-preview)
- [`lyria-3-pro-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/lyria/lyria-3.md.txt#lyria-3-pro-preview)

## 後續步驟

指南

### [使用 Gemini 產生及編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt)


使用 Gemini 的圖片生成模型（Nano Banana 與 Nano Banana Pro）建立及編輯圖片。

<br />