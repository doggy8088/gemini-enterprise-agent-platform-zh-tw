---
title: "與 CI/CD 整合"
original_title: "Integrate with CI/CD"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd"
lastmod: "2026-12-04T00:47:20+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is subject to the "Pre-GA Offerings Terms" in the
> General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features are available "as is" and might have limited
> support. For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> Pre-GA products are in various stages of internal testing and review. As such,
> customers should closely supervise the use of CodeMender, and not use CodeMender
> in situations where serious errors cannot be corrected. This product is made
> available to Customers solely for limited testing and evaluation, and may not be
> used for commercial or production purposes.
>
>
> You may only use CodeMender to analyze (i) source code that you own or are authorized to use or (ii) open source code distributed under an OSI-approved license. You must use this offering solely for legitimate security defense purposes (and not for unauthorized testing, exploitation, or cyberattacks) in compliance with the
> [Google Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)
> and the [Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy). When using CodeMender built with a
> Google Cyber Model or Google Frontier Cyber Model, or a Google Frontier Model,
> your access to and use of those models is also governed by Sections 31 and 34 of
> the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> respectively.
>
>
> When disabling human confirmation of write and tool execution actions (as
> described in the
> [configuration file parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configuration-file)), Customer is responsible for such
> modification under Section 20(j) ("Modifying, Disregarding, or Disabling Safety
> Filters") of the Service Specific Terms. The customer agrees not to
> automatically bypass or circumvent other responses requiring human
> confirmation.

<br />

CodeMender 可以在您的持續整合與持續交付（CI/CD）管道中掃描每一個提取要求。當 CodeMender 在提取要求變更的程式碼中發現嚴重程度為 `CRITICAL` 或 `HIGH` 的弱點時，檢查會失敗。提取要求未變更的程式碼中的發現結果會出現在報告中，但不會讓檢查失敗。

本文件說明如何進行下列事項：

- 使用 [GitHub
  Actions](https://docs.github.com/en/actions) 掃描提取要求，並讓 CodeMender 開啟包含修復程式的提取要求。
- 使用 GitHub Actions 匯入並補救 Wiz 發現結果，透過具決定性的 `finding_id` 相互關聯、建置與測試驗證，以及可感知分類結果的提取要求。
- 使用 Cloud Build 掃描提取要求。
- 使用 Git pre-commit 鉤子，在每次提交前掃描您的變更。
- 從 Cloud Run 工作與 Cloud Build 步驟，將結構化的 token 與工作階段遙測資料匯出至 Cloud Logging。

## 提取要求掃描的運作方式

如要掃描提取要求，請以 `--diff` 旗標與提取要求的基礎分支執行 `cm find`：

```bash
cm find . --diff=origin/main
```

針對此指令，CodeMender 會執行下列事項：

1. 將提取要求分支與基礎分支比較，掃描已修改的原始檔案，以及直接相依於它們的檔案，例如呼叫者與匯入者。
2. 區分提取要求引入或暴露的新弱點與既有的發現結果，後者會標示為 `[LEGACY /
   UNTOUCHED]`。您的 CI 檢查只會因提取要求造成的弱點而封鎖。
3. 當提取要求造成的發現結果符合 `--fail-on` 中的嚴重程度時，以狀態 1 結束。預設值為 `CRITICAL,HIGH`。如果掃描本身失敗，`cm find` 會以不同的狀態結束。詳情請參閱[結束狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#exit-status)。

如需 `--diff` 與其他掃描模式比較的詳細資訊，請參閱
[CodeMender 尋找模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/find-modes)。

## 事前準備

CodeMender 在公開預覽階段僅開放給有限的客戶群。
請聯絡您的業務團隊取得存取權。

<br />

請確認您的 CodeMender CLI 版本支援提取要求掃描。本文件中的管道每次執行時都會下載最新的穩定版本。如要檢查本機安裝，請執行 `cm find --help` 並尋找
`--diff` 旗標。如要更新 CLI，請執行 `cm update`。詳情請參閱
[安裝並設定 CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment)。

### 所需角色


如要取得為 CodeMender 設定 CI/CD 整合所需的權限，

請要求您的管理員在您的專案上授予您
下列 IAM 角色：

- [Service Account Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountAdmin)（`roles/iam.serviceAccountAdmin`）
- [Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin)（`roles/resourcemanager.projectIamAdmin`）
- 為 GitHub Actions 設定 Workload Identity Federation：[Workload Identity Pool Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.workloadIdentityPoolAdmin)（`roles/iam.workloadIdentityPoolAdmin`）
- 建立 Cloud Build 觸發條件：
  - [Cloud Build Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudbuild.md.txt#cloudbuild.builds.editor)（`roles/cloudbuild.builds.editor`）
  - [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser)（`roles/iam.serviceAccountUser`）
- 在本機執行 Git pre-commit 鉤子：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）


如需授予角色的詳細資訊，請參閱 [管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您可能也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。


如要確保 CI/CD 服務帳號具備在 CI/CD 管道中執行 CodeMender 所需的權限，

請要求您的管理員將下列 IAM 角色授予 CI/CD 服務帳號：

**重要：** 您必須將這些角色授予 CI/CD 服務帳號，*而不是*您的使用者帳號。若未將角色授予正確的主體，可能會導致權限錯誤。

- 在您的專案上授予 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- 寫入 Cloud Build 建置記錄：[Logs Writer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.logWriter)（`roles/logging.logWriter`），在您的專案上授予
- 在 Cloud Storage 值區中儲存 SARIF 報告：[Storage Object User](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectUser)（`roles/storage.objectUser`），在該值區上授予


如需授予角色的詳細資訊，請參閱 [管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您的管理員可能也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，將所需權限授予 CI/CD 服務帳號。

## 安全性考量

當您在 [GitHub Actions 工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#github-actions)、
[Cloud Build 觸發條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#cloud-build) 或 [Git pre-commit
鉤子](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#pre-commit-hook) 中執行 CodeMender 時，CodeMender 會在不要求確認的情況下執行。設定這些整合之前，請考量下列事項：

- **Confirmation prompts**：`--yes` 旗標會關閉要求您確認代理程式指令與檔案寫入的提示。當設定 `--sandbox=false` 時（或以 `--yes` 執行 `cm fix` 或 `cm verify` 時），`--bypass-warning` 旗標會略過代理程式可以在您的系統上修改檔案並執行指令的警告。當 `cm find` 以預設啟用的 OS 層級沙箱與預設網路隔離（`permissive-closed`）執行時，工作區會以唯讀方式掛載，`cm find` 會自動略過指令確認提示與警告。使用這些旗標之前，請先閱讀本文件開頭的 Preview 條款，包括停用人為確認的相關條款。
- **Sandbox and policy boundaries**：CI 管道會以 `--sandbox=false` 關閉 CodeMender 沙箱。代理程式執行的指令（例如修復發現結果時的建置與測試）擁有與該工作相同的存取權，包括其 Google Cloud 憑證與網路存取權。Linux 沙箱使用使用者命名空間，某些 CI 環境（例如無特殊權限的容器）並不支援。即使設定了 `--sandbox=false`，CodeMender 仍會強制執行工作區路徑邊界與 `command_policy.yaml` 封鎖清單，除非您明確傳入 `--allow-all-paths` 或 `--allow-all-commands`。只在隔離、可拋棄的環境中關閉沙箱。如果您的 CI 環境支援沙箱，請移除 `--sandbox=false`。
- **Runners**：在 GitHub 託管的執行器上執行 GitHub Actions 工作流程，例如 `ubuntu-24.04`，這類執行器會在新的虛擬機器中執行每個工作。不要使用會在多個工作之間重複使用的自我託管執行器。
- **Untrusted code**：提取要求中的程式碼可能包含試圖引導代理程式的文字。GitHub Actions 工作流程只掃描來自同一個存放庫內分支的提取要求，而這類分支只有具備寫入權限的使用者能建立。對於 Cloud Build，請使用留言控制，讓存放庫擁有者或協作者必須先核准來自其他貢獻者的提取要求建置。
- **Access**：只為每個服務帳號授予其管道所需的
  [Identity and Access Management (IAM) 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#required-roles)。
- **Worst case**：關於代理程式在未經確認即執行時可能發生的情況，請參閱 [Confirmation
  prompts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#confirmation-prompts)。

## 使用 GitHub Actions 掃描提取要求

本節的工作流程會掃描 GitHub.com 上存放庫中的每個提取要求。當 CodeMender 在提取要求的變更中發現嚴重程度為 `CRITICAL` 或 `HIGH`
的弱點時，工作流程會執行下列事項：

- 讓 **CodeMender scan** 檢查失敗。
- 針對每個發現結果執行 `cm fix`，並將修復程式以提取要求的形式開啟到該提取要求的分支。

工作流程也會將發現結果上傳至 GitHub 程式碼掃描。

### 設定 Workload Identity Federation

工作流程使用 [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation.md.txt) 向 Google Cloud 驗證身分，因此您不需要在 GitHub 中儲存
服務帳號金鑰。請使用
Google Cloud CLI 執行下列指令：

1. 為您的專案與存放庫設定 Shell 變數：

   ```bash
   PROJECT_ID="PROJECT_ID"
   GITHUB_ORG="GITHUB_ORG"
   REPO="GITHUB_ORG/REPOSITORY"
   ```

   替換下列項目：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `GITHUB_ORG`：您的 GitHub 組織名稱，或個人帳號中存放庫的 GitHub 使用者名稱。
   - `REPOSITORY`：您的 GitHub 存放庫名稱。
2. 啟用 Workload Identity Federation 使用的 API：

   ```bash
   gcloud services enable iam.googleapis.com \
       cloudresourcemanager.googleapis.com iamcredentials.googleapis.com \
       sts.googleapis.com --project="${PROJECT_ID}"
   ```
3. 為工作流程建立服務帳號，並授予它 Agent Platform User
   IAM 角色（`roles/aiplatform.user`）：

   ```bash
   gcloud iam service-accounts create codemender-ci \
       --project="${PROJECT_ID}" \
       --display-name="CodeMender CI"

   gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
       --member="serviceAccount:codemender-ci@${PROJECT_ID}.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
4. 建立 Workload Identity 集區。如果您已有供 GitHub
   Actions 使用的集區，請略過此步驟，並在下列步驟中使用您集區的 ID 代替 `github`。

   ```bash
   gcloud iam workload-identity-pools create github \
       --project="${PROJECT_ID}" \
       --location="global" \
       --display-name="GitHub Actions"
   ```
5. 在集區中為 GitHub 建立提供者。屬性條件只接受
   `GITHUB_ORG` 所擁有存放庫的 tokens。

   ```bash
   gcloud iam workload-identity-pools providers create-oidc codemender \
       --project="${PROJECT_ID}" \
       --location="global" \
       --workload-identity-pool="github" \
       --display-name="CodeMender" \
       --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.repository_owner=assertion.repository_owner" \
       --attribute-condition="assertion.repository_owner == '${GITHUB_ORG}'" \
       --issuer-uri="https://token.actions.githubusercontent.com"
   ```
6. 讓存放庫中的工作流程使用該服務帳號：

   ```bash
   POOL_ID=$(gcloud iam workload-identity-pools describe github \
       --project="${PROJECT_ID}" \
       --location="global" \
       --format="value(name)")

   gcloud iam service-accounts add-iam-policy-binding \
       "codemender-ci@${PROJECT_ID}.iam.gserviceaccount.com" \
       --project="${PROJECT_ID}" \
       --role="roles/iam.workloadIdentityUser" \
       --member="principalSet://iam.googleapis.com/${POOL_ID}/attribute.repository/${REPO}"
   ```
7. 取得提供者的完整名稱。您在下一節會需要它。

   ```bash
   gcloud iam workload-identity-pools providers describe codemender \
       --project="${PROJECT_ID}" \
       --location="global" \
       --workload-identity-pool="github" \
       --format="value(name)"
   ```

   輸出看起來像這樣：

   ```text
   projects/123456789/locations/global/workloadIdentityPools/github/providers/codemender
   ```

Workload Identity Federation 與 IAM 的變更最多可能需要 5
分鐘才會生效。詳情請參閱 [使用部署管道設定 Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines)。

### 新增存放庫密鑰

在您的存放庫中，前往 **Settings** \> **Secrets and variables**
\> **Actions**，並新增下列存放庫密鑰：

| 密鑰 | 值 |
|---|---|
| `GCP_PROJECT_ID` | 您的專案 ID。 |
| `GCP_WIF_PROVIDER` | 上一節中提供者的完整名稱。 |
| `GCP_WIF_SERVICE_ACCOUNT` | `codemender-ci@PROJECT_ID.iam.gserviceaccount.com`，其中 `PROJECT_ID` 是您的專案 ID。 |

詳情請參閱 [在 GitHub
Actions 中使用密鑰](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)。

### 設定存放庫設定

1. 如要讓自動修復工作開啟提取要求，請前往 **Settings** \> **Actions** \> **General**。在 **Workflow permissions** 底下，選取 **Allow GitHub Actions to create and approve pull requests**，然後按一下 **Save**。組織中的存放庫會從組織繼承此設定。如果您無法變更，請詢問組織擁有者。如果您不使用自動修復，請略過此步驟。詳情請參閱 [管理存放庫的
   GitHub Actions 設定](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#preventing-github-actions-from-creating-or-approving-pull-requests)。
2. 請確認存放庫可使用 GitHub 程式碼掃描。對於私人和內部存放庫，程式碼掃描需要 GitHub Code Security。如果無法使用程式碼掃描，請刪除掃描工作中的 **Upload results to
   code scanning** 步驟，以及 `security-events` 與 `actions` 權限。否則，上傳會失敗，掃描工作也會跟著失敗。詳情請參閱 [將 SARIF 檔案上傳至
   GitHub](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/integrate-with-existing-tools/upload-sarif-file)。

### 新增工作流程

將下列工作流程提交至您的存放庫，路徑為
`.github/workflows/codemender.yml`：

```yaml
name: CodeMender

on:
  pull_request:

permissions: {}

defaults:
  run:
    shell: bash

env:
  CM_DOWNLOAD_URL: https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-amd64.zip:download?alt=media

jobs:
  scan:
    name: CodeMender scan
    # Workflows for fork and Dependabot pull requests can't read this
    # repository's secrets, so they can't authenticate to Google Cloud.
    if: >-
      github.event.pull_request.head.repo.full_name == github.repository &&
      github.actor != 'dependabot[bot]'
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    permissions:
      contents: read
      id-token: write         # Workload Identity Federation
      security-events: write  # Upload SARIF to code scanning
      actions: read           # Upload SARIF from a private repository
    outputs:
      findings: ${{ steps.scan.outputs.findings }}
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0  # cm needs the base branch history
          persist-credentials: false

      - uses: google-github-actions/auth@v3
        with:
          project_id: ${{ secrets.GCP_PROJECT_ID }}
          workload_identity_provider: ${{ secrets.GCP_WIF_PROVIDER }}
          service_account: ${{ secrets.GCP_WIF_SERVICE_ACCOUNT }}

      - name: Install the CodeMender CLI
        run: |
          curl -fsSL -o "$RUNNER_TEMP/cm.zip" "$CM_DOWNLOAD_URL"
          unzip -q -o "$RUNNER_TEMP/cm.zip" -d "$RUNNER_TEMP/cm"
          echo "$RUNNER_TEMP/cm" >> "$GITHUB_PATH"

      - name: Scan the pull request
        id: scan
        env:
          BASE_REF: ${{ github.base_ref }}
          FAIL_ON: CRITICAL,HIGH
        run: |
          cm init
          status=0
          cm find . \
            --diff="origin/$BASE_REF" \
            --diff-workers=16 \
            --fail-on="$FAIL_ON" \
            --format=sarif \
            --output=codemender.sarif \
            --sandbox=false \
            --yes \
            --bypass-warning || status=$?

          # Save the findings that failed the scan for the autofix job. Like the
          # CI gate, skip findings labeled [LEGACY / UNTOUCHED]: they're in code
          # that the pull request didn't change. Exit status 1 means that the
          # scan found blocking findings; any other non-zero status means that
          # the scan failed, so there's nothing to fix.
          echo '[]' > "$RUNNER_TEMP/codemender-findings.json"
          if [ "$status" -eq 1 ]; then
            cm report --format=json --status=OPEN \
              | jq --arg fail_on "$FAIL_ON" '
                  ($fail_on | ascii_upcase | split(",")) as $severities
                  | [.[]
                     | select(.title | startswith("[LEGACY / UNTOUCHED]") | not)
                     | select(.severity | ascii_upcase | IN($severities[]))]' \
              > "$RUNNER_TEMP/codemender-findings.json"
          fi
          echo "findings=$(jq length "$RUNNER_TEMP/codemender-findings.json")" >> "$GITHUB_OUTPUT"
          exit "$status"

      - name: Upload results to code scanning
        if: ${{ !cancelled() && hashFiles('codemender.sarif') != '' }}
        uses: github/codeql-action/upload-sarif@v4
        with:
          sarif_file: codemender.sarif
          category: codemender

      - name: Save findings for autofix
        if: ${{ !cancelled() && steps.scan.outputs.findings > 0 }}
        uses: actions/upload-artifact@v7
        with:
          name: codemender-findings
          path: ${{ runner.temp }}/codemender-findings.json
          retention-days: 1

  autofix:
    name: CodeMender autofix
    needs: scan
    if: ${{ !cancelled() && needs.scan.outputs.findings > 0 }}
    runs-on: ubuntu-24.04
    timeout-minutes: 60
    permissions:
      contents: write        # Push the fix branch
      pull-requests: write   # Open the fix pull request
      id-token: write        # Workload Identity Federation
    steps:
      - uses: actions/checkout@v7
        with:
          ref: ${{ github.head_ref }}
          persist-credentials: false

      - uses: google-github-actions/auth@v3
        with:
          project_id: ${{ secrets.GCP_PROJECT_ID }}
          workload_identity_provider: ${{ secrets.GCP_WIF_PROVIDER }}
          service_account: ${{ secrets.GCP_WIF_SERVICE_ACCOUNT }}

      - name: Install the CodeMender CLI
        run: |
          curl -fsSL -o "$RUNNER_TEMP/cm.zip" "$CM_DOWNLOAD_URL"
          unzip -q -o "$RUNNER_TEMP/cm.zip" -d "$RUNNER_TEMP/cm"
          echo "$RUNNER_TEMP/cm" >> "$GITHUB_PATH"

      - uses: actions/download-artifact@v8
        with:
          name: codemender-findings
          path: ${{ runner.temp }}/codemender

      - name: Fix findings
        run: |
          # Keep CodeMender state and the auth action's credentials file out of
          # the commits, and out of the `git clean` that cm fix runs.
          printf '%s\n' .cm_project 'gha-creds-*.json' >> .git/info/exclude

          cm init
          # Fix in the repository root instead of each file's directory.
          printf 'project_paths:\n  - "%s"\n' "$GITHUB_WORKSPACE" \
            >> ~/.codemender/config.yaml
          cm report import -f "$RUNNER_TEMP/codemender/codemender-findings.json"

          git config user.name "github-actions[bot]"
          git config user.email \
            "41898282+github-actions[bot]@users.noreply.github.com"

          cm report --format=json --status=OPEN \
            | jq -r '.[] | [.finding_id, .title] | @tsv' \
            > "$RUNNER_TEMP/findings.tsv"
          while IFS=$'\t' read -r id title; do
            # cm fix exits 0 when it makes no edits, so also check for changes.
            if cm fix "$id" \
                 --sandbox=false --yes --bypass-warning < /dev/null &&
               ! git diff --quiet; then
              git commit -q -a -m "Fix $title" -m "CodeMender finding $id"
            else
              echo "::warning::CodeMender didn't fix \"$title\" ($id)."
            fi
            # Discard files the fix agent created, such as test output.
            git reset -q --hard
            git clean -q -fd
          done < "$RUNNER_TEMP/findings.tsv"

      - uses: peter-evans/create-pull-request@v8
        with:
          branch: codemender/fix-pr-${{ github.event.pull_request.number }}
          base: ${{ github.head_ref }}
          title: "CodeMender fixes for #${{ github.event.pull_request.number }}"
          body: |
            CodeMender generated these fixes for findings in #${{ github.event.pull_request.number }}.
            Review each commit before you merge this pull request into `${{ github.head_ref }}`.
```

### 工作流程詳細資訊

下圖顯示提取要求掃描與自動修復工作如何互動：

![提取要求會先經過掃描。如果沒有封鎖性的發現結果，檢查就會通過。否則，檢查會失敗，CodeMender 會開啟修復提取要求，而合併修復程式後會再次掃描該提取要求。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agents/codemender/images/codemender_pr_workflow.svg)

*CodeMender scan* 工作會執行下列事項：

1. 將提取要求連同其完整歷史記錄一併簽出。對於提取要求，GitHub 會簽出提取要求分支合併至基礎分支的合併提交。
2. 向 Google Cloud 驗證身分，並下載 CodeMender CLI 的最新穩定版本。
3. 針對基礎分支執行 `cm find --diff`。如果 CodeMender 在提取要求的變更中發現嚴重程度列於 `FAIL_ON` 的弱點，此工作會失敗。
4. 將報告上傳至 GitHub 程式碼掃描，即使掃描讓工作失敗也會上傳。報告包含標示為 `[LEGACY / UNTOUCHED]` 的發現結果。當發現結果的所有行都位於提取要求的差異中時，程式碼掃描也會在提取要求的檢查中顯示該發現結果。
5. 儲存讓工作失敗的發現結果，供自動修復工作使用。

掃描工作不會針對來自分支（fork）或 Dependabot 的提取要求執行，
因為這類提取要求的工作流程無法讀取存放庫的密鑰。
GitHub 會將略過的工作回報為成功，因此即使您將此檢查設為必要檢查，它也不會封鎖這些
提取要求。請自行審查這些提取要求，或在本機以 `cm find --diff` 掃描它們。

*CodeMender autofix* 工作會在掃描工作儲存發現結果時執行。它會
執行下列事項：

1. 簽出提取要求分支。
2. 針對每個發現結果執行 `cm fix`，並將每個修復分別提交。如果 CodeMender 未修復某個發現結果，此工作會記錄警告。此工作只會提交對存放庫中既有檔案的變更，並捨棄修復代理程式建立的任何檔案，例如測試輸出。
3. 從 `codemender/fix-pr-NUMBER` 分支開啟提取要求，進入該提取要求分支，其中 `NUMBER` 是提取要求編號。如果修復提取要求已存在，此工作會更新它。如果 CodeMender 未修復任何發現結果，或此工作達到 60 分鐘逾時，就不會開啟提取要求。

### 審查並合併修復程式

> [!IMPORTANT]
> **重要：** CodeMender 的修復內容是由 AI 產生的。在合併修復 pull request 之前，請務必審查每個 commit，並確認您的測試通過。

GitHub 不會自動為工作流程以 `GITHUB_TOKEN` 建立的提取要求執行工作流程。如要掃描修復提取要求，具備存放庫寫入權限的使用者可在修復提取要求中按一下 **Approve workflows to run**。

當您合併修復提取要求時，提取要求分支會變更，工作流程會再次掃描原始提取要求。

### 自訂工作流程

您可以透過下列方式自訂工作流程：

- 如要變更會讓檢查失敗的嚴重程度，請在 **Scan the pull
  request** 步驟中，將 `FAIL_ON` 設為以逗號分隔且不含空格的嚴重程度清單，例如 `CRITICAL,HIGH,MEDIUM`。有效值為 `CRITICAL`、`HIGH`、`MEDIUM` 與 `LOW`。
- 如要回報發現結果但不讓檢查失敗，請設定 `FAIL_ON: ""`。工作流程仍會將發現結果上傳至程式碼掃描，但不會執行自動修復工作。
- 如只要掃描進入某些分支的提取要求，請在
  `pull_request` 觸發條件中加入 `branches` 篩選器。如此一來，工作流程就不會掃描修復
  提取要求，因為它們的基礎是提取要求分支：

  ```yaml
  on:
    pull_request:
      branches: [main]
  ```
- 如要關閉自動修復，請刪除 `autofix` 工作與 **Save findings for
  autofix** 步驟。

- 如要在執行掃描之前（或在排程的
  監控工作流程中）驗證憑證、設定、網路可連通性與
  IAM 權限，請執行 `cm health --strict`（加上 `--json` 可取得
  機器可讀的輸出）。結束代碼與旗標詳情請參閱[檢查服務連線與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#check-health)。

- 如要輸出僅含 ASCII 且不含表情符號、Unicode 符號或終端機
  色彩的記錄，請在工作流程的 `env` 區塊中加入 `CM_PLAIN: "true"`，或將
  `--plain` 傳入每個 `cm` 指令。優先順序規則與報告格式
  詳情請參閱[設定純文字輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#plain-text-output)。

## 使用 GitHub Actions 補救 Wiz 發現結果

您可以透過 GitHub Actions 工作流程，將第三方 Wiz 靜態應用程式安全性測試 (SAST) 或 Wiz Green Agent 的發現結果匯入 CodeMender，以產生並驗證安全性修補程式。這個參考工作流程會執行下列事項：

- 保留 Wiz Green Agent 分類中繼資料（`source_id`、`scanner`、`severity`、`labels`、`triage_status`、`remediation` 與 `suppression_guidance`），並將其轉交給 `cm fix`。
- 使用 `cm report import --format json`，將每個輸入的發現結果與其產生的 CodeMender `finding_id` 相互關聯。
- 尊重不需修補的分類結果（例如 `RECOMMEND_SUPPRESS`、`FALSE_POSITIVE` 或 `SECURITY_CHALLENGE`），將抑制指引寫入工作流程摘要，而非強制套用不需要的修補程式。
- 依據存放庫設定的建置與測試指令（`build.command` 與 `cm build --force`）驗證每個修補程式，並捨棄未通過驗證的修補程式。
- 將 CodeMender 狀態保存在存放庫之外（`CM_HOME`），並透過 `.git/info/exclude` 排除 `.cm_project` 與憑證檔案，使提取要求只包含已驗證的程式碼修補程式。

請先完成[設定 Workload Identity Federation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#github-wif)、[新增存放庫密鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#github-secrets)與[設定存放庫設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#github-repository-settings)，再新增此工作流程。如果您使用 Task API 搭配管理員佈建的 coworker (A2) 代理程式，也請在**設定** \> **密鑰與變數** \> **Actions** \> **變數**下方，將 `CM_TASK_AGENT_ID` 新增為存放庫變數。

請將下列工作流程提交至您的存放庫，檔案名稱為 `.github/workflows/codemender-wiz-remediation.yml`：
```yaml
name: Wiz to CodeMender remediation

on:
  workflow_dispatch:
    inputs:
      findings_path:
        description: >-
          Path to a Wiz findings JSON or SARIF file in the workspace (or
          generated by an earlier Wiz scan step).
        required: true
        default: wiz-findings.json
        type: string
      base_branch:
        description: Base branch for the remediation pull request.
        required: true
        default: main
        type: string
      build_command:
        description: >-
          Repository build and test command used to validate patches (for
          example, "npm test", "pytest", or "go test ./..."). Leave empty to
          use build.command from .codemender/config.yaml.
        required: false
        default: ""
        type: string
      patch_severities:
        description: Comma-separated severities eligible for automated patching.
        required: false
        default: CRITICAL,HIGH,MEDIUM
        type: string

permissions: {}

defaults:
  run:
    shell: bash

env:
  CM_DOWNLOAD_URL: https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-amd64.zip:download?alt=media
  CM_PLAIN: "true"

jobs:
  remediate:
    name: Remediate Wiz findings
    runs-on: ubuntu-24.04
    timeout-minutes: 60
    permissions:
      contents: write        # Push the remediation branch
      pull-requests: write   # Open the remediation pull request
      id-token: write        # Google Cloud Workload Identity Federation
    steps:
      - uses: actions/checkout@v7
        with:
          ref: ${{ inputs.base_branch }}
          persist-credentials: false

      # Replace or extend this step with the exact runtime version pinned by
      # your repository (for example, actions/setup-node, actions/setup-python,
      # or actions/setup-go) so CodeMender validates patches against your real
      # build and test environment.
      - name: Set up repository toolchain
        run: |
          echo "Configure your repository runtime and install dependencies here."

      - uses: google-github-actions/auth@v3
        with:
          project_id: ${{ secrets.GCP_PROJECT_ID }}
          workload_identity_provider: ${{ secrets.GCP_WIF_PROVIDER }}
          service_account: ${{ secrets.GCP_WIF_SERVICE_ACCOUNT }}

      - name: Install the CodeMender CLI
        run: |
          curl -fsSL -o "$RUNNER_TEMP/cm.zip" "$CM_DOWNLOAD_URL"
          unzip -q -o "$RUNNER_TEMP/cm.zip" -d "$RUNNER_TEMP/cm"
          echo "$RUNNER_TEMP/cm" >> "$GITHUB_PATH"

      - name: Import Wiz findings and remediate
        id: remediate
        env:
          CM_HOME: ${{ runner.temp }}/cm-home
          CM_TASK_AGENT_ID: ${{ vars.CM_TASK_AGENT_ID }}
          FINDINGS_PATH: ${{ inputs.findings_path }}
          BUILD_COMMAND: ${{ inputs.build_command }}
          PATCH_SEVERITIES: ${{ inputs.patch_severities }}
        run: |
          set -euo pipefail

          # Keep CodeMender metadata, auth credentials, and generated findings files
          # out of commits and out of `git clean` without modifying .gitignore.
          findings_exclude=${FINDINGS_PATH#"$GITHUB_WORKSPACE"/}
          findings_exclude=${findings_exclude#./}
          printf '%s\n' '.cm_project' 'gha-creds-*.json' >> .git/info/exclude
          if [ -n "$findings_exclude" ] && [[ "$findings_exclude" != /* ]]; then
            printf '%s\n' "$findings_exclude" >> .git/info/exclude
          else
            findings_exclude=""
          fi

          cm init
          printf 'project_paths:\n  - %s\n' \
            "$(jq -Rn --arg p "$GITHUB_WORKSPACE" '$p')" \
            >> "$CM_HOME/config.yaml"
          if [ -n "$BUILD_COMMAND" ]; then
            # Update the build.command entry written by `cm init` in place so
            # config.yaml never contains a duplicate top-level `build:` key.
            BUILD_CMD_YAML=$(jq -Rn --arg c "$BUILD_COMMAND" '$c') \
            awk '
              /^build:[[:space:]]*$/ { in_build=1; print; next }
              in_build && /^[[:space:]]+command:/ {
                print "  command: " ENVIRON["BUILD_CMD_YAML"]
                replaced=1
                in_build=0
                next
              }
              in_build && /^[^[:space:]#]/ {
                if (!replaced) {
                  print "  command: " ENVIRON["BUILD_CMD_YAML"]
                  replaced=1
                }
                in_build=0
              }
              { print }
              END {
                if (in_build && !replaced) {
                  print "  command: " ENVIRON["BUILD_CMD_YAML"]
                } else if (!replaced) {
                  print "build:\n  command: " ENVIRON["BUILD_CMD_YAML"]
                }
              }
            ' "$CM_HOME/config.yaml" > "$RUNNER_TEMP/config.yaml"
            mv "$RUNNER_TEMP/config.yaml" "$CM_HOME/config.yaml"
          fi

          cm health --strict

          if [ ! -f "$FINDINGS_PATH" ]; then
            echo "::error::Wiz findings file not found: $FINDINGS_PATH"
            exit 1
          fi

          # Preserve full Wiz Green Agent metadata for JSON inputs, or pass
          # SARIF 2.1.0 directly to `cm report import`.
          IMPORT_INPUT="$RUNNER_TEMP/import-input.json"
          if jq -e 'type == "object" and has("runs")' "$FINDINGS_PATH" \
              >/dev/null 2>&1; then
            cp "$FINDINGS_PATH" "$IMPORT_INPUT"
          else
            jq '
              def norm_labels:
                if type == "array" then
                  map(select(type == "string") | gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "") | select(length > 0))
                elif type == "string" then
                  gsub(";"; ",") | split(",") | map(gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "") | select(length > 0))
                else [] end;
              def norm_text:
                if type == "string" then
                  gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "")
                elif type == "array" then
                  map(select(type == "string") | select(length > 0)) | join("\n")
                else "" end;
              def first_str:
                [.[] | if type == "string" then . elif type == "number" or type == "boolean" then tostring else empty end | select(length > 0)] | .[0] // "";
              def first_labels:
                [.[] | norm_labels | select(length > 0)] | .[0] // [];
              def first_text:
                [.[] | norm_text | select(length > 0)] | .[0] // "";
              (if type == "array" then . else (.findings // [.]) end)
              | map({
                  source_id: ([.source_id, .external_id, .id, .rule_id, .ruleId] | first_str),
                  scanner: (([.scanner, .source] | first_str) | if length > 0 then . else "Wiz Green Agent" end),
                  file_path: .file_path,
                  line: (.line // 0),
                  start_line: (.start_line // 0),
                  end_line: (.end_line // 0),
                  snippet: (.snippet // ""),
                  title: (.title // ""),
                  message: ([.message, .description] | first_str),
                  analysis: (.analysis // ""),
                  severity: ((([.severity, .scanner_severity, .external_severity] | first_str) | if length > 0 then . else "MEDIUM" end) | ascii_upcase),
                  scanner_severity: (([.scanner_severity, .external_severity, .severity] | first_str) | ascii_upcase),
                  vuln_type: ([.vuln_type, .cwe, .rule_id, .ruleId] | first_str),
                  vuln_id: (.vuln_id // ""),
                  labels: ([.labels, .tags] | first_labels),
                  triage_status: ([.triage_status, .triage, .verdict] | first_str),
                  remediation: ([.remediation, .remediation_guidance, .remediation_steps, .recommendation] | first_text),
                  suppression_guidance: ([.suppression_guidance, .suppression, .suppression_steps] | first_text)
                })
            ' "$FINDINGS_PATH" > "$IMPORT_INPUT"
          fi

          cm report import \
            -f "$IMPORT_INPUT" \
            --project-dir "$GITHUB_WORKSPACE" \
            --format json \
            > "$RUNNER_TEMP/import-map.json"

          git config user.name "github-actions[bot]"
          git config user.email \
            "41898282+github-actions[bot]@users.noreply.github.com"

          SUMMARY_FILE="$RUNNER_TEMP/remediation-summary.md"
          {
            echo "## Wiz to CodeMender remediation summary"
            echo ""
            echo "| Source ID | Finding ID | Severity | Outcome | Notes |"
            echo "| :--- | :--- | :--- | :--- | :--- |"
          } > "$SUMMARY_FILE"

          patched_count=0
          suppressed_count=0

          jq -c --slurpfile raw "$IMPORT_INPUT" --arg patch_sevs "$PATCH_SEVERITIES" '
            def norm_labels:
              if type == "array" then
                map(select(type == "string") | gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "") | select(length > 0))
              elif type == "string" then
                gsub(";"; ",") | split(",") | map(gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "") | select(length > 0))
              else [] end;
            def norm_text:
              if type == "string" then
                gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "")
              elif type == "array" then
                map(select(type == "string") | select(length > 0)) | join("\n")
              else "" end;
            def first_str:
              [.[] | if type == "string" then . elif type == "number" or type == "boolean" then tostring else empty end | select(length > 0)] | .[0] // "";
            def first_labels:
              [.[] | norm_labels | select(length > 0)] | .[0] // [];
            def first_text:
              [.[] | norm_text | select(length > 0)] | .[0] // "";
            def sarif_inputs:
              [
                (.runs // [])[]
                | ((.tool.driver.rules // []) | map(select(type == "object" and (.id? | type == "string") and (.id | length > 0)) | {(.id): .}) | add // {}) as $rules
                | (.results // [])[]
                | . as $r
                | ($rules[$r.ruleId // ""] // {}) as $rule
                | ([($r.suppressions // [])[] | select(((.status // "") | ascii_downcase) != "rejected")]) as $active_suppressions
                | {
                    triage_status: ([$r.properties.triage_status, $r.properties.triage, $r.properties.verdict] | first_str),
                    labels: (
                      (([$r.properties.labels, $r.properties.tags] | first_labels)
                      + ([$rule.properties.labels, $rule.properties.tags] | first_labels))
                      | unique
                    ),
                    suppression_guidance: (
                      [
                        ([$r.properties.suppression_guidance, $r.properties.suppressionGuidance, $r.properties.suppression, $r.properties.suppression_steps] | first_text),
                        ($active_suppressions[]
                          | ([.kind, .status] | map(select(type == "string" and length > 0)) | join(" / ")) as $meta
                          | (.justification // "") as $just
                          | if ($meta | length) > 0 and ($just | length) > 0 then "\($meta): \($just)"
                            elif ($meta | length) > 0 then $meta
                            else $just end)
                      ] | map(select(length > 0)) | join("\n")
                    ),
                    has_sarif_suppression: (($active_suppressions | length) > 0)
                  }
              ];
            ($patch_sevs | ascii_upcase | split(",") | map(gsub("^[ \t\r\n]+|[ \t\r\n]+$"; "") | select(length > 0))) as $allowed
            | ($raw[0]
                | if type == "object" and has("runs") then sarif_inputs
                  elif type == "array" then .
                  else (.findings // []) end) as $inputs
            | .findings[]
            | . as $m
            | ($inputs[$m.input_index] // {}) as $src
            | {
                finding_id: $m.finding_id,
                source_id: ($m.source_id // ""),
                file_path: $m.file_path,
                severity: ($m.severity // "MEDIUM"),
                status: ($m.status // "OPEN"),
                title: ($m.title // ""),
                triage_status: (($src.triage_status // "") | tostring | ascii_upcase),
                labels: ((($src.labels // []) | norm_labels) | map(ascii_upcase) | unique),
                suppression_guidance: (($src.suppression_guidance // "") | norm_text),
                has_sarif_suppression: ($src.has_sarif_suppression // false),
                eligible_severity: (($m.severity // "MEDIUM") | ascii_upcase as $sev | ($allowed | index($sev) != null))
              }
          ' "$RUNNER_TEMP/import-map.json" > "$RUNNER_TEMP/worklist.jsonl"

          md_cell() {
            local v="${1//\`/}"
            v="${v//$'\n'/ }"
            v="${v//$'\r'/ }"
            printf '%s' "${v//|/\\|}"
          }
          safe_patch_sevs=$(md_cell "$PATCH_SEVERITIES")

          while IFS= read -r item; do
            {
              IFS= read -r finding_id
              IFS= read -r source_id
              IFS= read -r target_file
              IFS= read -r severity
              IFS= read -r status
              IFS= read -r triage_status
              IFS= read -r has_sarif_suppression
              IFS= read -r eligible_severity
              IFS= read -r non_patch_label
              IFS= read -r title
              IFS= read -r suppression_guidance
            } < <(jq -r '
              ["SECURITY_CHALLENGE", "FALSE_POSITIVE", "WONT_FIX"] as $non_patch
              | [.labels[] | select(. as $l | $non_patch | index($l) != null)] as $np
              | (.finding_id | gsub("[\r\n]+"; " ")),
                (.source_id | gsub("[\r\n]+"; " ")),
                (.file_path | gsub("[\r\n]+"; " ")),
                (.severity | gsub("[\r\n]+"; " ")),
                (.status | gsub("[\r\n]+"; " ")),
                (.triage_status | gsub("[\r\n]+"; " ")),
                (.has_sarif_suppression | tostring),
                (.eligible_severity | tostring),
                ($np | join(", ") | gsub("[\r\n]+"; " ")),
                (.title | gsub("[\r\n]+"; " ")),
                (.suppression_guidance | gsub("[\r\n]+"; " "))
            ' <<< "$item")
            safe_source_id=$(md_cell "$source_id")
            safe_finding_id=$(md_cell "$finding_id")
            safe_severity=$(md_cell "$severity")
            safe_status=$(md_cell "$status")

            if [ "$status" = "FIXED" ] || [ "$status" = "DISMISSED" ]; then
              printf '| `%s` | `%s` | %s | Skipped (%s) | Already %s in CodeMender state |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" "$safe_status" "$safe_status" >> "$SUMMARY_FILE"
              continue
            fi

            if [[ "$triage_status" =~ ^(RECOMMEND_SUPPRESS|FALSE_POSITIVE|SUPPRESS|WONT_FIX|ACCEPT_RISK)$ ]] || [ -n "$non_patch_label" ] || [ "$has_sarif_suppression" = "true" ]; then
              note=${suppression_guidance:-"Wiz triage recommends suppression (${triage_status:-${non_patch_label:-SARIF suppression}})."}
              note=$(md_cell "$note")
              printf '| `%s` | `%s` | %s | Recommend suppress | %s |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" "$note" >> "$SUMMARY_FILE"
              suppressed_count=$((suppressed_count + 1))
              continue
            fi

            if [ "$eligible_severity" != "true" ]; then
              printf '| `%s` | `%s` | %s | Skipped (severity) | Outside patch_severities (%s) |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" "$safe_patch_sevs" >> "$SUMMARY_FILE"
              continue
            fi

            fix_ok=true
            if ! cm fix "$finding_id" --sandbox=false --yes --bypass-warning < /dev/null; then
              fix_ok=false
            fi

            post_report=$(cm report "$finding_id" --format=json 2>/dev/null || true)
            {
              IFS= read -r post_status
              IFS= read -r dismiss_reason
            } < <(jq -r '
              (.[0].status // "OPEN"),
              ((.[0].dismiss_reason // "") | gsub("[\r\n]+"; " "))
            ' <<< "${post_report:-[]}" 2>/dev/null || printf 'OPEN\n\n')

            if [ "$post_status" = "DISMISSED" ]; then
              note=${dismiss_reason:-"CodeMender recommended suppression instead of patching."}
              note=$(md_cell "$note")
              printf '| `%s` | `%s` | %s | Recommend suppress | %s |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" "$note" >> "$SUMMARY_FILE"
              suppressed_count=$((suppressed_count + 1))
              git reset -q --hard
              git clean -q -fd
              continue
            fi

            git add -u
            while IFS= read -r untracked; do
              case "$untracked" in
                ""|.cm_project|gha-creds-*.json|"$findings_exclude") continue ;;
                .gitignore)
                  if [ "$target_file" != ".gitignore" ]; then
                    continue
                  fi
                  ;;
              esac
              git add -- "$untracked"
            done < <(git ls-files --others --exclude-standard)

            git reset -q HEAD -- .cm_project 2>/dev/null || true
            if [ -n "$findings_exclude" ]; then
              git reset -q HEAD -- "$findings_exclude" 2>/dev/null || true
            fi
            if [ "$target_file" != ".gitignore" ]; then
              git reset -q HEAD -- .gitignore 2>/dev/null || true
            fi

            if [ "$fix_ok" != "true" ]; then
              echo "::warning::cm fix failed for finding ${finding_id} (${source_id}); discarding any partial edits."
              printf '| `%s` | `%s` | %s | Fix failed | cm fix exited non-zero; partial edits discarded |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" >> "$SUMMARY_FILE"
            elif ! git diff --cached --quiet; then
              # Passing <<< "y" prevents `cm build` from reading worklist.jsonl and
              # auto-confirms a repository `.codemender/config.yaml` build.command
              # unsandboxed during explicit `workflow_dispatch` runs.
              if cm build --force --sandbox=false --yes --bypass-warning <<< "y"; then
                git commit -q \
                  -m "Fix ${title}" \
                  -m "Wiz source ID: ${source_id}" \
                  -m "CodeMender finding ID: ${finding_id}"
                patched_count=$((patched_count + 1))
                printf '| `%s` | `%s` | %s | Patched | Validated and committed |\n' \
                  "$safe_source_id" "$safe_finding_id" "$safe_severity" >> "$SUMMARY_FILE"
              else
                echo "::warning::Build/test validation failed for finding ${finding_id} (${source_id}); discarding patch."
                printf '| `%s` | `%s` | %s | Validation failed | Build/tests failed; patch discarded |\n' \
                  "$safe_source_id" "$safe_finding_id" "$safe_severity" >> "$SUMMARY_FILE"
              fi
            else
              printf '| `%s` | `%s` | %s | No patch | CodeMender generated no code edits |\n' \
                "$safe_source_id" "$safe_finding_id" "$safe_severity" >> "$SUMMARY_FILE"
            fi

            git reset -q --hard
            git clean -q -fd
          done < "$RUNNER_TEMP/worklist.jsonl"

          cat "$SUMMARY_FILE" >> "$GITHUB_STEP_SUMMARY"
          echo "patched_count=${patched_count}" >> "$GITHUB_OUTPUT"
          echo "suppressed_count=${suppressed_count}" >> "$GITHUB_OUTPUT"

      - name: Open pull request with validated patches
        if: ${{ !cancelled() && steps.remediate.outputs.patched_count > 0 }}
        uses: peter-evans/create-pull-request@v8
        with:
          branch: codemender/wiz-remediation-${{ github.run_id }}
          base: ${{ inputs.base_branch }}
          title: "CodeMender security fixes for Wiz findings"
          body: |
            CodeMender generated and validated fixes for Wiz findings in run `${{ github.run_id }}`.

            - Validated patches committed: ${{ steps.remediate.outputs.patched_count }}
            - Findings recommended for suppression (not patched): ${{ steps.remediate.outputs.suppressed_count }}

            Review each commit and the workflow summary before merging into `${{ inputs.base_branch }}`.
```
如需瞭解支援的 JSON 與 SARIF 輸入中繼資料欄位，以及 `cm report import --format json` 輸出結構描述的詳細資訊，請參閱[匯入第三方安全性發現結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/import-findings)。
## 使用 Cloud Build 掃描提取要求

本節的建置會掃描已連接至 Cloud Build 的 GitHub 存放庫中的每個提取要求。當
CodeMender 在提取要求的變更中發現嚴重程度為 `CRITICAL` 或 `HIGH` 的弱點時，建置與其 GitHub 檢查都會失敗。此建置不會修復發現結果。

開始之前，請先執行下列事項：

1. 將您的存放庫以第二代存放庫的形式連接至 Cloud Build。詳情請參閱[連接至 GitHub
   存放庫](https://docs.cloud.google.com/build/docs/automating-builds/github/connect-repo-github)。
2. 在可存取 CodeMender 的
   專案中，啟用 Cloud Build API 與 IAM API。此建置會在執行建置的
   專案中使用 CodeMender。

   ```bash
   PROJECT_ID="PROJECT_ID"
   gcloud services enable cloudbuild.googleapis.com iam.googleapis.com \
       --project="${PROJECT_ID}"
   ```

   將 `PROJECT_ID` 換成您的 Google Cloud
   專案 ID。

### 建立服務帳號

為建置建立服務帳號。授予它 Agent Platform User
IAM 角色（`roles/aiplatform.user`）以使用 CodeMender，並授予
Logs Writer 角色（`roles/logging.logWriter`）以寫入建置記錄：

```bash
SA="codemender-build@${PROJECT_ID}.iam.gserviceaccount.com"

gcloud iam service-accounts create codemender-build \
    --project="${PROJECT_ID}" \
    --display-name="CodeMender Cloud Build"

gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member="serviceAccount:${SA}" \
    --role="roles/aiplatform.user"

gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
    --member="serviceAccount:${SA}" \
    --role="roles/logging.logWriter"
```

如要在 Cloud Storage 值區中儲存 SARIF 報告，也請授予服務帳號
該值區的存取權：

```bash
BUCKET="BUCKET"

gcloud storage buckets add-iam-policy-binding "gs://${BUCKET}" \
    --member="serviceAccount:${SA}" \
    --role="roles/storage.objectUser"
```

將 `BUCKET` 換成您的 Cloud Storage
值區名稱。

### 新增建置設定

將下列建置設定提交至存放庫根目錄，檔名為
`cloudbuild.yaml`：

```yaml
# Scans a pull request with CodeMender. The build fails when CodeMender finds
# a CRITICAL or HIGH vulnerability in the pull request's changes.
steps:
  - id: install-codemender
    name: gcr.io/google.com/cloudsdktool/google-cloud-cli:slim
    script: |
      #!/usr/bin/env bash
      set -euo pipefail
      curl -fsSL -o /tmp/cm.zip "$_CM_DOWNLOAD_URL"
      python3 -m zipfile -e /tmp/cm.zip /workspace/.codemender-cli
      chmod +x /workspace/.codemender-cli/cm

  - id: fetch-history
    name: gcr.io/google.com/cloudsdktool/google-cloud-cli:slim
    script: |
      #!/usr/bin/env bash
      set -euo pipefail
      : "${_BASE_BRANCH:?Run this build from a pull request trigger.}"
      # Triggers check out only the pull request's commit. CodeMender needs the
      # history back to where the pull request branched from the base branch.
      # Fetch from origin, or from GitHub if origin isn't configured.
      refspec="+refs/heads/$_BASE_BRANCH:refs/remotes/origin/$_BASE_BRANCH"
      git fetch --quiet --unshallow origin "$refspec" ||
        git fetch --quiet --unshallow \
          "https://github.com/$REPO_FULL_NAME.git" "$refspec"
      merge_base=$(git merge-base HEAD "origin/$_BASE_BRANCH")
      echo "Merge base with $_BASE_BRANCH: $merge_base"

  - id: scan
    name: gcr.io/google.com/cloudsdktool/google-cloud-cli:slim
    script: |
      #!/usr/bin/env bash
      set -uo pipefail
      export PATH="/workspace/.codemender-cli:$PATH"
      # The project that has access to CodeMender.
      export GOOGLE_CLOUD_PROJECT="$PROJECT_ID"
      cm init || exit 1
      status=0
      cm find . \
        --diff="origin/$_BASE_BRANCH" \
        --diff-workers=16 \
        --fail-on=CRITICAL,HIGH \
        --format=sarif \
        --output=codemender.sarif \
        --sandbox=false \
        --yes \
        --bypass-warning || status=$?

      # cm find writes the SARIF report when the scan completes.
      if [ -f codemender.sarif ]; then
        # cm find doesn't print finding details, so print them here.
        cm report --status=OPEN --format=md
        if [ -n "${_REPORT_BUCKET:-}" ]; then
          gcloud storage cp codemender.sarif \
            "gs://$_REPORT_BUCKET/codemender/$BUILD_ID.sarif" || status=1
        fi
      fi
      exit "$status"

substitutions:
  _CM_DOWNLOAD_URL: https://artifactregistry.googleapis.com/download/v1/projects/cmoc-prod/locations/us/repositories/codemender-cli-production/files/cm%3Astable%3Acm-linux-amd64.zip:download?alt=media
  _REPORT_BUCKET: ''  # Optional: a bucket to save the SARIF report in.

timeout: 1200s
options:
  automapSubstitutions: true
  logging: CLOUD_LOGGING_ONLY
```

### 建立觸發條件

建立觸發條件，為每個進入 `main` 的提取要求執行建置：

```bash
REGION="REGION"
CONNECTION="CONNECTION"
REPOSITORY="REPOSITORY"

gcloud builds triggers create github \
    --project="${PROJECT_ID}" \
    --region="${REGION}" \
    --name="codemender-scan" \
    --repository="projects/${PROJECT_ID}/locations/${REGION}/connections/${CONNECTION}/repositories/${REPOSITORY}" \
    --pull-request-pattern='^main$' \
    --comment-control=COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY \
    --build-config=cloudbuild.yaml \
    --service-account="projects/${PROJECT_ID}/serviceAccounts/${SA}"
```

替換下列項目：

- `REGION`：您的 Cloud Build 存放庫連線所在區域。
- `CONNECTION`：您的 Cloud Build 存放庫連線名稱。
- `REPOSITORY`：Cloud Build 中已連接存放庫的名稱。

請注意下列選項：

- `--pull-request-pattern` 是針對提取要求基礎分支的規則運算式。使用 `^` 與 `$` 比對完整的分支名稱。
- 使用 `--comment-control=COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY` 時，建置會為存放庫擁有者與協作者的提取要求自動執行。對於其他貢獻者的提取要求，建置會在擁有者或協作者於提取要求上留言 `/gcbrun` 後執行。
- 如要在值區中儲存 SARIF 報告，請加上 `--substitutions=_REPORT_BUCKET="${BUCKET}"`。

您也可以在 Google Cloud 主控台中建立觸發條件。詳情請參閱
[從 GitHub 建置存放庫](https://docs.cloud.google.com/build/docs/automating-builds/github/build-repos-from-github)。

> [!CAUTION]
> **警告：** 建置會使用觸發條件的服務帳戶，執行提取要求版本的 `cloudbuild.yaml`。在提取要求上留言 `/gcbrun` 之前，請先審查其變更，包括對 `cloudbuild.yaml` 的任何變更。

如要在 GitHub 中顯示建置記錄，請在建立觸發條件時加上 `--include-logs-with-status`，並授予服務帳號 Logs Viewer 角色
（`roles/logging.viewer`）。如此一來，任何能在 GitHub 中查看該檢查的人都能讀取
建置記錄，包括發現結果。

### 建置的運作方式

此建置包含三個步驟：

1. `install-codemender` 會下載 CodeMender CLI 的最新穩定版本。
2. `fetch-history` 會擷取基礎分支與 CodeMender 需要的歷史記錄。Cloud Build 只會簽出啟動建置的提交。此步驟會從 `origin` 遠端擷取。如果未設定 `origin`，此步驟會在沒有憑證的情況下從 GitHub 擷取，這只適用於公開存放庫。在這種情況下，私人存放庫需要憑證，例如 SSH 金鑰。詳情請參閱[在建置中使用
   SSH 金鑰存取 GitHub](https://docs.cloud.google.com/build/docs/access-github-from-build)。
3. `scan` 會針對基礎分支執行 `cm find --diff`。掃描完成時，此步驟會將所有發現結果印在建置記錄中。如果您設定了 `_REPORT_BUCKET`，此步驟也會將 SARIF 報告複製到 `gs://BUCKET/codemender/BUILD_ID.sarif`。

如要變更會讓建置失敗的嚴重程度，請編輯 `scan`
步驟中的 `--fail-on`。如果您在沒有提取要求觸發條件的情況下執行建置，它會以
訊息 `Run this build from a pull request trigger.` 失敗。

如要輸出僅含 ASCII 且不含表情符號或 Unicode
符號的建置記錄與 Markdown 報告，請在 `scan` 步驟中加上 `export CM_PLAIN=true`，或將 `--plain` 傳入
`cm` 指令。詳情請參閱[設定純文字
輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#plain-text-output)。

## 在每次提交前掃描

Git pre-commit 鉤子可以掃描您已加入暫存區的變更，並在
CodeMender 發現嚴重程度為 `CRITICAL` 或 `HIGH` 的弱點時封鎖提交。開發人員可以略過此鉤子，因此請將它作為 CI 掃描的補充，而非取代 CI 掃描。

每位使用此鉤子的開發人員都需要下列項目：

- CodeMender CLI，已依[安裝並設定
  CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment) 所述安裝與設定，包括 `gcloud auth application-default login` 與 `cm init`。此鉤子需要在 `PATH` 上有 `cm`。
- 在可存取 CodeMender 的專案中具備 Agent Platform User 角色（`roles/aiplatform.user`）。CodeMender 會使用 `GOOGLE_CLOUD_PROJECT` 環境變數中的專案。如果未設定該變數，CodeMender 會使用您應用程式預設憑證中的專案，或您的 gcloud CLI 預設專案。

如要新增此鉤子，請將下列指令碼儲存為存放庫中的 `.git/hooks/pre-commit`：

```bash
#!/bin/sh
# Scans staged changes with CodeMender before each commit.
cm find . --diff --staged --fail-on=CRITICAL,HIGH --yes --bypass-warning
status=$?
if [ "$status" -eq 1 ]; then
  echo "CodeMender blocked this commit. To see the findings, run:" >&2
  echo "  cm report --status=OPEN" >&2
elif [ "$status" -ne 0 ]; then
  echo "CodeMender couldn't scan this commit (exit status $status)." >&2
fi
if [ "$status" -ne 0 ]; then
  echo "To commit anyway, run git commit --no-verify." >&2
  exit 1
fi
```

讓指令碼可執行，然後將 `.cm_project` 加入您的 `.gitignore`
檔案，以免提交 CodeMender 為追蹤存放庫而建立的檔案：

```bash
chmod +x .git/hooks/pre-commit
echo .cm_project >> .gitignore
```

當您執行 `git commit` 時，此鉤子會掃描已加入暫存區變更的檔案。此
掃描可能需要幾分鐘。此鉤子不會關閉 CodeMender 沙箱。

如要在不掃描的情況下提交，請執行 `git commit --no-verify`。

## 掃描旗標

下列 `cm find` 旗標可控制提取要求掃描。所有旗標請執行 `cm
find --help` 查看：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `--diff[=REF]` | 關閉 | 掃描與 `REF`（例如 `origin/main`）比較的變更。未提供 `REF` 時，掃描已追蹤檔案中未提交的變更（與 `HEAD` 比較）。不能與 `--deep` 或 `--quick` 併用。 |
| `--staged` | 關閉 | 與 `--diff` 併用時，只掃描已加入暫存區的變更。 |
| `--diff-workers COUNT` | `4` | 同時掃描的檔案數量，介於 1 至 16。 |
| `--diff-max-neighbors COUNT` | `10` | 要掃描的相依檔案數量上限。 |
| `--fail-on SEVERITIES` | `CRITICAL,HIGH` | 與 `--diff` 併用時，會讓 `cm find` 以狀態 1 結束的嚴重程度。值為空時，發現結果不會影響結束狀態。 |
| `--fail-on-truncation` | 關閉 | 與 `--diff` 併用時，如果 CodeMender 發現的相依檔案數量超過 `--diff-max-neighbors` 的允許值，則以狀態 1 結束。 |
| `--format FORMAT` | `table` | 報告格式：`table`、`json` 或 `sarif`。 |
| `--output FILE` | 標準輸出 | 要寫入報告的檔案。 |
| `--plain` | 關閉 | 輸出僅含 ASCII 且不含表情符號、Unicode 符號或終端機色彩的記錄與 `table` 報告。您也可以在所有 `cm` 指令中設定 `CM_PLAIN=true`。 |
| `--duration DURATION`（或 `--timeout DURATION`） | `0s`（無限制） | 設定掃描的最長實際執行時間（例如 `15m` 或 `1h`），或設定 `CM_DURATION` 環境變數。如果掃描在完成前達到此上限，`cm find` 會儲存目前為止發現的所有發現結果；若有任何發現結果符合 `--fail-on`，則以狀態 `1` 結束，否則以狀態 `50` 結束。 |

## 結束狀態

`cm find` 會以其中一種下列狀態結束，讓管道能區分造成封鎖的發現結果與失敗的掃描：

| 結束狀態 | 意義 |
|---|---|
| `0` | 掃描已完成，且沒有提取要求造成的發現結果符合 `--fail-on`。 |
| `1` | 提取要求造成的發現結果符合 `--fail-on`，或已設定 `--fail-on-truncation`，且 CodeMender 找到的相依檔案數量超過 `--diff-max-neighbors` 允許的數量。這包括部分檔案逾時的掃描。 |
| `2` | 掃描失敗，例如找不到基礎分支，或沒有檔案可供掃描。此狀態與發現結果無關。 |
| `10`、`20`、`30`、`40` | 憑證、設定、網路可連通性或授權錯誤。詳情請參閱[檢查服務連線與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#check-health)。 |
| `60` | CodeMender 代理程式已達使用中工作上限。請稍後再重新執行工作。 |

如要只針對發現結果採取行動（例如開啟修復提取要求），請檢查是否為結束狀態 1，而非任何非零狀態。較舊版本的 CLI 在掃描失敗時也會以狀態 1 結束。
## 將 token 遙測資料匯出至 Logging

在 Cloud Run 工作與
Cloud Build 步驟等短暫存在的容器中，`~/.codemender/logs/sessions/` 底下的本機檔案在
容器結束後不會保留。Cloud Run 工作與
Logging 代理程式會自動將寫入標準輸出（`stdout`）或標準錯誤（`stderr`）的每個單行 JSON 物件
解析為結構化的 `jsonPayload` 記錄項目。在 Cloud Build 中，步驟輸出根據預設會寫入
為 `textPayload`；請在您的
`cloudbuild.yaml` 檔案中設定 `options.enableStructuredLogging: true`，讓 Cloud Build 將 JSON 行解析為 `jsonPayload`。

如要將共用同一個中央 Google Cloud
專案的多個團隊的 token 使用量分別歸屬，請使用 `--team-id`、`CM_TEAM_ID` 環境變數，或 `~/.codemender/config.yaml` 中的 `team_id`，設定團隊識別碼（1 至 63 個字元，符合 `[A-Za-z0-9._-]`）。

### 輸出預先彙總的執行摘要

在每次執行都有全新 `~/.codemender` 目錄的可拋棄容器中
（例如 Cloud Run 工作工作），請在 `EXIT`
trap 中執行 `cm stats --jsonl`，讓容器在所有回合與
多工作者 `cm find --deep` 或 `cm find --diff` 工作階段中寫入一行單行 JSON 摘要，即使 `cm find`
因發現結果以狀態 1 結束也一樣：

```bash
export CM_TEAM_ID="TEAM_ID"
trap 'cm stats --jsonl' EXIT

cm init
cm find . \
  --diff="origin/$BASE_REF" \
  --format=sarif \
  --output=codemender.sarif \
  --sandbox=false \
  --yes \
  --bypass-warning
```

將 `TEAM_ID` 換成您的團隊識別碼，例如
`payments-security`。

> [!NOTE]
> **注意：** 若未指定 `--since`，`cm stats --jsonl` 會彙總預設的 7 天（`168h`）期間。在自我託管的執行器或跨執行重複使用 `$HOME` 的環境中，請以暫存的 `CM_HOME` 目錄隔離每次執行（例如 `export CM_HOME="$(mktemp -d)"`），或傳入該次執行專屬的 `--since` 期間，以免先前的執行被重複計入。

`cm stats --jsonl` 行包含 `team_id`（或 `team_ids`）、`model`（或
`models`）、token 總量（`input_tokens`、`output_tokens`、`cached_tokens`、
`thought_tokens`、`total_tokens`）、`cache_hit_percent` 與 `duration_seconds`，
無須透過 `jq -c` 管道處理。在 Logs Explorer 中，使用 `jsonPayload.team_id`、`jsonPayload.model` 與
`jsonPayload.total_tokens` 等欄位篩選結構化項目。

### 輸出細緻的逐輪工作階段事件

如果您也想在 Logging 中取得個別的 `session_metadata`、`interaction` 與
`session_summary` 事件，請在容器結束前，先以 `jq -c` 篩選本機 JSONL
工作階段檔案：

```bash
shopt -s nullglob
session_logs=(~/.codemender/logs/sessions/*/*.jsonl)
if (( ${#session_logs[@]} > 0 )); then
  jq -c 'select(.type == "session_metadata" or .type == "interaction" or .type == "session_summary")' "${session_logs[@]}"
fi
```

> [!CAUTION]
> **警告：** 請勿使用 `cat` 輸出原始工作階段記錄檔。未經過濾的工作階段記錄還包含 `finding` 記錄（未修補的弱點標題與嚴重程度）、`command_start` 引數與工作目錄，以及 `tool_call` 或 `session_error` 文字，可能讓共用專案中任何具有記錄讀取權限的人接觸到弱點詳情。請注意，`session_metadata` 也包含掃描的 `target` 路徑；如果您只需要 token 與輪詢計數器，請從 `jq` 篩選器中省略 `"session_metadata"`。

如需 `cm stats` 旗標的詳細資訊，請參閱[追蹤 token
使用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/manage-sessions#track-token-usage)。

## 疑難排解

本節說明在 CI/CD 管道中執行 CodeMender 時，如何解決常見問題。

### 權限遭拒

記錄中出現類似下列的一行：

```text
[1/1] ❌ src/app.py: start session failed: StartSession failed with HTTP 403 Forbidden.
```

此訊息也可能包含 `Permission 'aiplatform.interactions.create'
denied`。請檢查下列事項：

- 專案可存取 CodeMender。
- 服務帳號或使用者在專案中具備 Agent Platform User 角色（`roles/aiplatform.user`）。
- 專案已啟用 Agent Platform API。
- CodeMender 使用正確的專案。在 GitHub Actions 中，請檢查 `GCP_PROJECT_ID` 密鑰。Cloud Build 使用執行建置的專案。在本機，請檢查 `GOOGLE_CLOUD_PROJECT` 環境變數；如果未設定該變數，則檢查您的預設專案。

如要區分失敗是由憑證（結束代碼 `10`）、
設定（結束代碼 `20`）、網路可連通性（結束代碼 `30`）或
專案 IAM 權限（結束代碼 `40`）造成，請在管道步驟中執行 `cm health
--strict`。詳情請參閱[檢查服務連線與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#check-health)。

### 資源設定進行中

如果記錄顯示 `Resource setup has just started. Please try again shortly.` 或
`Resource setup is in progress. Please try again shortly.`，表示 CodeMender 正在
為您的專案設定資源，通常需要幾分鐘。請稍後再次執行此工作。

### 未知旗標：--diff

如果 `cm find` 以 `Error: unknown flag: --diff` 失敗，表示您的 CLI 版本不
支援提取要求掃描。請執行 `cm update`，或下載最新版本。

### 找不到基礎分支

如果 `cm find` 以類似下列的錯誤失敗，表示簽出內容中沒有
基礎分支：

```text
Error: retrieving VCS diff: git diff failed: exit status 128: fatal: ambiguous argument 'origin/main': unknown revision or path not in the working tree.
```

在執行 `cm find` 之前，請先擷取基礎分支及其歷史記錄。在 GitHub
Actions 中，請在 `actions/checkout` 中設定 `fetch-depth: 0`。

### 檔案未掃描

出現 ❌ 的行，例如 `[1/1] ❌ src/app.py: start session failed`，表示
CodeMender 無法掃描該檔案。請檢查該行中的錯誤，然後再次執行此工作。

### 沒有修復提取要求

如果工作流程沒有開啟修復提取要求，請檢查下列事項：

- 如果自動修復工作在建立提取要求時失敗，請開啟 **Allow
  GitHub Actions to create and approve pull requests**。詳情請參閱[設定存放庫設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#github-repository-settings)。
- 如果自動修復工作成功但沒有開啟提取要求，表示 CodeMender 未修復任何發現結果。工作記錄會針對 CodeMender 未修復的每個發現結果顯示警告。

### 程式碼掃描上傳失敗

如果上傳步驟以 `GitHub Code Security or GitHub Advanced Security
must be enabled for this repository to use code scanning` 失敗，請為存放庫啟用 GitHub Code
Security，或刪除上傳步驟。詳情請參閱
[設定存放庫設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt#github-repository-settings)。

### 警告未確認

如果 `cm` 以 `warning not acknowledged. Please run interactively once to
acknowledge or pass --bypass-warning` 失敗，表示 CodeMender 需要它在非互動式環境中無法要求的確認。請在指令中加上 `--bypass-warning`。這麼做之前，請先閱讀本頁頂端的 Preview 條款。

如需更多協助，請聯絡您的業務團隊。
