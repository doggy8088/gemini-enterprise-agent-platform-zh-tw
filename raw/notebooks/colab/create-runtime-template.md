This page shows you how to create a runtime template
in Colab Enterprise.

To run code in your notebook, you use a compute resource called a *runtime*.
You can use the default runtime or a runtime created from a runtime template.
By creating a runtime template, you can configure the template to optimize
a runtime's performance, cost, and other characteristics based on your needs.

Learn more about [runtimes and runtime templates](https://docs.cloud.google.com/colab/docs/runtimes.md.txt).

## Before you begin

### Required roles


To get the permissions that
you need to create a runtime template in Colab Enterprise,

ask your administrator to grant you the
Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseAdmin))
IAM role on the project.


For more information about granting roles, see [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt).


You might also be able to get
the required permissions through [custom
roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles) or other [predefined
roles](https://docs.cloud.google.com/iam/docs/roles-overview#predefined).
One or more of the required roles includes the `dataform.repositories.list` permission. Users who are granted the `dataform.repositories.list` permission or the [Code Creator
(`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) role in a project can list the names of code assets in that project by using the Dataform API or the Dataform command-line interface (CLI). Non-administrators using BigQuery Studio can only see code assets that they created or that were shared with them.

## Create the runtime template

To create a runtime template, you can use the Google Cloud console,
the Google Cloud CLI, the REST API, or Terraform.

### Console

To create a runtime template:

1. In the Google Cloud console, go to
   the Colab Enterprise **Runtime templates** page.

   [Go to Runtime templates](https://console.cloud.google.com/agent-platform/colab/runtime-templates)
2. Click **New
   template**.

   The **Create new runtime template** dialog appears.

### Runtime basics

1. In the **Runtime basics** section, enter
   a **Display name**.

2. In the **Region** menu, select the region where you want
   your runtime template.

3. Optional: Add a **Description** of
   your runtime template.

4. Optional: To add a label, click
   **Add label** ,
   and then enter a **Key** and **Value** pair.
   To add more labels, repeat this step.

5. Click **Continue**.

### Configure compute

1. In the **Configure compute** section,
   in the **Machine type** menu, select a machine type.
   For information on machine types, see the
   [Machine families resource and
   comparison guide](https://docs.cloud.google.com/compute/docs/machine-resource).

   If you select a machine type that has GPUs, select the
   **Accelerator type** and **Accelerator count** .
   If you're unable to select the number of GPUs that you want, you
   might need to increase your quota. See
   [Request a quota adjustment](https://docs.cloud.google.com/docs/quotas/help/request_increase).
2. In the **Data disk type** menu, select a disk type.

3. In the **Data disk size** field, enter a size in GB.

4. In the **Idle shutdown** section:

   - To turn off idle shutdown, clear
     **Enable idle shutdown**.

   - To change the inactivity time period, in
     **Time of inactivity before shutdown (Minutes)**,
     change the number to the number of minutes of inactivity that
     you want. In the Google Cloud console, this setting can be set
     to any integer value from 10 to 1440.

5. Click **Continue**.

### Environment

1. In the **Environment** section, select an **Environment** .
   The default is **Latest** (currently Python 3.13).

2. Optional: In the **Post-startup script** field, enter the URI for a
   post-startup script. For more information about using a post-startup script, see
   [Use a post-startup script](https://docs.cloud.google.com/colab/docs/post-startup-script.md.txt).

3. Optional: Under the post-startup script URL, select your post-startup script's behavior. The
   default behavior is **Run once** . For more information, see
   [Post-startup script behavior](https://docs.cloud.google.com/colab/docs/post-startup-script.md.txt#behavior).

4. Optional: To add an environment variable, click
   **Add env variable** ,
   and then enter a **Key** and **Value** pair.
   To add more environment variables, repeat this step.

5. Click **Continue**.

### Networking and security

1. In the **Networking and security** section,
   in the **Network** menu, select a network. If you don't
   select a network, your default network is selected.

2. In the **Subnetwork** menu, select a subnetwork.

3. To turn off public internet access,
   clear **Enable public internet access**.

4. To turn off end-user credential access,
   clear **Enable end-user credentials**.

### Finish creating the runtime template

Click **Create** to finish creating the runtime template.

Your runtime template appears in the list on
the **Runtime templates** tab.

### gcloud


Before using any of the command data below,
make the following replacements:

- `DISPLAY_NAME`: the display name of your runtime template.
- `PROJECT_ID`: your project ID.
- `REGION`: the region where you want your runtime template.
- `MACHINE_TYPE`: the [machine type](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt) to use for your runtime.
- `ACCELERATOR_TYPE`: the type of hardware accelerator to use for your runtime.
- `ACCELERATOR_COUNT`: the number of accelerators to use for your runtime.


Execute the

following

command:

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **Note:** Ensure you have initialized the Google Cloud CLI with authentication and a project by running either [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init); or [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) and [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt).

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" \
    --project=PROJECT_ID \
    --region=REGION \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (PowerShell)

> [!NOTE]
> **Note:** Ensure you have initialized the Google Cloud CLI with authentication and a project by running either [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init); or [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) and [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt).

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" `
    --project=PROJECT_ID `
    --region=REGION `
    --machine-type=MACHINE_TYPE `
    --accelerator-type=ACCELERATOR_TYPE `
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (cmd.exe)

> [!NOTE]
> **Note:** Ensure you have initialized the Google Cloud CLI with authentication and a project by running either [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init); or [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) and [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt).

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" ^
    --project=PROJECT_ID ^
    --region=REGION ^
    --machine-type=MACHINE_TYPE ^
    --accelerator-type=ACCELERATOR_TYPE ^
    --accelerator-count=ACCELERATOR_COUNT
```

For more information about the command for creating a
runtime template from the command line, see the [gcloud CLI
documentation](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/create).


### REST


Before using any of the request data,
make the following replacements:

- `REGION`: the region where you want your runtime template.
- `PROJECT_ID`: your project ID.
- `DISPLAY_NAME`: the display name of your runtime template.
- `MACHINE_TYPE`: the [machine type](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt) to use for your runtime.
- `ACCELERATOR_TYPE`: the type of hardware accelerator to use for your runtime.
- `ACCELERATOR_COUNT`: the number of accelerators to use for your runtime.


HTTP method and URL:

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates
```


Request JSON body:

```
{
  "displayName": "DISPLAY_NAME",
  "machineSpec": {
    {
      "machineType": MACHINE_TYPE
      "acceleratorType": ACCELERATOR_TYPE,
      "acceleratorCount": ACCELERATOR_COUNT,
    }
  },
}
```

To send your request, choose one of these options:

#### curl

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


Save the request body in a file named `request.json`,
and execute the following command:

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates"
```

#### PowerShell

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


Save the request body in a file named `request.json`,
and execute the following command:

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates" | Select-Object -Expand Content
```
If successful, the response body contains an instance of [Operation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse.md.txt#Operation).

For more information, see the [`notebookRuntimeTemplates.create` REST API
documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/create).


<br />

## Granting access to the runtime template

After you create a runtime template, you must grant access to it
for a principal to be able to use it. A principal can
[create a runtime](https://docs.cloud.google.com/colab/docs/create-runtime.md.txt)
from a runtime template only when they have the following:

- Access to the runtime template.
- The required permissions for creating runtimes.

## What's next

- Learn more about [runtimes and runtime templates](https://docs.cloud.google.com/colab/docs/runtimes.md.txt).
- Learn how to [create a runtime](https://docs.cloud.google.com/colab/docs/create-runtime.md.txt) based on a runtime template.