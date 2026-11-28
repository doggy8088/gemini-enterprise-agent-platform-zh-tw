---
title: "提示詞迭代"
original_title: "Prompt iteration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-iteration"
lastmod: "2026-11-20T00:25:09+00:00"
---

提示詞設計通常需要經過幾次迭代，才能穩定地得到理想的回應。您的提示詞設計策略應套用
[提示詞設計
最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies#best-practices)，並逐步精進。測試效能是否符合使用情境需求時，您可以迭代地引入部分或全部最佳做法。

此外，提示詞中內容的順序有時會影響回應。試著改變內容順序，觀察回應如何變化。例如，對於多模態提示詞，可以試著在指令之前先將檔案加入提示詞。

當您收到模型的回應時，記下您喜歡與不喜歡回應的哪些方面，並修改提示詞，引導模型給出最符合您使用情境的回應。

## 範例

在這個範例中，假設您希望模型為您的產品撰寫廣告文案。您可以先定義下列提示詞內容：

- **目標：** Create ad copy
- **上下文：**
  - Categories: scarcity, exclusivity
  - Product description: "Chromecast is a device that allows users to wirelessly cast their content from other devices, so they can watch their favorite movies, TV shows, photos, websites, and more on their TV. Chromecast can display content from Android smartphones and tablets, iPhones \& iPads, Windows and Mac laptops, and the Chromebook Pixel."
- **限制條件：** Each response should be two sentences or less.

嘗試不同的內容提供方式，能幫助您確保模型的回應最符合需求。假設您將提示詞內容原封不動地提供給模型：

| 第一次迭代 |
|---|
| **Prompt:** ``` Create ad copy. Categories: scarcity, exclusivity Product description: "Chromecast is a device that allows users to wirelessly cast their content from other devices, so they can watch their favorite movies, TV shows, photos, websites, and more on their TV. Chromecast can display content from Android smartphones and tablets, iPhones & iPads, Windows and Mac laptops, and the Chromebook Pixel." Constraints: Each response should be two sentences or less. ``` **Response:** ``` Scarcity *  Time is running out to experience the future of entertainment! Get your Chromecast before they're gone. *  Limited quantities available! Don't miss your chance to own the streaming device everyone's talking about. Exclusivity *  Unlock a world of entertainment with Chromecast. Experience the freedom of streaming like never before. *  Upgrade your home entertainment with the exclusive Chromecast device. Join the elite group of cord-cutters who stream smarter. ``` (gemini-pro) |

接著，您可以試著重新編排提示詞格式，看看當提示詞的目標、限制條件與部分上下文合併成單一句子時，回應會如何變化：

| 第二次迭代 |
|---|
| **Prompt:** ``` Create scarcity and exclusivity-focused ad copy that is less than two sentences. Product description: "Chromecast is a device that allows users to wirelessly cast their content from other devices, so they can watch their favorite movies, TV shows, photos, websites, and more on their TV. Chromecast can display content from Android smartphones and tablets, iPhones & iPads, Windows and Mac laptops, and the Chromebook Pixel." ``` **Response:** ``` Options for Scarcity & Exclusivity-Driven Chromecast Ads: Option 1 (Scarcity): "Limited quantities available! Get your Chromecast today before they're gone and unlock a world of on-demand entertainment." Option 2 (Exclusivity): "Experience entertainment like never before. Chromecast: the ultimate upgrade for your TV, available for a limited time." ``` (gemini-pro) |

這一次，模型的回應中每個類別只有一個文案選項。如果您發現每個類別至少需要兩個選項，而且不想限制回應長度，可以修改限制條件，再試一次提示詞：

| 第三次迭代 |
|---|
| **Prompt:** ``` Create two ad-copies about scarcity and two ad-copies about exclusivity. Product description: "Chromecast is a device that allows users to wirelessly cast their content from other devices, so they can watch their favorite movies, TV shows, photos, websites, and more on their TV. Chromecast can display content from Android smartphones and tablets, iPhones & iPads, Windows and Mac laptops, and the Chromebook Pixel." ``` **Response:** ``` Scarcity Ad Copies: Ad 1: Headline: Don't miss out! Chromecast is flying off the shelves! Body: Experience the magic of Chromecast before it's too late! Limited quantities are available, so grab yours now and start enjoying your favorite entertainment on the big screen. Ad 2: Headline: Last chance! Chromecast is almost sold out. Body: Time is running out to get your hands on Chromecast. Upgrade your TV experience today and enjoy seamless streaming from all your devices. Don't wait, supplies are limited! Exclusivity Ad Copies: Ad 1: Headline: Unlock a world of entertainment with the exclusive Chromecast. Body: Join the elite group of Chromecast users and experience the future of television. Enjoy effortless streaming, endless entertainment options, and unparalleled convenience. Chromecast: It's not just TV, it's an experience. Ad 2: Headline: Elevate your home entertainment with the Chromecast advantage. Body: Go beyond ordinary TV with Chromecast. Seamlessly stream content from all your devices and enjoy a personalized entertainment experience like no other. Discover the exclusivity of Chromecast today. ``` (gemini-pro) |

在第三次迭代中，模型的回應為廣告文案同時包含了標題與內文字段。在這個範例中，假設這個回應符合您的廣告文案需求。

現在您已調整提示詞，得到符合廣告文案需求的回應，接著可以更新並測試提示詞，確保模型日後也能產生格式相近的回應：

| 第四次迭代 |
|---|
| **Prompt:** ``` Create two ad-copies about scarcity and two ad-copies about exclusivity. Include a headline and body for each ad copy. Product description: "Chromecast is a device that allows users to wirelessly cast their content from other devices, so they can watch their favorite movies, TV shows, photos, websites, and more on their TV. Chromecast can display content from Android smartphones and tablets, iPhones & iPads, Windows and Mac laptops, and the Chromebook Pixel." ``` **Response:** ``` Scarcity Ads: Ad 1: Headline: Last Chance! Chromecast is Selling Out Fast Body: Get the Chromecast experience before it's gone! Limited quantities remain. Upgrade your TV time today! Ad 2: Headline: Don't Miss Out! Chromecast Stock is Running Low Body: Time is running out to grab your Chromecast. Enjoy seamless streaming on the big screen. Order now while supplies last! Exclusivity Ads: Ad 1: Headline: Unlock the Ultimate Viewing Experience with Chromecast Body: Join the elite group of Chromecast users and enjoy unparalleled streaming convenience. Elevate your entertainment today! Ad 2: Headline: Experience the Future of Entertainment: Get Your Chromecast Body: Be among the first to enjoy the cutting-edge technology of Chromecast. Stream anything, anytime, effortlessly.  Upgrade your home entertainment now! ``` (gemini-pro) |

這一次，即使加上了額外的限制條件，模型的回應仍與上一次迭代非常相近，這表示您已成功迭代了提示詞。

如本範例所示，提示詞迭代是提示詞設計過程中不可或缺的一環，能協助您引導模型為您的使用情境產生最佳結果。

## 後續步驟

- 瞭解如何使用 [Gemini Enterprise Agent Platform 提示詞最佳化工具 (Preview)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt)，為 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 最佳化提示詞。
