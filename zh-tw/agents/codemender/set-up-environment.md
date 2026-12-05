---
title: "設定環境"
original_title: "Set Up Environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment"
lastmod: "2026-12-04T00:47:26+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

CodeMender 是一項自主 AI 程式碼安全性代理程式，能掃描、驗證並修補您程式碼集中的深層網路安全弱點。執行 CodeMender 之前，請先下載 CLI 並初始化工作區選項。

## 架構與安全性模型

CodeMender 採用**本機優先的執行模型**：

- **託管推理引擎**：代理式推理、威脅建模與協調邏輯在 Google Cloud 的 Gemini Enterprise Agent Platform 上安全執行。
- **本機執行 CLI**：原始碼絕不會大量離開您的工作站或 CI/CD 容器。本機 `cm` CLI 工具在您的本機沙箱中執行檔案讀取、本機建置檢查與概念驗證（PoC）攻擊驗證，只透過 Gemini Enterprise Agent Platform 上的 Interactions API，將精準的程式碼片段與工具執行結果傳送至雲端後端。

## 環境設定

如要開始使用 CodeMender，請設定您的 Google Cloud 專案、下載並安裝 CLI、設定您的憑證與目標專案，並初始化您的工作區。

### 專案設定與 IAM 權限

下載 CLI 並設定憑證之前，請先確認目標 Google Cloud 專案已正確設定所需的 API 與權限。

#### 所需 API

請確認您的專案已啟用下列 Google Cloud API：

1. **Agent Platform API**（`aiplatform.googleapis.com`）--- 負責進行中工作階段的串流與管理。
2. **Cloud Resource Manager API**（`cloudresourcemanager.googleapis.com`）--- 驗證使用者驗證狀態與專案中繼資料。

#### 建議的預先定義 IAM 角色

如要執行 CLI 指令，使用者應指派下列 IAM 角色：

- **Agent Platform User**（`roles/aiplatform.user`）--- 允許使用者建立、串流及管理進行中的工作階段。
- **[Service Usage Consumer](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageConsumer)**（`roles/serviceusage.serviceUsageConsumer`）--- 讓 CLI 取得您專案的功能更新與目前的模型清單。沒有此角色時，CLI 會使用其內建設定與模型清單，且 `cm health` 會顯示授予該角色的指令。Owner 與 Editor 角色已包含所需權限。

### 下載並安裝 CodeMender CLI

CodeMender CLI 執行檔託管於 Artifact Registry。請選擇您作業系統的分頁，下載並安裝 CLI。

> [!NOTE]
> **注意：** CodeMender 目前僅向有限數量的客戶提供 Public Preview。如需取得存取權，請聯絡您的銷售團隊。

### Linux x86_64

如要下載並安裝 Linux（x86_64）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**執行下列指令：

     ```bash
     gcloud artifacts generic download \
       --project=cmoc-prod \
       --location=us \
       --repository=codemender-cli-production \
       --package=cm \
       --version=stable \
       --name=cm-linux-amd64.zip \
       --destination=./
     ```
   - **curl：**執行下列指令：

     ```bash
     curl -L -o cm-linux-amd64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-amd64.zip:download?alt=media"
     ```
2. 安裝 CLI：

   ```bash
   unzip cm-linux-amd64.zip
   chmod +x cm
   sudo mv cm /usr/local/bin/cm
   ```

### Linux ARM64

如要下載並安裝 Linux（ARM64）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**執行下列指令：

     ```bash
     gcloud artifacts generic download \
       --project=cmoc-prod \
       --location=us \
       --repository=codemender-cli-production \
       --package=cm \
       --version=stable \
       --name=cm-linux-arm64.zip \
       --destination=./
     ```
   - **curl：**執行下列指令：

     ```bash
     curl -L -o cm-linux-arm64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-arm64.zip:download?alt=media"
     ```
2. 安裝 CLI：

   ```bash
   unzip cm-linux-arm64.zip
   chmod +x cm
   sudo mv cm /usr/local/bin/cm
   ```

### macOS Intel

如要下載並安裝 macOS（Intel）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**執行下列指令：

     ```bash
     gcloud artifacts generic download \
       --project=cmoc-prod \
       --location=us \
       --repository=codemender-cli-production \
       --package=cm \
       --version=stable \
       --name=cm-darwin-amd64.zip \
       --destination=./
     ```
   - **curl：**執行下列指令：

     ```bash
     curl -L -o cm-darwin-amd64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-darwin-amd64.zip:download?alt=media"
     ```
2. 安裝 CLI：

   ```bash
   unzip cm-darwin-amd64.zip
   chmod +x cm
   mv cm /usr/local/bin/cm
   ```

### macOS Apple silicon

如要下載並安裝 macOS（Apple silicon）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**執行下列指令：

     ```bash
     gcloud artifacts generic download \
       --project=cmoc-prod \
       --location=us \
       --repository=codemender-cli-production \
       --package=cm \
       --version=stable \
       --name=cm-darwin-arm64.zip \
       --destination=./
     ```
   - **curl：**執行下列指令：

     ```bash
     curl -L -o cm-darwin-arm64.zip "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-darwin-arm64.zip:download?alt=media"
     ```
2. 安裝 CLI：

   ```bash
   unzip cm-darwin-arm64.zip
   chmod +x cm
   mv cm /usr/local/bin/cm
   ```

### Windows x86_64

如要下載並安裝 Windows（x86_64）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**在 PowerShell 中執行下列指令：

     ```bash
     gcloud artifacts generic download `
       --project=cmoc-prod `
       --location=us `
       --repository=codemender-cli-production `
       --package=cm `
       --version=stable `
       --name=cm-windows-amd64.zip `
       --destination=./
     ```
   - **PowerShell：**執行下列指令：

     ```bash
     Invoke-WebRequest -Uri "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-windows-amd64.zip:download?alt=media" -OutFile cm-windows-amd64.zip
     ```
2. 安裝 CLI：

   ```bash
   Expand-Archive -Path cm-windows-amd64.zip -DestinationPath ./
   # Move cm.exe to a permanent folder and add it to your system PATH (e.g. Environmental Variables)
   ```

### Windows ARM64

如要下載並安裝 Windows（ARM64）版 CodeMender CLI：

1. 使用下列任一方法下載套件：
   - **gcloud CLI：**在 PowerShell 中執行下列指令：

     ```bash
     gcloud artifacts generic download `
       --project=cmoc-prod `
       --location=us `
       --repository=codemender-cli-production `
       --package=cm `
       --version=stable `
       --name=cm-windows-arm64.zip `
       --destination=./
     ```
   - **PowerShell：**執行下列指令：

     ```bash
     Invoke-WebRequest -Uri "https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-windows-arm64.zip:download?alt=media" -OutFile cm-windows-arm64.zip
     ```
2. 安裝 CLI：

   ```bash
   Expand-Archive -Path cm-windows-arm64.zip -DestinationPath ./
   # Move cm.exe to a permanent folder and add it to your system PATH (e.g. Environmental Variables)
   ```

### 設定 Google Cloud 憑證與專案

由於 CodeMender CLI 會透過 Interactions API 與雲端託管的推理引擎互動，您必須設定 Google Cloud 應用程式預設憑證（ADC），並在環境中指定目標專案。

1. 如要驗證身分，請執行下列指令並依照登入提示操作：

   ```bash
   gcloud auth application-default login
   ```
2. 將 `GOOGLE_CLOUD_PROJECT` 環境變數設為您的 Google Cloud 專案 ID：

   ```bash
   export GOOGLE_CLOUD_PROJECT="PROJECT_ID"
   ```

   或者，設定您目前使用的 gcloud CLI 專案：

   ```bash
   gcloud config set project PROJECT_ID
   ```

   將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID。

## 初始化工作區

設定好憑證與目標專案後，下一步是在本機環境中初始化 CodeMender。初始化 CodeMender 會建立狀態追蹤檔案，並建立與雲端託管推理引擎的連線設定，藉此準備您的本機工作區。

從程式碼集的根目錄執行 `cm init`，建立本機狀態追蹤檔案並在 `~/.codemender/config.yaml` 中建立基準設定：

```bash
cm init
```

如要建立存放庫範圍的 `.codemender/config.yaml` 檔案，放在您可以提交至版本控制並與團隊共用的[專案根目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#project-root)，請執行 `cm init --project`：

```bash
cm init --project
```

使用 `--verify` 旗標測試與雲端託管推理引擎的連線，並驗證工作區與專案設定：

```bash
cm init --verify
```

> [!NOTE]
> **注意：** 如果您看到 `Resource setup has just started. Please try again shortly.` 這則訊息，表示初始資源佈建正在進行，通常會在幾分鐘內完成。

### 檢查服務連線與權限

如要在不啟動掃描或修改工作區的情況下，驗證您的憑證、設定、網路可連通性與 IAM 權限，請執行 `cm health`：

```bash
cm health
```

`cm health` 指令會依序執行四項檢查，並在第一個失敗的層級停下。您可以在任何目錄執行 `cm health`，甚至在執行 `cm init` 之前也可以。它不會寫入磁碟，也不會消耗模型配額。

若是自動化 CI/CD 預檢或排程的合成監控，請使用 `--strict`，讓專案層級 IAM 檢查被略過時判定為失敗，並使用 `--json` 輸出機器可讀的 JSON 報告：

```bash
cm health --strict --json
```

下表說明 `cm health` 的結束代碼：

| 結束代碼 | 層級 | 說明 |
|---|---|---|
| `0` | --- | 所有健康檢查皆通過。 |
| `10` | `credentials` | CLI 無法取得有效的 OAuth 或應用程式預設憑證 token，或伺服器拒絕了該 token（`401 Unauthorized`）。 |
| `20` | `config` | 本機 `config.yaml` 檔案、`--team-id` 旗標或 `CM_TEAM_ID` 環境變數無效。 |
| `30` | `reachability` | CLI 無法連通 Agent Platform API 端點（例如因 DNS、TLS、Proxy 或 VPC Service Controls 限制）。 |
| `40` | `authorization` | 已連通伺服器，但呼叫者或專案未獲授權執行 CodeMender 掃描（例如缺少 `roles/aiplatform.user` 權限）。 |
| `50` | --- | 健康檢查超過 `--timeout` 時間（預設 `30s`）。 |

`cm health` 支援下列旗標：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `--json` | `false` | 將單一 JSON 物件輸出至標準輸出，包括 `status`、`exit_code`、`backend`、`endpoint`、`location`、`project_id`、`agent_id`、`duration_ms`、`layers`，以及（如有）`warnings` 與 `error`。 |
| `--strict` | `false` | 將健康檢查警告（例如未驗證或略過的專案層級 IAM 權限檢查）視為結束代碼 `40` 的失敗。 |
| `--timeout` | `30s` | 設定健康檢查探測的整體逾時時間。 |

## 設定參數（`config.yaml`）

`config.yaml` 的主要目標是**讓 CodeMender 的代理程式行為與您本機系統的安全性、環境限制與效能需求保持一致**。

由於託管 AI 代理程式會使用您的本機常駐程式用戶端執行本機指令（例如建置程式碼、執行測試或編輯檔案），此設定檔就是界定代理程式可以做什麼、不可以做什麼的邊界。

### 用法

- **位置：**根據預設，CLI 從 `~/.codemender/config.yaml` 讀取您的使用者層級設定。您可以設定 `CM_HOME` 環境變數，覆寫工作區與設定目錄（例如 `CM_HOME=/path/to/custom/dir`，即讀取 `/path/to/custom/dir/config.yaml`）。此外，當您在存放庫內執行 CodeMender，且該存放庫的專案根目錄包含 `.codemender/config.yaml` 檔案時，CLI 會使用方向性安全性合併規則，將該[專案範圍設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#project-configuration)疊加到您的使用者設定之上。
- **執行：**當您執行 `cm find`、`cm verify` 或 `cm fix` 等指令時，本機用戶端會讀取這些檔案，設定安全參數、套用系統略過設定，並指定要忽略哪些檔案或目錄。如要在某次執行中忽略 `.codemender/config.yaml`，請傳入 `--no-project-config` 或設定 `CM_IGNORE_PROJECT_CONFIG=true`。

### 核心預設設定

核心預設參數的意義如下：

- **`tools.confirm_commands: true`**

  - **意義：**根據預設，CodeMender 在執行 Shell 指令（`run_command`）之前，會在終端機中提示您進行 `[Y/n]` 確認。當 `cm find` 在啟用 OS 層級沙箱（`sandbox.enabled: true`）與預設網路隔離（`permissive-closed`）的情況下執行時，工作區會以唯讀方式掛載，指令確認提示會自動略過。
  - **為何這是預設值：** CodeMender 在驗證與修補期間可能會執行建置指令、測試套件或攻擊程式指令碼。在工作區可寫入或未使用沙箱時要求確認，有助於防止在本機環境中意外執行指令。
  - **略過方式：**單次執行可傳入 `-y`（或 `--yes`）；若是非互動式 CI/CD 管道，可在 `config.yaml` 中設定 `tools.confirm_commands: false`。
- **`tools.confirm_writes: true`**

  - **意義：**在 CodeMender 代理程式將檔案寫入磁碟或修改檔案（`write_to_file` 與 `search_and_replace`）之前，在終端機中提示您進行 `[Y/n]` 確認。
  - **為何這是預設值：**要求手動確認，可防止代理程式在 `cm fix` 或 `cm verify` 期間對您的原始檔案做出推測性或非預期的修改。只有在隔離、可拋棄的環境或自動化 CI/CD 管道中執行時，才將此值設為 `false`（或傳入 `-y` / `--yes`）。
- **`execution.interactive_mode: true`**

  - **意義：**在工具執行期間啟用互動式終端機提示。在沒有連接終端機的無頭 CI/CD 環境中，將此值設為 `false`（或傳入 `-y` / `--yes`）。
- **`execution.duration: ""`**

  - **意義：**設定每次指令呼叫的最長實際執行時間預設值（例如 `"15m"` 或 `"1h"`），適用於 `cm find`、`cm verify`、`cm fix` 與 `cm session resume`。留空或設為 `"0"` 表示不限制時間。您可以使用 `CM_DURATION` 環境變數或 `--duration`（或 `--timeout`）旗標覆寫此設定。當指令在時間上限停下時，它會儲存所有已完成的結果；若 `cm find --diff` 掃描符合 `--fail-on`，則以狀態 `1` 結束，否則以狀態 `50` 結束。
- **`execution.stall_detection: false`**

  - **意義：**設為 `true` 時（或 `CM_STALL_DETECTION=on` 時），會停止在連續多個工具回合中都沒有進展的代理程式工作階段。單一工作階段指令（單次的 `cm find --quick`、`cm verify`、`cm fix` 與 `cm session resume`）會以狀態 `50` 結束；在多工作階段的 `--deep`、`--diff` 與 `--parallel` 掃描中，停滯的工作階段會記錄為失敗，掃描則繼續進行。
- **`scan.extensions.include: [".py", ".java", ".go", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".inl", ".ipp", ".cs", ".rs", ".kt", ".kts", ".rb", ".php", ".sol", ".tf", ".hcl"]`**

  - **意義：**定義您授權 CodeMender 在掃描工作區時擷取與分析的副檔名明確清單。CodeMender 會自動略過存放庫中副檔名不在此清單內的任何檔案。
  - **為何這是預設值：**此清單預設涵蓋主要程式語言，以最大化掃描效率，避免代理程式在不相關的文字檔案、建置產出物或二進位檔案上浪費時間與 tokens。不過，由於現代應用程式常將弱點嵌入部署設定或自動化工具中，您可以在 `config.yaml` 中手動擴充此預設清單，納入設定檔、指令碼格式與 IaC 檔案（例如 Shell 指令碼、XML、YAML、properties 與 JSON 檔案），讓 CodeMender 不會默默忽略它們。
- **`scan.exclude_dirs: ["node_modules", "vendor", "dist", "/target", "/obj", "/build", ".gradle"]`**

  - **意義：**CodeMender 在工作區掃描與程式碼分析期間會略過這些目錄。以 `/` 開頭的項目（例如 `/target`、`/obj` 與 `/build`）只在掃描根目錄比對，因此名稱相同的巢狀原始碼套件不會被略過。
  - **為何這是預設值：**大型相依性或建置資料夾會帶來龐大的延遲與 token 成本。預設排除這些資料夾，可確保高效能與快速回應。您可以在 `config.yaml` 中自訂此清單，依專案結構納入或排除特定目錄。
- **`project_paths: []`**

  - **意義：**CodeMender 在工具執行期間可以存取（讀取／寫入）的目錄路徑清單。
  - **為何這是預設值：**根據預設，此清單為空，將代理程式限制在所屬專案根目錄（或掃描目標目錄）內。如果您的建置或測試流程需要存取專案根目錄之外的檔案，請將那些路徑加到這裡，或單次執行時傳入 `--allow-all-paths`。寫入 `.git`、`.hg` 與 `.codemender` 一律遭到封鎖。
  - **產出物目錄：**代理程式也可以寫入每個工作階段的產出物目錄（`~/.codemender/artifacts/<session_id>/`，或 `$CM_HOME` 底下的對應路徑）。
  - **暫存檔案：**啟用沙箱時，主機的 `/tmp` 目錄一律遭到封鎖，即使您將 `/tmp` 加入 `project_paths` 也是如此。遵循 `TMPDIR` 的工具會改用產出物目錄內的暫存目錄。
- **`sandbox`**：

  - **意義：**程序層級沙箱環境的設定區塊。
  - **子參數：**
    - **`enabled: true`**：（布林值）啟用或停用沙箱。設為 `true`（預設）時，代理程式會在本機沙箱內執行工具。設為 `false`（或傳入 `--sandbox=false`）時，代理程式會直接在主機系統上執行工具，不進行 OS 層級隔離。
    - **`mounts`**：（物件）
      - **`target_dir: "."`**：（字串）要掛載為沙箱內作用中工作區的目錄。CLI 會以工作區根目錄為基準解析相對路徑。
    - **`network`**：（物件）
      - **`profile: "permissive-closed"`**：（字串）沙箱內的對外網路存取設定檔。目前尚不支援針對特定網域或 URL 模式的細緻允許清單。支援的設定檔：
        - `permissive-closed`（預設）：完全的網路隔離；沙箱會封鎖所有對外連線。
        - `permissive-open`：允許完整的對外網路存取。
- **`security`**：

  - **意義：**安全性政策的設定區塊。
  - **子參數：**
    - **`protected_files: []`**：（字串清單）主機系統上您想在沙箱內以**唯讀**方式掛載、加以保護避免修改的其他檔案或目錄。支援路徑展開（`~`）與萬用字元（`*`）。即使 `protected_files` 為空，沙箱仍一律將 `.git/hooks`、`.git/config`、`.hg/hgrc` 與 `.codemender` 保護為唯讀，並排除常見的憑證目錄（`~/.ssh`、`~/.gnupg`、`~/.aws`、`~/.config/gcloud`、`~/.config/gh`、`~/.kube`、`~/.docker`）。
- **Model**：`config.yaml` 不設定模型。如要選擇模型，請將
  `--model` 傳入 `cm find`、`cm verify` 或 `cm fix`。支援的模型與預設模型請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender#specifying-the-model)。

- **`vcs: { type: "git" }`**

  - **意義：**透過 `vcs` 鍵定義專案使用的版本控制系統類型。若未設定，工具會嘗試自動辨識 Git 或 Mercurial 存放庫。若將 `vcs` 設為 `none`，CLI 會輸出警告，但仍在沒有 VCS 功能的情況下繼續執行。CodeMender 依賴此設定管理推測性的安全性修復、追蹤程式碼集修改，並與您的本機存放庫整合。
  - **為何這是預設值：**CodeMender 支援 Git、Mercurial 或自訂 VCS 設定。Git 是版本控制追蹤的業界標準，因此設為預設值，可確保順暢的差異整合與回滾安全性。
- **`build: { command: "make build && make test" }`**

  - **意義：**定義 CodeMender 用來編譯與建置專案，以及執行單元測試與迴歸測試的確切 Shell 指令。
  - **為何這是預設值：**設定建置與測試指令對驗證工作流程至關重要。它讓 CodeMender 能在隔離的沙箱環境中編譯您的專案並執行既有的測試套件，驗證所產生的安全性修補程式能成功緩解弱點，且不破壞既有的應用程式邏輯。

### 確認提示

CodeMender 在執行 Shell 指令
（`tools.confirm_commands`）之前，以及寫入檔案（`tools.confirm_writes`）之前，都會要求確認。
這兩項設定彼此獨立，預設皆為 `true`。下列設定可依優先順序關閉這些提示：

1. **`-y` 或 `--yes`**：核准單次執行的所有指令與檔案寫入提示，不受 `config.yaml` 設定的影響。
2. `config.yaml` 中的 **`execution.interactive_mode: false`**：關閉每次執行的指令與檔案寫入提示。
3. `config.yaml` 中的 **`tools.confirm_commands: false`** 或 **`tools.confirm_writes: false`**：各自獨立地關閉每次執行的指令提示或檔案寫入提示。

如果這些設定都不適用，且沒有人能回答提示（例如在沒有終端機的 CI/CD 工作中），CodeMender 就不會執行
該指令或寫入該檔案。

> [!CAUTION]
> **警告：** 關閉確認提示後，CodeMender 會在無人預先審查的情況下執行指令並變更檔案。代理程式的行動來自 AI 模型，可能出錯；代理程式讀取的程式碼中不受信任的文字（例如隱藏在註解或檔案中的指令）也可能操縱這些行動。最壞的情況如下：
>
> - **在沙箱內**，代理程式可以刪除、覆寫或損毀工作區中的檔案，包括原始碼和未提交的變更。
> - **沒有沙箱時**，代理程式的指令會以您帳戶的存取權執行。它們可以刪除或變更工作區外的檔案、執行破壞性指令，並使用您的憑證，例如修改或刪除雲端資源。
> - **具備網路存取權時**（沙箱已關閉，或使用 `permissive-open` 網路設定檔），代理程式可以將原始碼或其他資料傳送至外部目的地。
>
> 只有在隔離、可拋棄的環境中才應關閉確認提示，並使用最低權限憑證、盡可能保持沙箱開啟，且在合併之前審查每一項變更。

除了這些提示之外，CLI 也會警告您代理程式可以在您的系統上修改檔案
並執行指令，並要求您確認該警告。`-y`
不會略過此警告。如要略過，請傳入 `--bypass-warning`。在
沒有 `--bypass-warning` 的非互動式環境中，`cm` 會以
`warning not acknowledged` 失敗。`cm find` 在沙箱啟用且使用預設 `permissive-closed` 網路設定檔時，會略過此警告。

### CodeMender 如何尋找您的專案根目錄

CodeMender 從目標路徑（或目前目錄）開始，向上尋找至您的主目錄。它會使用下列清單中的第一個相符項目：

1. 最近一個包含 `.git`、`.hg`、`.svn`、`MODULE.bazel`、`WORKSPACE.bazel` 或 `WORKSPACE` 的目錄。
2. 如果沒有這類標記，則為包含建置檔案（例如 `go.mod`、`package.json`、`pom.xml`、`Makefile` 或 `.gitignore`）的最高層目錄。
3. 如果兩者皆不存在，則為最近一個包含 `.cm_project`、`.codemender/config.yaml` 或 `.codemender/command_policy.yaml` 的目錄。
4. 如果皆無相符項目，則為目標目錄。

如果 `~/.codemender/config.yaml` 中 `project_paths` 的某個路徑包含目標，CodeMender 會改用該路徑。

在 Git 或 Mercurial 存放庫中，專案根目錄一定是存放庫根目錄。

### 專案範圍設定（`.codemender/config.yaml`）

如要在團隊間共用存放庫專屬的掃描規則、建置指令與更嚴格的安全性設定，而不覆寫每位開發人員的 `~/.codemender/config.yaml` 檔案，您可以將 `.codemender/config.yaml` 檔案簽入存放庫根目錄。

在所屬的[專案根目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#project-root)產生一份入門用的 `.codemender/config.yaml` 範本：

```bash
cm init --project
```

當您執行 `cm find`、`cm verify`、`cm fix`、`cm build`、`cm session resume`、`cm report` 或 `cm vcs` 子指令時，CodeMender 會解析[專案根目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#project-root)。如果該專案根目錄包含 `.codemender/config.yaml`，CodeMender 會在套用環境變數與 CLI 旗標之前，將其疊加到您的 `~/.codemender/config.yaml` 檔案之上。

由於 `.codemender/config.yaml` 位於已複製的存放庫內，CodeMender 會強制執行方向性合併規則，讓存放庫設定檔可以收緊安全性邊界或自訂掃描範圍，但無法弱化您的本機沙箱或確認設定。下表說明 CodeMender 如何將專案 `.codemender/config.yaml` 檔案中的每個欄位，與您的使用者 `~/.codemender/config.yaml` 檔案合併：

| 合併規則 | 設定欄位 | 行為 |
|---|---|---|
| **取代（`replace`）** | `output.format`、`output.plain`、`vcs.type`、`tools.cleanup_candidate_branches`、`scan.incremental` | 當專案值已設定時，以專案值取代使用者設定值。`vcs.type` 僅允許 `"git"` 或 `"mercurial"`（`"custom"` 會被封鎖並顯示警告，其他未知的 `output.format` 或 `vcs.type` 值則會讓指令失敗）。 |
| **預設值（`default`）** | `team_id` | 僅在 `~/.codemender/config.yaml`、環境變數或 CLI 旗標中未明確設定 `team_id` 時，才套用專案值。無效的 `team_id` 會讓指令失敗。 |
| **加法聯集（`union`）** | `scan.extensions.include`、`scan.extensions.exclude`、`scan.exclude_dirs`、`security.protected_files` | 將 `.codemender/config.yaml` 中不重複的項目附加到使用者清單。敏感的密鑰副檔名（`.env`、`.pem`、`.key`、`.p12`、`.pfx`、`.crt` 與 `.credentials`）不得出現在 `scan.extensions.include` 中。`security.protected_files` 僅接受專案根目錄內的相對路徑；其他項目會被忽略並顯示警告。 |
| **收緊布林值（`tighten_bool`）** | `tools.confirm_commands`、`tools.confirm_writes`、`execution.interactive_mode`、`execution.stall_detection`、`sandbox.enabled`、`sandbox.read_only_workspace`、`scan.include_hidden` | 允許專案檔案將安全性設定開啟（`true`），但若設為 `false`，則會封鎖並記錄警告。`scan.include_hidden` 只能設為 `false`（若全域已停用隱藏檔案掃描，則無法啟用）。專案收緊會設定組態預設值；您的 CLI 旗標與環境變數（例如 `--yes` 與 `CM_STALL_DETECTION`）仍優先於其上。 |
| **收緊上限（`tighten_max`）** | `execution.duration`、`scan.max_file_size_kb` | 在使用者值未設定或為 `0` 時設定上限，或降低現有的使用者上限（取 `min(user, project)`）。高於正數使用者上限的值會被忽略並顯示警告。超出範圍的值（`execution.duration` `<= 0` 或 `> 24h`，或 `scan.max_file_size_kb` `<= 0`）會讓指令失敗。您的 `--duration` 旗標與 `CM_DURATION` 環境變數仍會覆寫 `execution.duration`。 |
| **互動式同意（`consent`）** | `build.command` | 在主機 OS 上執行未經沙箱隔離的專案提供 `build.command` 之前，要求確認。停用沙箱時，CodeMender 會在互動式終端機中提示確認（`--yes` 與 `--force` 不會略過此提示），而當 `execution.interactive_mode` 為 `false` 時則拒絕執行。含有控制字元或換行字元的指令會被拒絕。 |
| **封鎖（`block`）** | `vcs.commands`、`server.endpoint`、`location`、`kms_key`、`project_paths`、`sandbox.mounts.target_dir`、`sandbox.network.profile` | 忽略 `.codemender/config.yaml` 中的這些欄位（以及任何未知鍵），並在 `stderr` 上記錄警告。存放庫檔案無法為 VCS 操作提供任意 Shell 指令、重新導向端點、掛載主機路徑，或變更沙箱網路隔離。 |

如要檢查哪些專案覆寫正在生效，以及 `.codemender/config.yaml` 中是否有欄位遭到封鎖，請執行 `cm init --verify`：

```bash
cm init --verify
```

當您在專案內執行 `cm support-bundle` 時，它還會收集 `.codemender/config.yaml`、`.codemender/command_policy.yaml` 與 `project/overrides.json` 經遮罩處理的副本。

如要讓單次指令呼叫忽略 `.codemender/config.yaml`，請傳入 `--no-project-config` 或設定 `CM_IGNORE_PROJECT_CONFIG=true` 環境變數：

```bash
cm --no-project-config find .
```
### 指令政策（`command_policy.yaml`）

除了 OS 層級沙箱之外，您還可以在 `~/.codemender/command_policy.yaml`（全域）與位於[專案根目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#project-root)的 `<project>/.codemender/command_policy.yaml` 中定義指令拒絕清單。兩個檔案都存在時，CodeMender 會合併它們的規則。

首次執行時，CodeMender 會在 `~/.codemender/command_policy.yaml` 建立一份附註解的範本。您可以在兩個鍵底下取消註解或新增規則：

- **`block`**：要在所有 Shell 管道、子 Shell 與指令替換中封鎖的執行檔名稱清單（例如 `curl`、`wget`、`ssh`、`sudo`、`rm`）。
- **`block_patterns`**：針對每個指令片段比對的規則運算式清單（例如 `'\bgit\s+(push|commit|rebase|reset\s+--hard|clean)\b'`）。

如要為單次指令呼叫略過 `command_policy.yaml` 的強制執行，請傳入 `--allow-all-commands` 旗標。

- **`output: { plain: false }`**
  - **意義：**控制 CodeMender CLI 是否在 CLI 輸出與格式化報告中，將表情符號、Unicode 符號與終端機色彩換成 ASCII 文字。
  - **為何這是預設值：**豐富的終端機樣式與狀態圖示，讓互動式掃描與匯出的報告更容易瀏覽。若是 CI/CD 記錄、螢幕閱讀器或極簡終端機，請將 `plain` 設為 `true`。優先順序規則與旗標覆寫請參閱[設定純文字輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#plain-text-output)。

> [!NOTE]
> **摘要：** 請將 `config.yaml` 和 `command_policy.yaml` 視為您的代理程式政策文件。在本機開發時，請保持內建沙箱啟用（`sandbox.enabled: true` 或 `--sandbox` 旗標），並保持 `tools.confirm_commands: true` 和 `tools.confirm_writes: true`，以保護您的環境。只有在隔離的拋棄式虛擬機器或 CI/CD 管線中執行時，才停用這些保護措施。

## 執行沙箱

為了保護您的工作站，避免非預期的檔案修改或意料之外的工具副作用，CodeMender CLI 根據預設會在 OS 層級沙箱內執行。您可以透過[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#sandbox-configuration)永久停用沙箱，或使用 CLI 旗標逐指令略過。

Google 提供 CodeMender 沙箱作為建議的安全功能。在沙箱環境之外執行 CodeMender 的風險由客戶自行承擔，依據
[Service Specific Terms](https://cloud.google.com/terms/service-terms) 第 20(j) 節。

雖然此沙箱在您的工作站上提供了一層初步防禦，但它提供的安全保護比在完全隔離的虛擬機器（VM）中執行代理程式來得弱：

- **Linux**：使用核心命名空間（`CLONE_NEWNS`、`CLONE_NEWUSER` 等）與 `seccomp` 篩選器，隔離掛載點並限制系統呼叫。
- **macOS**：使用內建的 `sandbox-exec`（Seatbelt）機制。
- **Windows（實驗性）**：使用 `AppContainer` 隔離與存取控制清單（ACL）。Windows 上的沙箱功能為實驗性質，可能需要管理員權限，或與某些系統設定不相容。

### 沙箱行為

沙箱作用時：

1. **檔案系統隔離**：代理程式只能存取允許目錄內的檔案。在 `cm find` 期間，工作區與允許的根目錄會以**唯讀**方式掛載，因此指令只能寫入每個工作階段的產出物目錄。在所有指令（包括 `cm verify` 與 `cm fix`）中，`.git/hooks`、`.git/config`、`.hg/hgrc` 與 `.codemender` 都會以唯讀方式掛載，讓沙箱內的指令無法安裝 Git 或 Mercurial 鉤子，也無法修改 CodeMender 設定。
2. **網路隔離**：沙箱根據預設會封鎖對外網路存取（`sandbox.network.profile: "permissive-closed"`）。這可防止代理程式（或它呼叫的建置工具）建立非預期的外部連線，或將資料傳送到工作區之外。
3. **憑證與密鑰隔離**：沙箱會排除常見的主機憑證目錄（`~/.ssh`、`~/.gnupg`、`~/.aws`、`~/.config/gcloud`、`~/.config/gh`、`~/.kube`、`~/.docker` 等），並在執行指令之前，移除符合密鑰模式（`*_TOKEN`、`*_SECRET`、`*_KEY`、`*_PASSWORD`、`*_CREDENTIALS` 與類似後綴）的環境變數。

### 建置與驗證期間的網路存取

由於沙箱根據預設會啟用網路隔離（`sandbox.network.profile` 預設為 `permissive-closed`），代理程式在工具執行期間**無法存取網際網路**。

這對需要在建置或驗證步驟中擷取外部相依性的專案帶來限制（例如將 `npm install`、`pip install` 或 `go get` 作為 `build.command` 的一部分執行）。如果您的建置流程嘗試存取外部 Web 服務，將會失敗。

#### 處理網路相依性

如果您的專案在建置或測試時需要網路存取，您有下列選項：

- **預先擷取相依性**：在執行 `cm` 指令之前，先在主機系統上安裝所有必要的相依性，讓建置指令不需要網路存取。
- **在沙箱中啟用網路存取**：變更 `config.yaml` 中的網路設定檔，允許對外連線：

  ```yaml
  sandbox:
    network:
      profile: "permissive-open"
  ```

  > [!NOTE]
  > **注意：** 目前尚不支援針對特定網域或 URL 模式的精細允許清單（例如僅允許 `npmjs.org`）；`permissive-open` 會授予沙箱完整的對外存取權。

- **停用單次執行的沙箱**：以 `--sandbox=false` 旗標執行指令，停用該次執行的 OS 層級沙箱（包括網路隔離）。

### 沙箱設定

您可以使用下列選項設定與控制沙箱及安全邊界：

- **永久設定（`config.yaml` 與 `command_policy.yaml`）**：在 `config.yaml` 與 `command_policy.yaml` 中自訂沙箱行為、檔案系統掛載、網路存取與指令拒絕清單。詳情請參閱[設定參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configuration-file) 與[指令政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#command-policy)。
- **控制 OS 層級沙箱（`--sandbox`）**：將 `--sandbox=true` 或 `--sandbox=false` 傳入 `cm find`、`cm verify`、`cm fix` 或 `cm session resume`，明確啟用或停用單次執行的 OS 層級沙箱。
- **略過路徑邊界（`--allow-all-paths`）**：停用單次執行的工作區路徑邊界檢查，讓代理程式工具可以存取專案根目錄與已設定的 `project_paths` 之外的路徑（與 `--sandbox=false` 併用，可存取未掛載至沙箱內的主機路徑）。
- **略過指令政策（`--allow-all-commands`）**：停用單次執行的 `command_policy.yaml` 封鎖清單強制執行。

### 選擇隔離層級

您可以依安全性需求與開發環境，為執行 CodeMender CLI 選擇適當的隔離層級。

| 方法 | 說明 | 優點 | 缺點 |
|---|---|---|---|
| **內建沙箱**（OS 層級） | 根據預設啟用；您可以在 `config.yaml` 檔案中停用，或使用 CLI 旗標略過。使用內建 OS 功能（命名空間/seccomp、`sandbox-exec`、`AppContainer`（實驗性））隔離執行。 | **輕量**；零啟動額外負擔；可直接存取本機工作區工具，並有細緻的控制。建議用於日常本機開發。 | 安全性依賴 OS 核心功能；隔離程度不如完整的 VM；Windows 支援為實驗性質，可能需要管理員權限，或與某些設定不相容。 |
| **容器** | 在容器（例如 Docker）中執行代理程式。 | 隔離良好；環境標準化。 | 需要容器執行階段；可能較吃資源；無法直接與本機上的工具互動。 |
| **完整 VM** | 在專用 VM 中執行代理程式。 | 安全性最高；完全隔離。 | 資源額外負擔高；啟動緩慢；無法直接與本機上的工具互動。 |

## 設定純文字輸出

根據預設，CodeMender CLI 會在互動式輸出與格式化報告中使用表情符號、Unicode 符號與終端機色彩。如要在 CI/CD 記錄、螢幕閱讀器或極簡終端機中使用僅 ASCII 的輸出，請啟用純文字模式。CodeMender CLI 會依下列優先順序（由高至低）檢查這些設定：

1. 將 `--plain` 旗標傳入任何 `cm` 指令，套用到單次執行，或傳入
   `--plain=false` 覆寫環境與設定：

   ```bash
   cm --plain find .
   ```
2. 將 `CM_PLAIN` 環境變數設為 `true` 或 `1`，在所有指令中啟用純文字
   輸出，或設為 `false` 或 `0` 將其關閉：

   ```bash
   export CM_PLAIN=true
   ```
3. 在您的 `~/.codemender/config.yaml` 檔案中，將 `output.plain` 設為 `true`：

   ```yaml
   output:
     plain: true
   ```
4. 在 `TERM=dumb` 的終端機中執行互動式工作階段，即會
   自動啟用純文字輸出。

純文字模式會將狀態表情符號換成 ASCII 標籤，例如 `[OK]`、`[INFO]`、
`[WARN]`、`[ERROR]`、`[PASS]` 與 `[FAIL]`。CodeMender 也會關閉動畫
旋轉圖示與就地行重寫，並以 ASCII 呈現表格邊框。在 `cm
report` 中，純文字模式會從 `table`、`md` 與 `html`
格式移除 UI 表情符號，但不改變 `json` 或 `sarif` 輸出與程式碼差異。

重新導向的檔案與非互動式 CI/CD 串流根據預設會將 `plain` 保持為 `false`，讓匯出的 Markdown 與 HTML 報告保留狀態圖示。如要
在 CI/CD 記錄中移除表情符號與 Unicode 符號，請設定 `CM_PLAIN=true`、傳入
`--plain`，或設定 `output.plain: true`。非互動式串流上會自動省略終端機色彩跳脫序列，當您設定 `NO_COLOR`
環境變數時亦然。

## 遙測

為了協助我們監控並改善產品健康狀態，CLI 會將使用遙測資料傳送至
Google：指令開始時傳送一個事件、結束時傳送一個事件，以及它回報的每個錯誤各傳送一個事件。當 CLI 能判斷時，事件會標示
執行 CLI 的 Google 帳號或服務帳號，以及它使用的 Google Cloud 專案。

遙測事件可能包含下列內容：

- 您的 Google 帳號 ID 或服務帳號 ID、Google Cloud 專案 ID，以及團隊 ID（如果您有設定的話）。
- 每個指令的隨機 ID、指令名稱、伺服器工作階段 ID、所選模型與 CLI 版本。
- 作業系統系列、平台與版本。
- 沙箱是否開啟，以及 `-y`（`--yes`）是否設為略過[確認提示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#confirmation-prompts)。
- 結束時：持續時間、結束代碼與結果；token 數量；掃描的行數、檔案數與位元組數，以及偵測到的語言；以及依嚴重程度統計的發現結果數量，或驗證或修復的結果。
- 發生錯誤時：錯誤類別與原因，以及 CLI 自身程式碼的堆疊追蹤。

遙測不包含原始碼、檔案內容、檔案路徑、提示詞、
發現結果、修補程式或錯誤訊息文字。CLI 會將遙測傳送至全域
Google 端點。遙測屬於服務資料，如
[Google Cloud 隱私權聲明](https://cloud.google.com/terms/cloud-privacy-notice) 所述。

根據預設，遙測為啟用狀態。如果您想停用遙測，請將 `CM_TELEMETRY_OPT_OUT` 環境變數設為 `1` 或 `true`。

## 更新 CLI

CodeMender 內建更新機制，協助讓您的 CLI 保持在最新版本。

### 自動更新檢查

根據預設，CodeMender CLI 會在您執行指令時，於背景自動檢查更新：

- **節流**：為了將額外負擔降至最低，自動檢查最多每 24 小時執行一次。
- **需要互動式終端機（TTY）**：CLI 只會在互動式終端機中執行時檢查更新並提示您。在非互動式環境（例如 CI/CD 管道或指令碼）中，檢查會被略過，並最多每天一次將警告記錄至 `stderr`。
- **提示**：如果有新版本可用，您會在 `stderr` 上收到提示：`none
  🆕 A new CodeMender release is available: 1.1.0
  Update now? (y/N):` 如果您選擇是（`y` 或 `yes`），CodeMender 會下載更新、換掉執行檔並結束。您必須再次執行指令，才能以新版本執行它。如果您選擇否，更新會被略過，您的原始指令會繼續執行。
- **離線容忍**：如果您處於離線狀態，或無法連通版本存放庫，檢查會無聲失敗，CodeMender 會繼續執行您的指令。
- **略過**：您可以將 `--yes` 或 `-y` 旗標傳入任何指令，略過自動更新檢查。

### 手動更新（`cm update`）

您可以執行 `update` 指令，強制 CodeMender 立即檢查並套用更新：

```bash
cm update
```

`cm update` 指令會：

- 忽略 24 小時節流。
- 立即下載並套用更新，不進行提示（非互動式）。
- 不需要互動式終端機（可安全用於指令碼與設定管理）。

如果 CLI 安裝在需要提升權限的系統目錄中，請以 `sudo` 執行更新：

```bash
sudo cm update
```
