---
title: "PersistentDiskSpec"
original_title: "PersistentDiskSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PersistentDiskSpec"
lastmod: "2026-06-09T17:56:54+00:00"
---

# PersistentDiskSpec

代表 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 與 \[hyperdisk\]\[https://cloud.google.com/compute/docs/disks/hyperdisks\] 選項的規格。
欄位 `diskType` `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）"pd-standard"（Persistent Disk 傳統硬碟）"pd-balanced"（平衡型 Persistent Disk）"pd-extreme"（極致型 Persistent Disk）"hyperdisk-balanced"（平衡型 Hyperdisk）"hyperdisk-extreme"（極致型 Hyperdisk）"hyperdisk-balanced-high-availability"（高可用性平衡型 Hyperdisk）"hyperdisk-ml"（Hyperdisk ML）"hyperdisk-throughput"（高輸送量 Hyperdisk）
`diskSizeGb` `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小，以 GB 為單位（預設為 100GB）。

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |
