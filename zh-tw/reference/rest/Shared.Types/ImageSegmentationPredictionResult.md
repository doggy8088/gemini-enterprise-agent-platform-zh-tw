---
title: "ImageSegmentationPredictionResult"
original_title: "ImageSegmentationPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationPredictionResult"
lastmod: "2026-06-09T17:56:45+00:00"
---

# ImageSegmentationPredictionResult

影像分割的預測輸出格式。
欄位 `categoryMask` `string` 一張 PNG 影像，遮罩中的每個像素代表原始影像中該像素被預測所屬的類別。此影像的大小與原始影像相同。AnntoationSpec 與顏色之間的對應關係可於模型的 metadata 中找到。模型會選擇最可能的類別；若沒有任何類別達到信賴閾值，該像素會被標記為背景。
`confidenceMask` `string` 一張單通道影像，以 8 位元無失真 PNG 編碼。此影像的大小與原始影像相同。對於特定像素，顏色越深表示對應像素在 categoryMask 中的類別正確性的信心越低。黑色表示完全沒有信心，白色表示完全有信心。

| JSON representation |
|---|
| ``` { "categoryMask": string, "confidenceMask": string } ``` |