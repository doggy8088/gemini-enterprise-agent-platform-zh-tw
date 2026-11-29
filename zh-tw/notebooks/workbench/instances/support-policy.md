---
title: "支援政策"
original_title: "Support policy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy"
lastmod: "2026-11-20T00:25:30+00:00"
---

# 支援政策

Gemini Enterprise Agent Platform Workbench 映像檔經過測試與驗證，可在 Google Cloud 上執行資料科學
和機器學習工作負載。受支援的映像檔會主動修補安全性更新
（CVE）和錯誤修正。本政策適用於 VM 映像檔和自訂容器
基礎映像檔。

如要瞭解映像檔內容和版本管理，請參閱
[映像檔版本管理和生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。
如要瞭解每個版本有哪些變更，請參閱
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)。

## 支援期限

每個映像檔系列自啟用之日起支援 2 年。
在支援期間內：

- 映像檔系列會主動掃描安全性弱點，並定期套用安全性修正。
- 重大錯誤會獲得修補。
- 高優先順序的安全性和錯誤修正會依需求發布；較低優先順序的修正則會定期發布。
- 修正會隨映像檔系列內的次要版本（映像檔名稱）提供。請升級至最新次要版本以取得修正。請參閱[管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt)。
- 不會引入新的重大功能。
- 所有變更都會記錄在[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)中。

## 棄用

發布較新的主要版本後，先前的映像檔系列最終會
棄用。每個映像檔系列都有已發布的發布日期和棄用日期。
詳情請參閱
[映像檔版本管理和生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。

已棄用的映像檔系列不再收到新版本或修正，也不再
指向最新映像檔名稱。現有執行個體仍可繼續執行，您仍可
使用特定已棄用的映像檔名稱建立執行個體。如要繼續收到
修正，請升級至使用中的映像檔系列。請參閱
[管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt)。

映像檔在棄用後的狀態取決於其類型：

| 映像檔類型 | 棄用後 |
|---|---|
| VM 映像檔 | 仍可在 [Compute Engine](https://docs.cloud.google.com/compute/docs/overview.md.txt) 中使用。 |
| 自訂容器映像檔 | 會無限期保留在登錄檔中。 |

改用新的映像檔系列可能會變更 OS、Python 版本、架構和
檔案路徑。請查看
[映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)，並
在跨系列升級前先行測試。

## 與我們聯絡

如需技術支援，請聯絡 Google Cloud Support。如要請求新的映像檔
功能，或新增或升級套件，請透過 Google Cloud
Support 提出請求，並註明映像檔系列和您需要的特定功能。
