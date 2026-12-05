This document describes how to resolve errors that you might encounter when
[using an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt).


Note: To search and filter agent error logs, [use the Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt), select `RESOURCE TYPE` to "Vertex AI Reasoning Engine" and select the corresponding `RESOURCE CONTAINER` value (i.e. the project number) and `REASONING ENGINE ID` value.

## Operation schemas is empty

If your agent returns an empty list from `.operation_schemas()`, it might
be caused by one of the following issues:

### Failure generating a schema during agent creation

**Issue**:

When you deploy your agent, you receive a warning similar to the following:

    WARNING:vertexai.agent_engines:failed to generate schema: issubclass() arg 1 must be a class

**Possible cause**:

This warning might occur if you deploy an agent using the prebuilt
`LangchainAgent` template on a version of `google-cloud-aiplatform` that's
earlier than `1.49.0`. To check which version you're using, run the following
command in the terminal:

```bash
pip show google-cloud-aiplatform
```

**Recommended solution**:

Run the following command in your terminal to update your
`google-cloud-aiplatform` package:

```bash
pip install google-cloud-aiplatform --upgrade
```

After you update your `google-cloud-aiplatform` package, run the following
command to verify that its version is `1.49.0` or later:

```bash
pip show google-cloud-aiplatform
```

If you're in a notebook instance (for example, Jupyter or Colab or Workbench),
you might need to restart your runtime to use the updated package. After you've
verified your version of `google-cloud-aiplatform` is `1.49.0` or later, try to
[deploy your agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt) again.

## `PermissionDenied` error when querying your agent

Your query might fail if you don't have the required permissions.

### Agent Platform extensions permissions

**Issue**

You might receive a `PermissionDenied` error that's similar to the following:

    Permission 'aiplatform.extensions.get' denied on resource
    '//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/extensions/
    {EXTENSION}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
    domain: "aiplatform.googleapis.com"
    metadata {
      key: "permission"
      value: "aiplatform.extensions.get"
    }
    metadata {
      key: "resource"
      value: "projects/{PROJECT_ID}/locations/{LOCATION}/extensions/{EXTENSION}"
    }
    ]

Your agent doesn't have the Agent Platform extensions
permissions. To use Agent Platform extensions with
Agent Runtime, grant the Agent Platform User (`roles/aiplatform.user`)
role to your agent identity service account.
For more information, see
[Set up the identity and permissions for your agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions).

### LLM permissions

**Issue**:

You might receive a `PermissionDenied` error that's similar to the following:

    PermissionDenied: 403 Permission 'aiplatform.endpoints.predict' denied on resource
    '//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/
    google/models/{MODEL}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
    domain: "aiplatform.googleapis.com"
    metadata {
      key: "permission"
      value: "aiplatform.endpoints.predict"
    }
    metadata {
      key: "resource"
      value: "projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL}"
    }
    ]

**Possible cause**:

Your agent identity
[service account](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
might not have the proper permissions to query your large language model (LLM).

**Recommended solution**:

Make sure your service account has the proper Identity and Access Management (IAM)
permissions listed in the error message. An example of an IAM
permission you might be missing is `aiplatform.endpoints.predict`. See
[Set up the identity and permissions for your agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
for more information.

### External Google Cloud services and tools permissions

**Issue**:

Your agent fails with a `403`, `PERMISSION_DENIED` error during container
startup or when answering a query while calling another Google Cloud
service or tool (such as Application Integration,
Integration Connectors, BigQuery, or Cloud Storage).

**Possible cause**:

By default, your agent's runtime identity---whether it uses
[Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) or the
default AI Platform Reasoning Engine Service Agent---only has the default
Agent Runtime permissions. It doesn't automatically include
IAM roles for external Google Cloud services or toolsets
(for example, ADK's `ApplicationIntegrationToolset`). Tools that
fetch connection metadata or schemas during initialization can fail with a
`403` error at container startup before your agent serves traffic.

**Recommended solution**:

- Check your agent's logs in the Logs Explorer to find the missing permission or denied service call.
- Grant the required IAM roles for that service to your agent's [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) or dedicated [custom service
  account](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account) rather than granting broad roles to the shared default service agent. See [Set up the identity and permissions for your agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions) and the external service or tool's documentation for the exact roles needed.

## Request rejected before it reaches your agent

If your request fails before Agent Runtime sends it to your agent, one of
the following issues might be the cause:

### Agent not found

**Issue**:

The request fails with a `404`, `NOT_FOUND` status
(`REASONING_ENGINE_NOT_FOUND`) and a message similar to the following:

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` was not found.

**Possible causes**:

- The project, location, or resource ID in the request is incorrect.
- The agent was deleted.

**Recommended solutions**:

- Compare the resource name in the error message with your deployed agents. See [List deployed
  agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#list).
- Make sure that your client sends the request to the project and region where you deployed the agent.

### Agent isn't active

**Issue**:

The request fails with a `403`, `PERMISSION_DENIED` status
(`REASONING_ENGINE_NOT_ACTIVE`) and a message similar to the following:

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` is not active, so it can't serve requests.

**Possible causes**:

- The agent is still being created.
- The agent failed to be created.
- The agent is being deleted.

**Recommended solutions**:

- If you just created the agent, wait for the creation to finish, and then retry the request.
- If agent creation failed, check the logs linked in the error metadata's `logs_url` field to find the cause. Fix the error and deploy the agent again. See [Troubleshoot deploying an
  agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment).

### Agent has no running instances

**Issue**:

The request fails with a `400`, `FAILED_PRECONDITION` status
(`REASONING_ENGINE_NO_RUNNING_INSTANCES`) and a message similar to the
following:

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` has no running instances because no agent is deployed to it.

**Possible cause**:

The resource exists, but no agent (object, source files, or container image) was
specified for deployment during its creation or update.

**Recommended solution**:

Update the resource with an agent to deploy. See [Update a deployed
agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#update).

### A2A methods not defined

**Issue**:

An A2A request fails with a `400`, `FAILED_PRECONDITION` status
(`REASONING_ENGINE_A2A_NOT_CONFIGURED`) and a message similar to the following:

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` does not define A2A methods, so it can't serve A2A requests.

**Possible cause**:

You sent an A2A request, such as a request for the Agent Card or a message, to
an agent that wasn't built as an A2A agent.

**Recommended solutions**:

- To serve A2A requests, deploy an A2A agent. See [Create an A2A
  agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent).
- To query an agent that isn't an A2A agent, see [Use an
  agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent).

### Request payload is too large

**Issue**:

The request fails with a `400`, `FAILED_PRECONDITION` status
(`REASONING_ENGINE_REQUEST_TOO_LARGE`) or an HTTP `413 Request Entity Too Large`
error, and a message similar to the following:

    The request to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` exceeds the 32 MiB maximum HTTP payload size (about 24 MiB for Base64-encoded files).

**Possible causes**:

- Agent Runtime enforces a fixed 32 MiB maximum HTTP request body size.
- Inline file attachments that are Base64-encoded in JSON expand by roughly 33%, so files larger than about 24 MiB exceed the 32 MiB payload limit.
- In multi-turn conversations, accumulated conversation history and prior attachments sent in the request payload push the total request body past 32 MiB.

> [!NOTE]
> **Note:** Adjusting instance counts, CPU, or memory scaling settings doesn't increase the 32 MiB HTTP request payload limit, and rejected requests don't reach your agent container or produce container logs.

**Recommended solutions**:

- Upload large files to Cloud Storage and pass `gs://` URIs in your request instead of inline Base64-encoded bytes.
- Compress, split, or downscale large attachments before sending them so the total serialized HTTP request body stays under 32 MiB (about 24 MiB of raw files).
- Start a new conversation or trim earlier attachments from the conversation history when multi-turn context grows near the limit.

## Request fails while calling your agent

If your request fails while Agent Runtime calls your agent, one of the
following issues might be the cause:

### Agent didn't finish responding in time

**Issue**:

The request fails with a `400`, `FAILED_PRECONDITION` status
(`REASONING_ENGINE_AGENT_TIMEOUT`) and a message similar to the following:

    The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` did not finish responding before the request timed out.

Agent Runtime called your agent, but the agent didn't finish responding
within the request's time limit.

**Possible causes**:

The agent's work for this request takes too long. Common causes can include the
following:

- Slow model or tool calls.
- Waiting on an external service.
- Long-running code in the agent.

**Recommended solutions**:

- Check the logs linked in the error metadata's `logs_url` field to see where the request spent its time.
- Reduce the agent's work for each request, or speed up the slow dependency. For the maximum timeout of streaming queries, see [Streaming
  responses](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent#streaming-responses).
- Retry the request.

### Agent failed to respond

**Issue**:

The request fails with a `400`, `FAILED_PRECONDITION` status
(`REASONING_ENGINE_AGENT_UNAVAILABLE`) and a message similar to the following:

    The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`, or the environment that runs it, failed to respond: the connection failed or closed early, or it returned a server error (HTTP 5xx).

The connection to your agent failed or closed before a full response arrived,
or your agent or its Google-managed environment returned an HTTP `5xx` status.

> [!NOTE]
> **Note:** If your agent returns an HTTP `5xx` status with a JSON object as the response body, you receive that body in a `Reasoning Engine Execution failed` error instead. See [Reasoning Engine Execution failed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#execution-failed).

**Possible causes**:

- An uncaught exception in the agent's code.
- The agent's container crashed or restarted while handling the request. For example, the container ran out of memory.
- The agent's container wasn't accepting connections.
- No instance of the agent was available to serve the request.

**Recommended solutions**:

- Check the logs linked in the error metadata's `logs_url` field for an uncaught exception, crash, or restart around the time of the request.
- Fix the error and deploy the agent again. See [Update a deployed
  agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#update).
- If the container ran out of memory, reduce the agent's memory use or raise its memory limit. See [Define customized resource
  controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#customized-resource-controls).
- Retry the request.

### Internal timeout while calling the agent

**Issue**:

The request fails with a `500`, `INTERNAL` status
(`REASONING_ENGINE_INTERNAL_TIMEOUT`) and a message similar to the following:

    An internal timeout occurred while calling the agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`. The agent did not cause this error.

**Possible cause**:

A timeout occurred inside Agent Runtime. Your agent didn't cause this error.

**Recommended solutions**:

- Retry the request.
- If the error persists, see [Getting help for
  agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support).

## Reasoning Engine Execution failed

If you receive the error message "Reasoning Engine Execution failed" when querying
your agent, it might be due to one of the issues that's described in this section.

### Invalid inputs to `.query()`

**Issue**:

You might receive a `FailedPrecondition` error that's similar to the following:

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"Invalid request: `{'query': ...}`"}

**Possible cause**:

This error occurs when you specify the inputs to the query as
positional arguments instead of keyword arguments. For example, you call
`agent.query(query_str)` instead of `agent.query(input=query_str)`.

**Recommended solution**:

When querying an instance of a reasoning engine that has been deployed, specify
all inputs as keyword arguments.

### Out of Gemini model quota

**Issue**:

You might receive an error that's similar to one of the following, which
indicates the error is raised from the call to Gemini:

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.ResourceExhausted: 429 Unable to submit request because the service is temporarily out of capacity. Try again later."}

or, a different error message:

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.InternalServerError: 500 Internal error occurred."}

**Possible cause**:

This might happen if you have sent too many requests recently and you have used up the Gemini model quota.

**Recommended solution**:

Follow [Gemini model quota management process](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt) to increase quota.
Alternatively, rate limit your tests and try again later.

### Incorrect Reasoning Engine ID

**Issue**:

You might receive an error that
Reasoning Engine Execution failed with a detail of `Not Found`.

**Possible cause**:

This error can occur if you use an incorrect Reasoning Engine ID when you query
your agent.

**Recommended solution**:

Verify that you are using the correct Reasoning Engine ID for your agent.

## Support resources

If your problem is still not resolved, refer to our [support guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt) to get help.