---
title: "沙箱環境"
original_title: "Sandbox Environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment"
lastmod: "2026-12-04T00:47:42+00:00"
---

> [!WARNING]
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), the "Agentic AI Services" terms in the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos). Pre-GA products and features may have limited support, and changes to pre-GA products and features may not be compatible with other pre-GA versions. For more information, see the [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
> These Pre-GA products are in various stages of internal testing and review. As such, **do not use proprietary, sensitive, or other confidential data with these products**. These products are available to Customers solely for limited testing and evaluation, and you may not use them for commercial or production purposes.

Agent Platform 上的 Managed Agents API 採用標準、隔離的 Linux 沙箱運作。在這個安全、全代管的執行容器中，自訂代理程式開箱即可進行推理、規劃工作流程、執行 bash 指令，以及讀寫檔案。

每個沙箱環境都提供以下核心系統與控制功能：

- **持久性檔案系統：** 在多輪互動之間，安全地保存檔案、代理程式邏輯與執行狀態。

- **Bash 終端機：** 提供安全的環境，可執行終端機指令、執行自訂指令碼，以及處理本機檔案。

- **網路隔離：** 預設停用外部網路存取。您可以明確宣告網路 `allowlist`，讓代理程式存取公開網際網路資源或下載外部程式庫。

- **可擴充的整合功能：** 支援動態匯入自訂功能，包括標準 Web API、Model Context Protocol (MCP) 伺服器，或來自 Skill Registry 的技能。

## 沙箱權限與安全性

為維持標準的企業安全邊界，遠端沙箱依下列權限模型運作：

- **網路隔離：** 預設情況下，沙箱無法存取外部網路。在環境設定中設定網域許可清單，即可明確啟用連線功能。許可清單範例請參閱 [設定網路存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage#configure-network-access)。

- **最小權限執行：** 啟用網路存取後，容器仍不具備特殊權限的管理憑證或權限。預設情況下，它只能查詢可公開存取的網際網路位置。

- **Cloud Storage 與 Skill Registry 掛載的資料範圍：** 當您附加來自 [Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#create-basic-agent) 或 [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry) 的外部資料來源時，環境會取得範圍受限的授權 token，設計上僅能存取代理程式設定中指定的特定目錄或技能。沙箱不含任何環境憑證，也無法存取您專案中的其他存放區或檔案。

- **MCP 憑證範圍：** [Model Context Protocol (MCP) 伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage#create-agent-mcp) 的標頭設定含有後端驗證 token，僅在存取您設定中所定義的特定 MCP 端點時才會傳送。

## 執行與生命週期管理

下列標準參數規範沙箱的執行與生命週期：

- **沙箱環境：** 代理程式在全代管的沙箱環境中執行，並使用 Antigravity harness 進行協調調度。

- **沙箱存留時間 (TTL)：** 沙箱環境的標準存留時間 (TTL) 為 7 天。每次新的互動都會自動重設此計時器，確保使用中的代理程式持續可用。

- **代理程式設定持久性：** 後端會持久保存代理程式設定，直到您向 Agents API 傳送明確的 `DELETE` 請求為止。

- **代理程式協作：** 當您在互動時提供相同的 `env_id`，多個代理程式會共用同一個環境。

## 預先安裝的軟體

沙箱包含一組標準 Linux 工具程式：

| 類別 | 套件／工具 |
|---|---|
| **UNIX 工具** | - `bc` - `curl` - `fd-find` - `gawk` - `gcloud CLI` - `git` - `htop` - `iproute2` - `jq` - `lsof` - `procps` - `ripgrep` - `rsync` - `tree` - `unzip` - `wget` - `which` |
| **Python 3.11 套件** | - `ast-grep-cli` - `beautifulsoup4` - `google-genai` - `numpy` - `pandas` - `pyyaml` - `requests` |
| **Node.js 20 全域套件** | - `create-next-app` - `create-vite` - `typescript` |

啟用網路存取時，代理程式可在執行階段使用 `pip install` 或 `npm install` 安裝其他套件。這些套件會保存在環境快照中，並在重複使用相同 `env_id` 的互動中持續可用。

## 技能掛載架構

當您在代理程式的 `base_environment.sources` 中設定來自 Skill Registry 等來源的外部技能時，這些資源會直接附加到沙箱檔案系統中。系統會將每個技能放入指定的目標目錄，並保留原始技能套件的目錄結構。這樣的組織方式有助於確保代理程式能找到個別的技能檔案。

### 來源設定範例

以下範例從 Skill Registry 附加三項技能：

```json
"sources": [
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/pdf-skill",
    "target": "/.agent/skills/"
  },
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/finance-skill",
    "target": "/.agent/skills/"
  },
  {
    "type": "skill_registry",
    "source": "projects/{projectID}/locations/{location}/skills/git-skill",
    "target": "/.agent/other-skills/"
  }
]
```

### 掛載後的沙箱檔案系統結構

沙箱環境佈建完成後，檔案會掛載並在容器中組織如下：

    / (root)
    └── .agent/
        ├── skills/                    <-- Mount Target for pdf-skill & finance-skill
        │   ├── pdf-skill/             <-- Preserved skill directory
        │   │   ├── SKILL.md
        │   │   └── scripts/
        │   └── finance-skill/         <-- Preserved skill directory
        │       ├── SKILL.md
        │       └── scripts/
        └── other-skills/              <-- Mount Target for git-skill
            └── git-skill/             <-- Preserved skill directory
                ├── SKILL.md
                └── scripts/

## 沙箱內建工具

在代管環境中執行時，代理程式可使用數項預設工具：

| 工具名稱 | 說明 |
|---|---|
| `bash` | 在沙箱終端機中執行 shell 指令，並傳回輸出。 |
| `file_system` | 讀取、寫入及刪除檔案內容，並列出目錄內容。 |

## 後續步驟

總覽

### [Agent Platform 上的 Managed Agents API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)


瞭解 Agent Platform 上的 Managed Agents API：一個以設定為導向、REST 優先的環境，用於建構自主代理程式。

指南

### [建立及管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)


瞭解如何使用 REST API 建立、更新、列出、取得及刪除代理程式。

指南

### [與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)


瞭解如何在執行階段與代理程式互動、管理工作階段狀態，以及動態覆寫設定。
