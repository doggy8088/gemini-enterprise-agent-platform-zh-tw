---
title: "安全性公告"
original_title: "Security bulletins"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/security-bulletins"
lastmod: "2026-11-20T00:25:09+00:00"
---

以下說明與 Gemini Enterprise Agent Platform 相關的所有安全性公告。

如要取得最新的安全性公告，請執行下列其中一項操作：

- 將本頁的網址加入您的 [Feed 閱讀器](https://wikipedia.org/wiki/Comparison_of_feed_aggregators)。
- 將 Feed 網址直接加入您的 Feed 閱讀器：

  ```bash
  https://cloud.google.com/feeds/vertex-ai-security-bulletins.xml
  ```

## GCP-2026-012

**發布日期：** 2026-02-20

| 說明 | 嚴重性 | 備註 |
|---|---|---|
| 在 Google Cloud Gemini Enterprise Agent Platform 中，Vertex AI Experiments 1.21.0 版至 1.133.0 版之前（不含 1.133.0 版）發現一個涉及可預測儲存桶命名的弱點。**我該怎麼做？** 緩解此弱點不需要客戶採取任何行動。[CVE-2026-2473](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-2473) 可讓未經驗證的遠端攻擊者透過預先建立可預測命名的 Cloud Storage 儲存桶 (Bucket Squatting)，達成跨租戶遠端程式碼執行、模型竊取與汙染。此弱點是在 Vertex AI Experiments 1.21.0 版中發現，列於 CVE-2026-2473 之下。緩解措施已套用至 1.133.0 版及更新版本。 | High | [CVE-2026-2473](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-2473) |

## GCP-2026-011

**發布日期：** 2026-02-20

| 說明 | 嚴重性 | 備註 |
|---|---|---|
| 在專屬代管服務 (Exclusively-Hosted-Service) 上的 Google google-cloud-aiplatform (Gemini Enterprise Agent Platform Python SDK 視覺化) 中，`_genai/_evals_visualization` 發現一個儲存型跨網站指令碼 (XSS) 弱點。**我該怎麼做？** 客戶必須將 google-cloud-aiplatform Python SDK 更新至 1.131.0 版 (於 2025-12-16 發布) 或更新版本，才能取得修正。[CVE-2026-2472](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-2472) 可讓未經驗證的遠端攻擊者透過將指令碼逸出序列插入模型評估結果或資料集 JSON 資料，在受害者的 Jupyter 或 Colab 環境中執行任意 JavaScript。此弱點是在 1.131.0 版之前的 Google google-cloud-aiplatform (Gemini Enterprise Agent Platform Python SDK) 中發現，列於 CVE-2026-2472 之下。 | High | [CVE-2026-2472](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-2472) |

## GCP-2023-036

**發布日期：** 2023-10-30

| 說明 | 嚴重性 | 備註 |
|---|---|---|
| [Deep Learning VM Images](https://docs.cloud.google.com/deep-learning-vm/docs/images.md.txt) 是一組預先封裝的虛擬機器映像檔，內含可直接執行的深度學習架構。最近在 `libwebp` 程式庫的 \`ReadHuffmanCodes()\` 函式中發現一個越界寫入弱點。這可能會影響使用此程式庫的映像檔。Google Cloud 會持續掃描公開發布的映像檔，並更新套件，確保最新發布版本納入已修補的發行版。Deep Learning VM Images 已更新，確保最新的 VM 映像檔包含已修補的發行版。採用最新 VM 映像檔的客戶不會受到此弱點影響。**我該怎麼做？** 使用已發布 VM 映像檔的 Google Cloud 客戶應確保採用最新映像檔，且環境已按照 [共同責任模型](https://cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate)保持最新。[CVE-2023-4863](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2023-4863) 可能遭到攻擊者利用來執行任意程式碼。此弱點是在 116.0.5845.187 之前的 Google Chrome 以及 1.3.2 之前的 \`libwebp\` 中發現，列於 CVE-2023-4863 之下。 | High | [CVE-2023-4863](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2023-4863) |

## GCP-2023-029

**發布日期：** 2023-10-03

| 說明 | 嚴重性 | 備註 |
|---|---|---|
| TorchServe 用於代管 PyTorch 機器學習模型，以進行線上預測。Gemini Enterprise Agent Platform 提供依賴 TorchServe 的預先建置 PyTorch 模型服務容器。最近在 TorchServe 中發現弱點，若 TorchServe 的模型管理 API 對外公開，攻擊者便可控制 TorchServe 部署。已將 PyTorch 模型部署至 Gemini Enterprise Agent Platform 線上預測的客戶不受這些弱點影響，因為 Gemini Enterprise Agent Platform 不會公開 TorchServe 的模型管理 API。在 Gemini Enterprise Agent Platform 以外使用 TorchServe 的客戶應採取預防措施，確保部署設定安全無虞。**我該怎麼做？** 已部署使用 Gemini Enterprise Agent Platform [預先建置的 PyTorch 服務容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#pytorch) 的 Gemini Enterprise Agent Platform 客戶不需要採取任何行動來處理這些弱點，因為 Gemini Enterprise Agent Platform 的部署不會將 TorchServe 的管理伺服器公開至網際網路。在其他環境中使用預先建置的 PyTorch 容器的客戶，或使用自訂建置或第三方 TorchServe 發行版的客戶，應執行下列操作： - 確保 TorchServe 的模型管理 API 不會公開至網際網路。只要確保 `management_address` 繫結至 `127.0.0.1`，即可將模型管理 API 限制為僅供本機存取。 - 使用 `allowed_urls` 設定，確保模型只能從預期的來源載入。 - 盡快將 TorchServe 升級至 0.8.2 版，該版本包含此問題的緩解措施。作為預防措施，Gemini Enterprise Agent Platform 將於 2023-10-13 之前發布已修正的預先建置容器。**正在處理哪些弱點？** 在大多數 TorchServe Docker 映像檔 (包括 Gemini Enterprise Agent Platform 發布的映像檔) 中，TorchServe 的管理 API 預設會繫結至 `0.0.0.0`，可供外部請求存取。在 TorchServe 0.8.2 中，管理 API 的預設 IP 位址已變更為 `127.0.0.1`，可緩解此問題。[CVE-2023-43654](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2023-43654) 與 [CVE-2022-1471](https://github.com/pytorch/serve/security/advisories/GHSA-4mqg-h5jf-j9m7) 可讓有權存取管理 API 的使用者從任意來源載入模型並遠端執行程式碼。TorchServe 0.8.2 納入這兩個問題的緩解措施：遠端程式碼執行路徑已移除，且若使用 `allowed_urls` 的預設值，會發出警告。 | High | [CVE-2023-43654](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2023-43654), [CVE-2022-1471](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2022-1471) |
