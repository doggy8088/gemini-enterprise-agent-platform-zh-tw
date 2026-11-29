---
title: "閒置關機"
original_title: "Idle Shutdown"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform Workbench 執行個體在閒置一段指定時間後，預設會關機。
本頁說明閒置關機功能，以及如何在建立執行個體期間變更預設的閒置關機設定。

## 總覽

為協助管理費用，Agent Platform Workbench 執行個體預設會在閒置特定時間後關機。
您可以變更時間長短或關閉這項功能。

## 執行閒置關機的必要條件

如要執行閒置關機，您的 Agent Platform Workbench 執行個體
必須啟用客體屬性。客體屬性預設為啟用，
但如果您已關閉客體屬性，可以將 `enable-guest-attributes` 中繼資料鍵設定為 `true` 來啟用客體屬性。請參閱
[更新執行個體的中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt#update)。

## 計費

執行個體關機期間，除了在關機期間執行的排定執行作業外，不會產生 CPU 或 GPU
使用費用。如需排定執行作業的更多資訊，請參閱本頁的
[排定執行作業會在執行個體關機期間執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt#executions)。

執行個體關機期間，磁碟儲存空間費用仍會繼續收取。如需更多資訊，
請參閱[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#notebooks)。

## 關閉閒置關機或變更預設閒置時間

閒置關機預設為啟用，執行個體在閒置 180 分鐘後關機。

您可以在
[建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)時變更這些設定。

如要在現有執行個體上關閉閒置關機或變更閒置時間，請執行下列操作：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下執行個體名稱。

3. 在「**Instance details**」頁面上，按一下「**Software and security**」分頁。

4. 在「**Modify software and security configuration**」區段中：

   - 如要關閉閒置關機，請清除「**Enable Idle Shutdown**」旁邊的核取記號。

   - 如要變更閒置時間，請在「**Time of inactivity before shutdown (Minutes)**」中，將數字變更為您想要的閒置分鐘數。
     在 Google Cloud 控制台中，這項設定可設為 10 到 1440 之間的任何整數值。

5. 按一下「**Submit**」。

## 使用 gcloud CLI 管理閒置關機

Agent Platform Workbench 執行個體的閒置關機是使用
`metadata` 旗標進行管理。如要啟用閒置關機，請建立執行個體，並在中繼資料中加入 `idle-timeout-seconds` 鍵，將值設為秒數。

```bash
gcloud workbench instances create INSTANCE_NAME --metadata=idle-timeout-seconds=86400
```

如要變更閒置關機的時間長短，請更新中繼資料中 `idle-timeout-seconds` 鍵的值。

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=idle-timeout-seconds=43200
```

如要關閉閒置關機，請使用下列指令：

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=idle-timeout-seconds=
```

## 在 Terraform 上管理閒置關機

Terraform 上的 Workbench 執行個體閒置關機，是使用中繼資料欄位中的 `idle-timeout-seconds` 鍵進行管理。

<br />

如要瞭解如何套用或移除 Terraform 設定，請參閱
[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      idle-timeout-seconds = "10800"
    }
  }
}
```

## 閒置關機的運作方式

執行個體在指定時間內沒有核心活動時就會關機。例如，執行儲存格或將新輸出列印
到筆記本，屬於會重設閒置關機計時器的活動。CPU 使用率不會重設閒置關機計時器。

如果您讓 JupyterLab 保持開啟且未與視窗互動，執行個體將在閒置關機時間過後關機。

根據預設，閒置關機會在執行個體的下列位址中尋找執行中的核心活動：

- `127.0.0.1:8080/api/sessions`
- `127.0.0.1:8080/api/terminals`
- `127.0.0.1:8080/api/kernels`

> [!WARNING]
> **警告：** 根據預設，Jupyter 會在通訊埠 8080 上執行。如果變更這個通訊埠，閒置關機將無法偵測任何核心活動。

### 排定執行作業會在執行個體關機期間執行

如果您已在已關機的 Agent Platform Workbench 執行個體中排定筆記本檔案的執行作業，該執行作業仍會依排程執行。

## 後續步驟

- 如要在執行個體關機時仍依排程執行筆記本檔案，請參閱[排定筆記本執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart)。