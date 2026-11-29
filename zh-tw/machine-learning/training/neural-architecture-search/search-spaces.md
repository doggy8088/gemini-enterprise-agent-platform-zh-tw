---
title: "搜尋空間"
original_title: "Search spaces"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform Neural Architecture Search 搜尋空間是取得良好效能的關鍵。它定義了所有要探索與搜尋的潛在架構或參數。Agent Platform Neural Architecture Search 在
[`search_spaces.py`](https://github.com/google/vertex-ai-nas/blob/main/search_spaces.py)
檔案中提供一組預設搜尋空間：

- `Mnasnet`
- `Efficientnet_v2`
- `Nasfpn`
- `Spinenet`
- `Spinenet_v2`
- `Spinenet_mbconv`
- `Spinenet_scaling`
- `Randaugment_detection`
- `Randaugment_segmentation`
- `AutoAugmentation_detection`
- `AutoAugmentation_segmentation`

> [!NOTE]
> **注意：**我們僅針對 MnasNet 與 SpineNet 搜尋空間發布詳細的驗證結果，見 [MnasNet 分類筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)與 [SpineNet 物件偵測筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_detection_tfvision.ipynb)。其餘搜尋空間的程式碼是根據已發表的論文撰寫，但我們並未發布這些搜尋空間的驗證結果。這些程式碼應僅*作為範例使用，而非用於基準測試*。

此外，我們還提供下列搜尋空間範例：

- [適用於 3D 點雲的 Lidar 搜尋空間](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_pointpillars_tfvision.ipynb)
- [PyTorch 3D 醫學影像分割搜尋空間範例](https://github.com/google/vertex-ai-nas/blob/main/third_party/medical_3d/medical_3d_search_spaces.py)
- [PyTorch MnasNet 搜尋空間範例](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_pytorch_mnasnet_tutorial.ipynb)

Lidar 筆記本會在筆記本中發布驗證結果。其餘 PyTorch 搜尋空間的程式碼僅應*作為範例使用，而非用於基準測試*。

這些搜尋空間各有特定的使用案例：

- MNasNet 搜尋空間用於影像分類與物件偵測任務，並以 [MobileNetV2](https://arxiv.org/abs/1801.04381) 架構為基礎。
- EfficientNetV2 搜尋空間用於物件偵測任務。EfficientNetV2 新增了 Fused-MBConv 等新運算。詳情請參閱 [EfficientNetV2 論文](https://arxiv.org/abs/2104.00298)。
- NAS-FPN 搜尋空間通常用於物件偵測。詳細說明請見此[小節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#nas-fpn)。
- SpineNet 系列搜尋空間包括 `spinenet`、`spinenet_v2`、`spinenet_mbconv` 與 `spinenet_scaling`。這些搜尋空間通常也用於物件偵測。SpineNet 的詳細說明請見此[小節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#spinenet)。

  - `spinenet` 是此系列中的基礎搜尋空間，在搜尋期間同時提供 *residual* 與 *bottleneck* 區塊候選項。
  - `spinenet_v2` 提供較小版本的 `spinenet`，有助於加快收斂，在搜尋期間僅提供 *bottleneck* 區塊候選項。
  - `spinenet_mbconv` 提供適用於行動平台的 `spinenet` 版本，在搜尋期間使用 *mbconv* 區塊候選項。
  - `spinenet_scaling` 通常在以 `spinenet` 搜尋空間找到良好架構*之後*使用，用於將架構放大或縮小以符合延遲需求。此搜尋會針對影像大小、濾波器數量、濾波器大小與區塊重複次數等項目進行。
- [RandAugment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#randaugment) 與 [AutoAugment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#autoaugment) 搜尋空間可讓您分別針對偵測與分割，搜尋最佳的資料擴增運算。注意：資料擴增通常在已經搜尋到良好模型*之後*才使用。DataAugmentation 的詳細說明請見此[小節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#data-augmentation)。

- [適用於 3D 點雲的 Lidar 搜尋空間](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_pointpillars_tfvision.ipynb)
  展示了對特徵提取器、主幹、解碼器與偵測頭的端到端搜尋。

- [PyTorch 3D 醫學影像分割搜尋空間範例](https://github.com/google/vertex-ai-nas/blob/main/third_party/medical_3d/medical_3d_search_spaces.py)
  展示了對 UNet 編碼器與 UNet 解碼器的搜尋。

大多數情況下，這些預設搜尋空間已足夠使用。不過，如有需要，您可以[自訂](https://github.com/google/vertex-ai-nas/blob/main/third_party/tutorial/vertex_tutorial2.md)這些現有的搜尋空間，或視需要使用 PyGlove 程式庫新增搜尋空間。請參閱[指定 NAS-FPN 搜尋空間的範例程式碼](https://github.com/google/vertex-ai-nas/blob/main/nas_architecture/tunable_nasfpn_search_space.py#L87)。

## MNasnet 與 EfficientNetV2 搜尋空間

MNasNet 與 EfficientV2 搜尋空間定義了不同的 `backbone` 建構選項，例如 `ConvOps`、`KernelSize` 與 `ChannelSize`。`backbone` 可用於分類與偵測等不同任務。

![EfficientNet 的結構。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/backbone.png)

## NAS-FPN 搜尋空間

NAS-FPN 搜尋空間定義了 FPN 層中的搜尋空間，這些層會連結不同層級的特徵以進行物件偵測，如下圖所示。

![NAS-FPN 的結構。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_fpn.png)

## SpineNet 搜尋空間

SpineNet 搜尋空間可搜尋具有尺度排列中繼特徵與跨尺度連結的主幹，在 COCO 上達到單階段物件偵測最先進的效能，運算量減少 60%，且 AP 比 ResNet-FPN 對照組高出 6%。以下是搜尋到的 SpineNet-49 架構中主幹層的連結。

![SpineNet 的結構。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/spine_net.png)

## 資料擴增搜尋空間

在已經搜尋到最佳架構之後，您還可以搜尋最佳的資料擴增政策。資料擴增可以進一步提升先前搜尋到的架構的準確度。

Agent Platform Neural Architecture Search 為兩項任務提供 RandAugment 與 AutoAugment 擴增搜尋空間：(a) 用於物件偵測的 randaugment_detection，以及 (b) 用於分割的 randaugment_segmentation。它會在內部從自動對比、剪切或旋轉等擴增運算清單中選擇要套用至訓練資料的運算。

### RandAugment 搜尋空間

RandAugment 搜尋空間由兩個參數設定：(a) `N`，即要連續套用至影像的擴增運算數量，以及 (b) `M`，即所有這些運算的強度。例如，下圖顯示一個範例，其中 N=2 個運算（剪切與對比）以不同的 M=強度套用至影像。

![套用至影像的 RandAugment。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/image_magnitudes.png)

對於給定的 N 值，運算清單會從運算庫中隨機挑選。擴增搜尋會為手邊的訓練工作找出 `N` 與 `M` 的最佳值。搜尋不使用代理任務，因此會將訓練工作執行到底。

### AutoAugment 搜尋空間

AutoAugment 搜尋空間可讓您搜尋運算的 `choice`、`magnitude` 與 `probability`，以最佳化模型訓練。AutoAugment 搜尋空間可讓您搜尋政策的選擇，而這是 RandAugment 不支援的。
