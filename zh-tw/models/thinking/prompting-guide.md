---
title: "思考提示詞指南"
original_title: "Thinking prompting guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/prompting-guide"
lastmod: "2026-11-20T00:25:38+00:00"
---

有效的提示詞設計，是充分發揮 Gemini 思考模型效益的關鍵。本指南概述
思考模型建議的提示詞做法。

## 從一般指示開始

先以描述期望結果的一般指示開始。從低複雜度的提示詞著手，觀察模型最初
如何思考回應方式。

|---|
| **提示詞：** ``` Describe the most unusual or striking architectural feature you've ever seen in a building or structure. ``` **回應：** ``` <...> The most unusual architectural feature that has truly stayed with me is the "floating roof" of the Heydar Aliyev Center in Baku, Azerbaijan, designed by Zaha Hadid Architects. Visually, it's breathtaking. Imagine a vast, undulating landscape of pure white, seemingly draped over the building. It's not just a roof in the traditional sense; it's an extension of the ground, flowing seamlessly upwards and over the building's various spaces before curving back down to meet the earth again. There are no sharp angles, no rigid lines. Instead, everything is fluid, organic, and continuous. It resembles a giant, pristine white wave frozen in motion, or perhaps a sand dune sculpted by an unseen wind. <...> ``` (gemini-2.5-pro-exp-03-25) |

## 提供逐步指示

如果初次嘗試未得到預期結果，可以提供更明確的逐步指示來優化提示詞，
引導 Gemini 走完解題流程，讓方法更聚焦。這能讓你以明確的建議和引導，
主導模型對任務的初步理解。

|---|
| **提示詞：** ``` Now imagine that architectural feature is not just for looks, but has a specific function or purpose related to the building's environment or the people who use it. Explain what that function could be and how it enhances the building's overall design and usability. ``` **回應：** ``` <...> Let's imagine that the "floating roof" of the Heydar Aliyev Center is not purely aesthetic but serves a crucial environmental and user-centric function: it's designed as a sophisticated climate moderator and natural ventilation system for the Baku environment. Here's how this function would work and enhance the building: Function: Passive Climate Control and Natural Ventilation System Shading and Solar Heat Mitigation: The undulating curves of the white GFRC roof are strategically shaped and oriented to provide optimal shading throughout the day, year-round. Baku experiences intense sun, especially during the summer. The overhanging curves, acting like giant brise-soleils, would block direct sunlight from hitting the building's glass facade, significantly reducing solar heat gain. The varying heights and depths of the curves would create dynamic shade patterns, ensuring that different parts of the building are shaded at different times of the day, optimizing comfort and reducing the need for excessive air conditioning. The white color of the GFRC further enhances this by reflecting a large portion of the solar radiation. <...> ``` (gemini-2.5-pro-exp-03-25) |

## 結合思考的多範例提示

多範例提示（multishot prompting）結合思考功能，能進一步提升 Gemini 的
理解力，並提高回應的準確度。在提示詞中提供數組輸入與輸出的配對範例，
示範期望的行為和輸出格式。

|---|
| **提示詞：** ``` Example 1: User: What is the tallest mountain in the world? Assistant: Mount Everest Example 2: User: What is the largest ocean? Assistant: Pacific Ocean User: What is the longest river in the world? Assistant: ``` **回應：** ``` Amazon River ``` (gemini-2.5-pro-exp-03-25) |

## 定義輸出與行為

建構讓使用者直接與模型互動的應用程式時，你可能會想為 Gemini 輸出與
回應的語氣和格式提供指引。

### 系統指示

系統指示是模型在處理提示詞之前先處理的一組指示。每次向模型下提示詞時，
系統指示都會被重新參照，告訴模型你希望它如何行事與回應。例如，你可以
加入角色或人設、背景資訊，以及格式指示等內容。

|---|
| **提示詞：** ``` System Instruction: You are a helpful and concise coding tutor. Always provide code examples and explain them briefly. User Prompt: Explain what is a closure in Javascript and give an example. ``` **回應：** ``` function outerFunction(outerVar) { function innerFunction(innerVar) { console.log(outerVar); // Accessing outerVar from outerFunction's scope console.log(innerVar); } return innerFunction; } const closureExample = outerFunction('I am from outer'); closureExample('I am from inner'); Explanation: A closure is created when a function (innerFunction in this example) is defined inside another function (outerFunction) and the inner function remembers and has access to the variables from the outer function's scope, even after the outer function has finished executing. In the example: outerFunction is called with 'I am from outer' and returns innerFunction. closureExample now holds a reference to innerFunction. When closureExample('I am from inner') is called, innerFunction executes. Even though outerFunction has already finished, innerFunction can still access and use outerVar (which is 'I am from outer') because of the closure. In essence, the innerFunction "closes over" the variables of its outer function's scope, creating a closure. ``` (gemini-2.5-pro-exp-03-25) |

### 驗證與反思

在系統指示或提示詞中直接加入具體的驗證步驟。例如，請 Gemini 查證其
來源、檢視其推理、找出潛在錯誤，並檢查最終答案。

|---|
| **提示詞：** ``` Verify the following statement and provide your sources: The capital of Brazil is Rio de Janeiro. ``` **回應：** ``` The statement "The capital of Brazil is Rio de Janeiro" is incorrect. The current capital of Brazil is Brasília. Rio de Janeiro was the capital of Brazil for a significant period, from 1763 to 1960. However, the capital was moved to Brasília in 1960 as part of a plan to develop the country's interior and create a more centrally located capital. Verification and Sources: You can easily verify this information from numerous reliable sources: Encyclopedias: Britannica: Searching for "Brazil" on Britannica will clearly state Brasília as the capital. https://www.britannica.com/place/Brazil (Look for the "Capital" information in the introductory summary or "Geography" section) Wikipedia: The Wikipedia article for "Brazil" also states Brasília as the capital. https://en.wikipedia.org/wiki/Brazil (Look in the infobox or introductory section) Government and Official Sources: CIA World Factbook: This is a highly reliable source for country information. Searching for "Brazil" will list Brasília as the capital. https://www.cia.gov/the-world-factbook/countries/brazil/ (Look under "Government" > "Capital") Official Website of the Brazilian Government (if accessible and in English): While navigating official government websites can sometimes be complex, they would definitively list Brasília as the capital. Geographic Resources: National Geographic: Their website and publications will confirm Brasília as the capital of Brazil. Atlases and Geography Textbooks: Any modern atlas or geography textbook will list Brasília as the capital. Why the confusion? The confusion might arise because: Rio de Janeiro is a very famous Brazilian city: It's a major tourist destination, known for its beaches, Carnival, and iconic landmarks like Christ the Redeemer. Its past status as capital adds to its historical significance and public recognition. Historical context: Rio de Janeiro was the capital for a long time. People who learned about Brazil in the past might remember it as the capital. In conclusion, the statement is false. The capital of Brazil is Brasília, not Rio de Janeiro. Rio de Janeiro was the former capital but is no longer the current capital. You can confidently use the sources listed above to verify this information. ``` (gemini-2.5-pro-exp-03-25) |

## 偵錯與引導

Agent Studio 讓開發人員能在 UI 中查看模型的思考過程。偵錯時，身為開發
人員檢視自己的提示詞，這會很有幫助：

### 分析思考過程

仔細檢視 Gemini 的思考過程，找出可能偏離方向的地方。這項分析能提供
寶貴線索，協助你優化提示詞，讓應用程式穩定得到預期的回應。

*範例情境：如果 Gemini 的思考過程顯示它誤解了複雜指示中的某個步驟，
你可以優化提示詞，釐清該步驟。*

|---|
| **提示詞：** ``` Step 1: Summarize the following article about quantum physics. Step 2: Translate the summary into Spanish. Step 3: Extract the key entities from the Spanish summary. Article: ... [Article Text] ... ``` **Gemini 的思考過程分析（範例）：** ``` The user wants me to process an article about Google's new quantum chip called Willow in three steps: Step 1: Summarize the article. Step 2: Translate the summary into Spanish. Step 3: Extract the key entities from the Spanish summary. Let's break down each step. Step 1: Summarize the article. I need to read the article and identify the main points. The article is about Google's new quantum chip, Willow, and its achievements. The key achievements are: Exponential error reduction as qubits scale up. Outperforming supercomputers in a benchmark computation (RCS). Willow is a step towards commercially relevant quantum computing. It's the first system below threshold for quantum error correction. It achieved a benchmark computation in under 5 minutes that would take a supercomputer 10 septillion years. It was fabricated in a new facility. It has state-of-the-art performance and high quality qubits. Google is looking towards real-world applications with Willow. Quantum computing will benefit AI. I will synthesize these points into a concise summary. Step 2: Translate the summary into Spanish. Once I have the summary in English, I will translate it into Spanish. I need to ensure the translation is accurate and natural-sounding in Spanish. Step 3: Extract the key entities from the Spanish summary. After translating the summary, I will identify and extract the key entities. Key entities are typically nouns or noun phrases that represent important objects, concepts, or actors. In this context, they will likely include: Names of chips (Willow, Sycamore) Companies/Organizations (Google Quantum AI, Google Research) Technologies (quantum chip, quantum computer, qubits, quantum error correction, superconducting quantum system, classical computers, supercomputers, AI) Benchmarks (random circuit sampling, RCS) People (Julian Kelly, Peter Shor, David Deutsch, Sergio Boixo, Hartmut Neven, John Preskill) Concepts (exponential error reduction, below threshold, beyond breakeven, state-of-the-art performance, commercially relevant applications, quantum mechanics, multiverse, T1 times, system benchmarks, algorithmic benchmarks) I will need to carefully review the Spanish summary to identify these entities and list them out. ``` |

### 提供修正回饋

如果你在 Gemini 的推理中發現錯誤或不一致之處，請在提示詞和系統指示中
提供修正回饋，預先防範模型回應偏離你預期的結果。

|---|
| **提示詞：** ``` You are an expert in botany. When asked to identify a plant, focus on leaf shape, flower structure, and stem characteristics. Identify this plant based on these characteristics: ... [Plant Characteristics Description] ... Previous incorrect response focused on habitat only. Please disregard habitat and focus on morphology. ``` **優化後的提示詞（如需依思考過程調整）：** ``` Previous incorrect response focused on habitat only. Please disregard habitat and focus on morphology. ``` **回應：** ``` Tabebuia vellosoi ``` (gemini-2.5-pro-exp-03-25) |

## 善用長輸出與長篇思考

思考功能會在 token 輸出中生成「思考」，呈現 Gemini 詳細的推理過程。
如要充分運用這些輸出：

### 檢視推理過程

密切留意 Gemini 的推理過程（可在 Agent Studio UI 中查看），瞭解它如何
拆解任務，以及它為你的輸出做了哪些選擇。這能幫助你理解它如何得出結論。

### 在推理中提供引導

如果你希望輸出特別長，可以在提示詞中提供更多引導，限制完成提示詞任務
所需的思考量。這樣能把更多的 token 輸出保留給回應本身。

*範例：對於詳細報告，你可以在提示詞中指定章節與小節，引導 Gemini 的
思考，並有效組織輸出結構。*

|---|
| **提示詞：** ``` Generate a detailed report on the impact of climate change on coastal ecosystems. Report Structure: Introduction Rising Sea Levels 2.1. Impact on Mangroves 2.2. Impact on Coral Reefs Ocean Acidification 3.1. Impact on Shellfish 3.2. Impact on Plankton Extreme Weather Events 4.1. Increased Storm Intensity 4.2. Coastal Erosion Conclusion Provide detailed analysis within each section. ``` **回應：** ``` <...> Climate Change Impact on Coastal Ecosystems: A Detailed Report 1.  Introduction Coastal ecosystems, the dynamic interface between land and sea, are among the most productive and biodiverse environments on Earth. They provide crucial ecosystem services, including coastal protection, fisheries, carbon sequestration, and support for a vast array of species. However, these vital ecosystems are increasingly threatened by the multifaceted impacts of climate change. Driven by anthropogenic greenhouse gas emissions, climate change is manifesting in several interconnected ways that are profoundly altering the physical and chemical conditions of coastal environments. This report will delve into the key impacts of climate change on coastal ecosystems, focusing on rising sea levels, ocean acidification, and extreme weather events, and their specific consequences for critical habitats like mangroves and coral reefs, and key organisms like shellfish and plankton. Understanding these impacts is crucial for developing effective conservation and management strategies to mitigate the damage and enhance the resilience of these invaluable ecosystems. 2.  Rising Sea Levels Rising sea levels are a direct and significant consequence of global warming, driven by thermal expansion of seawater and the melting of land ice (glaciers and ice sheets). This phenomenon poses a direct threat to low-lying coastal ecosystems by inundating habitats, altering salinity regimes, and increasing erosion rates. The rate of sea level rise is accelerating, and projections for the 21st century indicate a continued upward trend, with potentially devastating consequences for coastal environments. 2.1. Impact on Mangroves Mangrove forests are unique coastal ecosystems found in tropical and subtropical intertidal zones. They provide numerous benefits, including coastal protection against storms, nursery grounds for fish and invertebrates, and significant carbon sequestration... <...> ``` (gemini-2.5-pro-exp-03-25) |

## 後續步驟

Overview

### [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)


瞭解 Gemini 的思考能力、支援的模型，以及如何設定思考層級。

Guide

### [Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)


瞭解如何使用思考簽章，在多輪與多步驟對話中保留 Gemini 的推理狀態。

Guide

### [Prompt design strategies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)


探索 Gemini 模型的一般提示詞設計策略。

<br />