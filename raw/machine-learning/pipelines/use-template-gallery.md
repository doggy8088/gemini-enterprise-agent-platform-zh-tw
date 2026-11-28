The Gemini Enterprise Agent Platform Pipelines **Template Gallery** contains Google-authored and components, which you can use to create pipeline runs or embed in your own pipelines.

> [!NOTE]
> **Note:** The **Template Gallery** contains pipeline templates and components that are generally available (GA) as well as templates in preview. To understand the terms of service of each template, refer to its associated documentation. For more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).

![Shows the Template Gallery page containing Google-authored pipeline templates for Tabular Workflows](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/vertex-ai-pipelines-template-gallery.png)

## Create a pipeline run from the Template Gallery

Use the following instructions to create a pipeline run from a Google-authored template from the **Template Gallery** . Alternatively, you can create your own custom pipeline template and then create a pipeline run based on it. For more information about creating and using a custom pipeline template, see [Create, upload, and use a pipeline template](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template.md.txt).

### Console

> [!NOTE]
> **Note:** These instructions describe how to create a pipeline run using the default interface of the **Create pipeline run** page, which includes the **Run details** and the **Runtime configuration** sections. For some templates from the **Template gallery** , this page has additional sections. For example, the **AutoML for Tabular Classification / Regression** template also includes the **Training Method** , **Training options** , and **Compute and pricing** sections.

Use the following instructions to create a pipeline run from the **Template Gallery**:

1. In the Google Cloud console, in the **Agent Platform** section, go
   to the **Template Gallery** tab on the **Pipelines** page.

   [Go to Template Gallery](https://console.cloud.google.com/agent-platform/pipelines/vertex-ai-templates)
2. Optional: To filter the list of pipeline templates, in the left pane,
   select the filter criteria. For example, to show only pipeline templates,
   select **Templates** under **Type**.

3. On the card corresponding to the template that you want to use, click
   **Create run** to open the **Create pipeline run** page.

4. In the **Run details** section, do the following:

   1. Optional: Modify the default **Run name** that uniquely identifies the pipeline run.

      1. Optional: To schedule recurring pipeline runs, specify the **Run schedule**, as follows:

          1. Select **Recurring**.

          1. Under **Start time**, specify when the schedule becomes active.

              * To schedule the first run to occur immediately after schedule creation, select **Immediately**.

              * To schedule the first run to occur at a specific time and date, select **On**.

          1. In the **Frequency** field, specify the frequency to schedule and execute the
          pipeline runs, using a cron schedule expression based on
          [unix-cron](https://man7.org/linux/man-pages/man5/crontab.5.html).

          1. Under **Ends**, specify when the schedule ends.

              * To indicate that the schedule creates pipeline runs indefinitely, select **Never**.

              * To indicate that the schedule ends on a specific date and time, select **On**, and specify the end date and time for the schedule.

          1. Optional: To specify that the pipeline run uses a custom service account,
          Customer-managed encryption keys (CMEK), or a peered VPC network, click
          **Advanced options**, and then follow these instructions:

              *  To specify a service account, select a service account from the
                **Service account** drop-down list.

                  If you don't specify a service account,
                  Agent Platform Pipelines runs your pipeline using the default
                  Compute Engine service account.

                  Learn more about [configuring a service account for use with
                  Agent Platform Pipelines](/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account).

              *  To use a CMEK, select **Use a customer-managed encryption key**. The **Select a customer-managed key** drop-down list appears. In the **Select a customer-managed key** drop-down list, select the key that you want to use.

              *  To use a peered VPC network in this pipeline run, enter the VPC
              network name in the **Peered VPC network** box.

      1. Click **Continue**.

1. In the **Runtime configuration** section, configure the pipeline run, as follows:

   1. Under **Cloud storage location** , click **Browse** to select the
      Cloud Storage bucket for storing the pipeline output artifacts,
      and then click **Select**.

   2. Optional: To configure the failure policy and the cache for the pipeline
      run, click **Advanced options**, and then use the following instructions:

      - Under **Failure policy** , specify the failure policy for the entire
        pipeline. [Learn more about pipeline failure policies.](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-failure-policy.md.txt)

        - To configure the pipeline to continue scheduling tasks after one task
          fails, select **Run all steps to completion**. This option is selected,
          by default.

        - To configure the pipeline to fail after one task fails, select
          **Fail this run as soon as one step fails**.

      - Under **Caching configuration**, specify the cache configuration for the
        entire pipeline.

        - To use the task-level cache configuration for task in the pipeline,
          select **Do not override task-level cache configuration**.

        - To turn on caching for all the tasks in the pipeline and override any
          task-level cache configuration, select
          **Enable read from cache for all steps (fastest)**.

        - To turn off caching for all the tasks in the pipeline and override any
          task-level cache configuration, select
          **Disable read from cache for all steps (fastest)**.

   3. Optional: If your pipeline has parameters, under **Pipeline parameters**, specify
      your pipeline run parameters.

2. To create your pipeline run, click **Submit**.