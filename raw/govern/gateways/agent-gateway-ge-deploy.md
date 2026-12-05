This page describes how to route Gemini Enterprise traffic
through Agent Gateway. Agent Gateway is a central
networking and security component of the
Gemini Enterprise Agent Platform ecosystem. It provides secure and
governed connectivity for all agentic interactions, whether they occur between
agents and tools or among agents themselves.

## Before you begin

- Make sure you are familiar with [Gemini Enterprise concepts](https://docs.cloud.google.com/gemini/enterprise/docs/concepts.md.txt).
- Learn about [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt). Note that Agent Gateway only supports Gemini Enterprise in Agent-to-Anywhere (egress) mode. Ingress traffic isn't supported.
- Deploy a Gemini Enterprise app (also referred to as engine). The procedure on this page assumes that you already have an app deployed. For details, see [Create an app](https://docs.cloud.google.com/gemini/enterprise/docs/create-app.md.txt).

## Plan your location and Agent Registry mappings

Before you deploy your Agent Gateway, pick the region where you
deploy the gateway and the Agent Registry where you register
your resources. Note the following requirements:

- **Location mapping:** Deploy the Agent Gateway in the specific
  region that corresponds to your Gemini Enterprise app's
  location to ensure proper routing.

- **Registry mapping:** Associate your Agent Gateway with the
  regional Agent Registry instance in the same project and region
  as the gateway. See [Plan your Agent Gateway
  deployment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#plan-agw)
  for more guidance on deployment patterns.

| Gemini Enterprise app location | Required Agent Gateway region | Required Agent Registry instance for Agent Gateway |
|---|---|---|
| `global` | `us-central1` | `us-central1` (`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/us-central1`) |
| `us` | `us-central1` | `us-central1` (`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/us-central1`) |
| `eu` | `europe-west1` | `europe-west1` (`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/europe-west1`) |
[**Table:** Gemini Enterprise app location and Agent Registry mappings]

If your Gemini Enterprise app and Agent Gateway
are in different projects, see [Connect Gemini Enterprise to a
cross-project Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration).

## Route Gemini Enterprise traffic through Agent Gateway

> [!IMPORTANT]
> **Important:** Setting a default egress Agent Gateway on your app doesn't route all Gemini Enterprise traffic through the gateway.

The gateway routes query-time traffic from your app to the following resources:

- MCP servers and A2A agents that you import from Agent Registry, as described later in this procedure.
- Custom MCP servers that you configure to use Agent Gateway VPC egress. For more information, see [Prerequisites to set up a custom MCP server data store with VPC connectivity](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-vpc-custom-mcp-server.md.txt).
- Action connectors that are backed by Agent Registry.

The gateway doesn't route the following traffic:

- Traffic to custom MCP servers that you connect by URL without Agent Gateway VPC egress.
- Traffic to A2A agents that you didn't import from Agent Registry.
- Generative model inference calls, data store retrieval, built-in assistant tools, and connector ingestion traffic.

You can secure the traffic that the gateway routes by using authorization
policies.

To route Gemini Enterprise traffic through
Agent Gateway, perform the following steps:

1. Create an Agent Gateway resource and ensure that you adhere to
   the region and registry you selected in the previous section. For
   instructions, see [Set up
   Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway).

   Verify your gateway configuration. Use the Network Services API to retrieve your
   Agent Gateway configuration and inspect the settings.

   ```
   curl -X GET \
   -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
   "https://networkservices.googleapis.com/v1/projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
   ```

   Here is an example output for a properly configured gateway:

   ```json
   {
     "name": "projects/my-ge-project/locations/us-central1/agentGateways/my-egress-gateway",
     "description": "A full configuration for Agent Gateway for Gemini Enterprise egress",
     "googleManaged": {
       "governedAccessPath": "AGENT_TO_ANYWHERE"
     },
     "protocols": [
       "MCP"
     ],
     "registries": [
       "//agentregistry.googleapis.com/projects/my-ge-project/locations/us-central1"
     ]
   }
   ```
2. Bind the gateway to your Gemini Enterprise app by using the
   `UpdateEngine` API. Note that completing this step immediately routes all
   existing agent traffic through the specified Agent Gateway.

   ### Console

   1. In the Google Cloud console, go to the **Gemini Enterprise** page.

      [Gemini Enterprise](https://console.cloud.google.com/gemini-enterprise/)
   2. Click the name of the app that you want to associate with an
      Agent Gateway.

   3. Click **Security**.

   4. On the **Configuration** tab, under **Agent Gateway
      configuration** , enter the full resource name for the gateway. Use the
      format:
      `projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME`.

   5. Click **Save**.

   ### REST

   1. Use the following request to update your app.

      ```bash
      curl -X PATCH \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json" \
      -H "X-Goog-User-Project: PROJECT_ID" \
      -d '{
        "agentGatewaySetting": {
          "defaultEgressAgentGateway": {
            "name": "projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
          }
        }
      }' \
      "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID?updateMask=agentGatewaySetting.defaultEgressAgentGateway.name"
      ```

      Replace the following:
      - `PROJECT_ID`: the project ID.
      - `AGENT_GATEWAY_REGION`: the region of the Agent Gateway.
      - `AGENT_GATEWAY_NAME`: the name of the Agent Gateway.
      - `ENDPOINT_LOCATION`: the multi-region prefix for the API endpoint that matches `GE_APP_LOCATION`. Specify `global`, `us`, or `eu`. For example, `eu` apps use `eu-discoveryengine.googleapis.com`. For `global` apps, `discoveryengine.googleapis.com` without a prefix is also supported.
      - `PROJECT_NUMBER`: the project number.
      - `GE_APP_LOCATION`: the location of the Gemini Enterprise app. Specify `global`, `us`, or `eu`.
      - `GE_APP_ID`: the ID of the Gemini Enterprise app.
   2. To verify the app configuration, use the following command to retrieve
      your configuration and inspect the settings:

      ```
      curl -s -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      -H "X-Goog-User-Project: PROJECT_ID" \
      -H "Content-Type: application/json" \
      "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID" \
      | jq '{name: .name, displayName: .displayName, agentGatewaySetting: .agentGatewaySetting}'
      ```

      Replace the following:
      - `PROJECT_ID`: the project ID.
      - `ENDPOINT_LOCATION`: the multi-region prefix for the API endpoint that matches `GE_APP_LOCATION`. Specify `global`, `us`, or `eu`.
      - `PROJECT_NUMBER`: the project number.
      - `GE_APP_LOCATION`: the location of the Gemini Enterprise app. Specify `global`, `us`, or `eu`.
      - `GE_APP_ID`: the ID of the Gemini Enterprise app.

      Here is an example output for a properly configured app:

      ```
      {
      "name": "projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID",
      "displayName": "GE_APP_ID",
      "agentGatewaySetting": {
        "defaultEgressAgentGateway": {
          "name": "projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
        }
      }
      }
      ```
3. While egress governance is now enabled for your
   Gemini Enterprise app, your app does not automatically know
   which external resources on the Agent Registry it can interact with.

   You must explicitly import the chosen agents, endpoints, and MCP servers into
   your Gemini Enterprise app. The imported resource must be
   referenced using its exact registry-based resource name. For instructions,
   see the following guides:
   - [Import MCP servers from
     Agent Registry](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/import-govern-mcp-server-agent-registry)
   - [Import A2A agents from
     Agent Registry](https://docs.cloud.google.com/gemini/enterprise/docs/import-govern-agent-registry).
4. To verify that egress is functioning correctly, perform the following steps:

   1. Open the Gemini Enterprise web application.
   2. Submit a query designed to trigger an external tool (for example, "Give me a list of recent issues from GitHub").
   3. Monitor the execution to ensure the response is successfully retrieved. Behind the scenes, the Gemini Enterprise agent packages the request, routes it through your Agent Gateway (which enforces any configured authorization policies), and retrieves the response from the destination.

## Connect Gemini Enterprise to a cross-project Agent Gateway

Platform teams often host a central Agent Gateway and
Agent Registry in a governance project while application teams
run Gemini Enterprise apps in separate consumer projects.

Use this procedure to bind a Gemini Enterprise app in one project
(`GE_PROJECT_ID`) to an Agent Gateway in
another project (`AGENT_GATEWAY_PROJECT_ID`). Before you
begin, deploy the Agent Gateway in the region matching your app's
location (`us-central1` for `global` or `us` apps; `europe-west1` for `eu`
apps), as described in [Plan your location and Agent Registry
mappings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw) and [Set up
Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway).

### Configure cross-project binding

1. **Grant cross-project Identity and Access Management (IAM) roles on the gateway project**

   Grant the Gemini Enterprise project's
   Discovery Engine service agent permissions to read and bind to the
   gateway and its Agent Registry (`roles/networkservices.viewer`,
   `roles/agentregistry.viewer`, and `networkservices.agentGateways.use`, which
   is included in `roles/compute.networkUser` or a custom role):

   ```bash
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/networkservices.viewer"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/compute.networkUser"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/agentregistry.viewer"
   ```

   Grant the Gemini Enterprise workload identity principal set
   access to the gateway project's Agent Registry (and, if your
   gateway uses Model Armor or Sensitive Data Protection, grant
   `roles/modelarmor.user` and `roles/dlp.user`):

   ```bash
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/agentregistry.viewer"

   # Optional: required only if your gateway uses Model Armor or Sensitive Data Protection
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/modelarmor.user"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/dlp.user"
   ```

   Replace the following:
   - `AGENT_GATEWAY_PROJECT_ID`: the project ID hosting the Agent Gateway.
   - `GE_PROJECT_NUMBER`: the project number hosting your Gemini Enterprise app.
   - `ORGANIZATION_ID`: your organization ID.

   If your gateway delegates authorization to an Identity-Aware Proxy (IAP)
   authorization extension, also authorize this principal set with
   `iap.googleapis.com/resources.egressViaIAP` in an IAM
   Unified Access Policy (UAP) (or grant `roles/iap.egressor` for legacy
   V1 policies). See [Create IAM agent
   policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap) and [Delegate
   authorization using
   Service Extensions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization).

   Wait about 60 seconds for IAM changes to propagate before
   continuing.
2. **Bind the Gemini Enterprise app to the cross-project gateway**

   When binding a Gemini Enterprise app to a gateway in another
   project, `UpdateEngine` rejects gateways that already list registries from
   another project. Temporarily clear `registries` on the gateway, bind the app,
   and then restore `registries`:

   > [!CAUTION]
   > **Caution:** Temporarily clearing `registries` pauses registry-based governance for other workloads sharing this gateway until you restore `registries` in the final command below. If you manage this gateway with Terraform or another automation tool, pause automated reconciliation during this window.

   ```bash
   # 1. Clear registries on the central gateway (skip if the gateway has no registries yet)
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    -d '{"registries": []}' \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME?updateMask=registries"

   # 2. Bind the Gemini Enterprise app cross-project to the gateway
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: GE_PROJECT_ID" \
    -d '{
      "agentGatewaySetting": {
        "defaultEgressAgentGateway": {
          "name": "projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
        }
      }
    }' \
    "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/GE_PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID?updateMask=agentGatewaySetting.defaultEgressAgentGateway.name"

   # 3. Restore registries on the central gateway
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    -d '{
      "registries": [
        "//agentregistry.googleapis.com/projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/AGENT_GATEWAY_REGION"
      ]
    }' \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME?updateMask=registries"
   ```

   Replace the following:
   - `AGENT_GATEWAY_PROJECT_NUMBER`: the gateway project number.
   - `AGENT_GATEWAY_REGION`: the region for both the gateway and its single regional Agent Registry instance (`us-central1` for `global` or `us` apps; `europe-west1` for `eu` apps, as listed in [Plan your location and Agent Registry
     mappings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)). Keep only one registry configured on the gateway. If an `eu` app imports `REGISTRY_MCP` connectors, use `locations/global` instead of `locations/europe-west1` as that single registry, because `global` is accepted by both Agent Gateway and Discovery Engine connector validation.
   - `AGENT_GATEWAY_NAME`: the gateway name.
   - `GE_PROJECT_ID`, `ENDPOINT_LOCATION`, `GE_APP_LOCATION`, and `GE_APP_ID`: your Gemini Enterprise project ID, API endpoint prefix (`global`, `us`, or `eu`), app location, and app ID.

   > [!WARNING]
   > **Warning:** If you unlink and re-link the gateway later while `registries` is populated on the gateway, `UpdateEngine` fails with HTTP `400
   > FAILED_PRECONDITION`. Clear `registries` on the gateway first, re-link the app, and then restore `registries`.

3. **Opt custom connectors into cross-project gateway egress**

   When creating a custom MCP data connector with `:setUpDataConnector` for a
   resource in the gateway project's Agent Registry, set
   `use_agent_gateway_egress` to `true` in `actionConfig.actionParams`:

   ```json
   "actionConfig": {
    "isActionConfigured": true,
    "createBapConnection": true,
    "actionParams": {
      "auth_type": "NO_AUTH",
      "instance_uri": "MCP_SERVER_URL",
      "mcp_server_source": "REGISTRY_MCP",
      "registry_mcp_server_name": "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGISTRY_LOCATION/mcpServers/MCP_SERVER_ID",
      "use_agent_gateway_egress": true,
      "agent_gateway_engine": "projects/GE_PROJECT_ID/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID"
    }
   }
   ```

   Replace `MCP_SERVER_URL`,
   `REGISTRY_LOCATION` (matching the gateway's single
   registry: `us-central1` for `global` and `us` apps; `global` for `eu` apps
   to satisfy both Agent Gateway and Discovery Engine
   connector validation), and `MCP_SERVER_ID` with the
   values for the target resource in the gateway project's
   Agent Registry.
   Setting `agent_gateway_engine` during `:setUpDataConnector` automatically
   links the created data store to that Gemini Enterprise app.
   To enable gateway egress on an already-linked connector, call
   `PATCH .../dataConnector?updateMask=actionConfig.actionParams` with
   `use_agent_gateway_egress` set to `true`; updates preserve the existing
   `mcp_server_source` and `registry_mcp_server_name` and don't re-link the
   connector to a different app. For full import instructions, see
   [Import MCP servers from
   Agent Registry](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/import-govern-mcp-server-agent-registry)
   and [Import A2A agents from
   Agent Registry](https://docs.cloud.google.com/gemini/enterprise/docs/import-govern-agent-registry).

### Validate cross-project binding and traffic

1. **Verify the cross-project app binding**

   Inspect the Gemini Enterprise app and confirm that
   `agentGatewaySetting.defaultEgressAgentGateway.name` references the gateway
   in the gateway project:

   ```bash
   curl -sS -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "X-Goog-User-Project: GE_PROJECT_ID" \
    "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/GE_PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID" \
    | jq '{name: .name, displayName: .displayName, agentGatewaySetting: .agentGatewaySetting}'
   ```
2. **Verify restored gateway registries**

   Confirm that `registries` is populated on the central gateway:

   ```bash
   curl -sS -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME" \
    | jq '{name: .name, registries: .registries}'
   ```
3. **Verify cross-project egress traffic**

   Open the Gemini Enterprise web application, send a query that
   invokes an imported tool or agent, and check Agent Gateway
   request logs in the gateway project:

   ```bash
   gcloud logging read \
    'logName:"networkservices.googleapis.com%2Fgateway_requests"' \
    --project="AGENT_GATEWAY_PROJECT_ID" \
    --freshness="30m" \
    --limit=10 \
    --format="table(timestamp,httpRequest.status,jsonPayload.agentGatewayInfo.mcpInfo.method,jsonPayload.authzPolicyInfo.result)"
   ```

   Confirm that requests return HTTP `200` and `authzPolicyInfo.result` is
   `ALLOWED`.

### Troubleshoot cross-project binding

| Symptom | Cause | Resolution |
|---|---|---|
| `UpdateEngine` fails with HTTP `400 FAILED_PRECONDITION`. | The gateway already lists a cross-project registry at link time. | Clear `registries` on the gateway, call `UpdateEngine` to bind the app, and then restore `registries`. |
| Gateway binding or registry discovery fails with HTTP `403`. | The Discovery Engine service agent lacks `roles/networkservices.viewer`, `roles/agentregistry.viewer`, or `networkservices.agentGateways.use` on the gateway project. | Grant the roles in Step 1 to `service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com` on the gateway project and wait 60 seconds. |
| Gateway logs show HTTP `403` at query time. | The gateway's authorization policy or IAP UAP doesn't authorize the cross-project Gemini Enterprise workload identity principal set. | Authorize `principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER` in your gateway policy or UAP. |
[**Table:** Common cross-project Gemini Enterprise binding issues]

## Restrict Gemini Enterprise binding to approved Agent Gateways

You can create custom organization policy constraints to restrict whether
a Gemini Enterprise app can bind to any or all
Agent Gateways.

### Create custom organization policy constraints

This example creates a custom constraint that blocks all bindings between
Gemini Enterprise apps and Agent Gateways.

### Agent-to-Anywhere

1. To define a custom constraint for Agent-to-Anywhere mode (egress), create a
   file named `constraint-agent-gateway-egress.yaml`.

   The following example shows you how to enforce strict network isolation by
   disallowing any bindings. The `condition` field specifies that the
   operation is denied if an Agent Gateway resource is
   specified (field is present and not empty).

   <br />

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.disallowGeminiEnterpriseAgentGatewayBinding
   resource_types:



   - discoveryengine.googleapis.com/Engine
     condition: >-
     has(resource.agentGatewaySetting.defaultEgressAgentGateway.name) &&
     resource.agentGatewaySetting.defaultEgressAgentGateway.name != ''
     actionType: DENY
     displayName: "Disallow all Agent Gateway Bindings for Discovery Engines"
     description: "To enforce strict network isolation, Discovery Engines are not permitted to bind to any Agent Gateway."
   ```
2. Replace the following:
   - <var translate="no">ORGANIZATION_ID</var>: your organization ID.
   - <var translate="no">PROJECT_ID</var>: your project ID.
   - <var translate="no">REGION</var>: the region where the gateway was created.
   - <var translate="no">AGENT_GATEWAY_NAME</var>: your gateway name.
3. Apply the custom constraint.

   ```
   gcloud org-policies set-custom-constraint EGRESS_CONSTRAINT_PATH
   ```

   Replace <var translate="no">EGRESS_CONSTRAINT_PATH</var> with the full path to the custom
   constraint file created in the previous step.
4. Create the organization policy to enforce the constraint. To define the
   organization policy, create a policy YAML file named
   `policy-agent-gateway-egress.yaml`. In this example we enforce this
   constraint at the project level but you might also set this at the
   organization or folder level.

   <br />

   ```yaml
   name: projects/PROJECT_ID/policies/custom.disallowGeminiEnterpriseAgentGatewayBinding
   spec:
   rules:



   - enforce: true
   ```
5. Replace `PROJECT_ID` with your project ID.
6. Enforce the organization policy.

   ```
   gcloud org-policies set-policy EGRESS_POLICY_PATH
   ```

   Replace <var translate="no">EGRESS_POLICY_PATH</var> with the full path to the organization policy
   YAML file created in the previous step. The policy requires up to 15 minutes
   to take effect.

For more information about how to use custom organization policy constraints,
see [Create custom constraints](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt).

## What's next

Codelab

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


Learn how to govern agentic workloads with Agent Gateway on Gemini Enterprise Agent Platform.

Guide

### [Delegate authorization for Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


Learn how to delegate authorization for Agent Gateway to IAP, Model Armor, or your own custom authorization service.

Guide

### [Manage Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


Learn how to view, update, disassociate, and delete Agent Gateway resources.

Guide

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


Learn how to monitor Agent Gateway.

Troubleshooting

### [Troubleshoot Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


Learn how to troubleshoot Agent Gateway connectivity.