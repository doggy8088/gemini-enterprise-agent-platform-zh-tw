This guide helps you debug and troubleshoot connectivity issues with the
Gemini Enterprise Agent Platform, especially when you use
Agent Gateway, agent identity, Identity and Access Management (IAM)
policies, and delegated authorization with Service Extensions.

If deploying or updating your agent fails before it starts, see [Troubleshoot
deploying an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment). If binding a
gateway fails, see [Agent Gateway binding
errors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-binding-errors).

## Troubleshoot using the Agent Platform Troubleshooting skill

To diagnose connectivity, authorization, and startup issues interactively with
an AI coding assistant, you can install the
[`agent-platform-troubleshooting`](https://github.com/google/skills/tree/main/skills/cloud/agent-platform-troubleshooting)
skill from the Google Cloud Agent Skills repository.

This skill equips AI agents with domain-specific diagnostic playbooks, log
filters, and resolution steps across the
Agent Platform stack, including:

- **Agent Gateway egress denials** : Diagnosing `403 Forbidden` errors intercepted by the gateway and verifying IAP authorization decisions.
- **Agent Runtime startup failures** : Identifying missing roles (such as `roles/browser` or `resourcemanager.projects.get`) and bootstrap exceptions.
- **Agent Registry destination issues**: Verifying service entries, endpoint interfaces, and consolidated Google APIs configurations.
- **IAM access policies**: Validating Unified Access Policy (UAP) bindings, condition expressions, and Principal Access Boundary (PAB) scoping.
- **Container trust**: Diagnosing TLS certificate and handshake errors for custom containers (BYOC) or private Certificate Authorities (CAs).

To install the skill in your agent environment, run the following command:

```
npx skills add https://github.com/google/skills --skill agent-platform-troubleshooting
```

## Egress request flow

Agent Platform adopts a *default-deny* policy
for all outgoing traffic. For an agent to connect to external resources, you
must explicitly allow access at every network and identity layer. When
Agent Gateway is enabled, the gateway intercepts all requests
from the agent and applies the configured policies.

For a request to succeed, it must meet all of the following conditions:

- **IAM Access policy** : The *agent identity* assigned to the agent must be granted the `iap.resources.egressViaIAP` permission on the destination resource, directly or through a principal set. For details, see [Create IAM agent
  policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap). Learn how to [Troubleshoot IAP
  policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap).
- **Agent Registry** : Registering destinations in Agent Registry is recommended to enforce granular, per-resource access policies and tool-level controls. If the agent is trying to reach a destination that isn't registered, you must grant the `iap.resources.egressViaIAP` permission to the agent identity by configuring a policy for an [unregistered
  endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap).
- **Agent Gateway**: The gateway must be associated with an authorization policy that explicitly targets it. By default, the gateway uses IAP and Model Armor to secure requests.
- **Delegated authorization with Service Extensions**: You can delegate authorization decisions to a custom authorization engine by using Service Extensions. Depending on the configured authorization policy, one or more of these authorization engines will allow or deny the request.

## Common issues

Review these common issues and their solutions when troubleshooting
Agent Gateway.

### Errors during Agent Runtime startup

If your Agent Runtime instances fail to start or deploy then it might mean
that either IAP is blocking internal traffic or your agent lacks
the basic roles it needs to initialize.

1. **Confirm that IAP isn't blocking calls to internal
   services**

   **Symptom** : `403 Forbidden` errors during startup.

   **Cause** : Agent Gateway uses a *default deny* policy for all
   traffic. Therefore, when IAP is in enforcement mode, it
   blocks calls even to internal services (such as `aiplatform` or `logging`)
   unless they are registered and the agent has the required IAM
   permissions.

   **Fix** : Temporarily switch IAP to dry-run mode to see which
   connections are failing without blocking startup, or query Cloud Logging
   to identify the exact blocked hostnames. After you identify the target
   service hostnames, register them in Agent Registry and grant
   the `iap.resources.egressViaIAP` permission to the agent.

   To find specific blocked hostnames using Cloud Logging, run the following
   query in the Logs Explorer:

   ```
   resource.type="networkservices.googleapis.com/Gateway"
   resource.labels.gateway_type="SECURE_WEB_GATEWAY"
   httpRequest.status=403
   ```

   Examine the `httpRequest.requestUrl` or `jsonPayload.authzPolicyInfo` fields
   in the results to find the destination hostnames.

   Common internal services that may require registration during startup
   include:
   - Agent Platform (Reasoning Engine and Agent Platform Sessions): `https://REGION-aiplatform.mtls.googleapis.com`
   - Resource Manager: `https://cloudresourcemanager.mtls.googleapis.com` and `https://cloudresourcemanager.mtls.googleapis.com/`
   - Google Cloud Observability (if enabled): `https://telemetry.mtls.googleapis.com/`
   - Cloud Logging (if enabled): `https://logging.googleapis.com/`
   - Cloud Monitoring: `https://monitoring.googleapis.com/` and `https://monitoring.mtls.googleapis.com/`
   - Cloud Trace: `https://cloudtrace.googleapis.com/` and `https://cloudtrace.mtls.googleapis.com/`
   - Secret Manager: `https://secretmanager.googleapis.com/` and `https://secretmanager.mtls.googleapis.com/`
2. **Confirm that the agent identity has the required basic roles**

   **Symptoms** : In the `aiplatform.googleapis.com/reasoning_engine_stderr` logs,
   you see errors such as `google.api_core.exceptions.Unknown: None` or `Failed
   to convert project number to project ID`. The error appears during Reasoning
   Engine startup.

   **Cause** . The agent identity lacks the `resourcemanager.projects.get`
   permission required to resolve the project name during initialization.

   **Fix**. Ensure that the agent identity (or its principal set) has the
   permissions required to read its own runtime configuration. The following
   roles are required:
   - `roles/aiplatform.agentDefaultAccess`: Default agent role.
   - `roles/aiplatform.user`: Required to run the agent.
   - `roles/agentregistry.viewer`: Required to view registered resources.
   - `roles/logging.logWriter` and `roles/monitoring.metricWriter`: Required for observability.
   - `roles/browser`: Required to run `resourcemanager.projects.get` during SDK initialization.

   To verify the roles assigned to the agent identity, run the following
   command:

   ```
   gcloud projects get-iam-policy PROJECT_ID \
     --flatten="bindings[].members" \
     --filter="bindings.members:AGENT_IDENTITY_PRINCIPAL"
   ```

   Replace the following:
   - `PROJECT_ID`: Your Google Cloud project ID.
   - `AGENT_IDENTITY_PRINCIPAL`: The agent identity principal. Uses the format: `principal://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

   To learn how to grant roles, see [Use Agent Identity with
   Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity).

### `403 Forbidden` errors

If you encounter a `403 Forbidden` error, confirm that it is related to
Agent Gateway egress. Here is a sample egress error message:

```json
{"code": 403, "message": "403 Forbidden. {'message': 'Egress request is not authorized.', 'status': 'Forbidden'}"}
```

Query the agent logs in Logging to find the specific failing
calls:

```
resource.type="aiplatform.googleapis.com/ReasoningEngine"
resource.labels.location="LOCATION"
resource.labels.reasoning_engine_id="AGENT_ID"
textPayload:"403"
```

Replace the following:

- `LOCATION`: The region where the agent is deployed, for example, `us-central1`.
- `AGENT_ID`: The ID of the agent (Reasoning Engine).

Look for the `Egress request is not authorized` message in the log entry's
`textPayload`. If the 403 error contains different text, then the destination
service might be rejecting the call directly, rather than
Agent Gateway.

You can also view egress traffic logs, including `403` denials, by using the
built-in [observability
dashboard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard).

### Self-signed or private CA destinations fail to connect

- **Symptom:** The agent fails to connect to destinations that present self-signed or private CA-issued certificates.
- **Cause:** By default, Agent Gateway only trusts certificates issued by publicly trusted CAs. Connecting to destinations that use private CAs or self-signed certificates requires additional configuration.
- **Mitigation:** To connect to destinations using private CAs or self-signed certificates, you must configure custom TLS trust anchors by using the `tlsConfig` setting in an [agent connectivity
  template](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#tls-certificate-requirements). If your agents also connect to Google Cloud APIs (`*.googleapis.com`) or other public HTTPS endpoints, ensure that `additionalRoots` is set to `PUBLICLY_TRUSTED_ROOTS` in `tlsConfig`. If you update `tlsConfig` settings, you must bind a new connectivity template (or unbind and rebind the template) because Agent Gateway doesn't automatically pick up in-place `tlsConfig` changes on an attached template.

### Agent deployed with custom container (BYOC) fails to connect to Agent Gateway

- **Symptom:** The [BYOC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#byoc) agent fails to establish connections when routed through Agent Gateway. Logs might show TLS handshake or certificate verification errors.
- **Cause:** The agent's custom container does not trust the Agent Gateway's certificate authority.
- **Fix:** Ensure you have added the Agent Gateway's root certificate to your container's CA store. See [Configure custom container
  (BYOC) agents for
  Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#configure-byoc).

### Policy binding fails or mimics a governance denial

- **Symptom:** Policy binding configurations fail, you are prompted interactively for an `etag` when binding policies, or requests fail with a false governance denial error (such as "unregistered destination correctly rejected").
- **Cause:** The Identity-Aware Proxy API (`iap.googleapis.com`) is disabled in your project.
- **Fix:** Enable the IAP API.

### Failures when managing Agent Gateway with Workforce Identity Federation

You might encounter this issue if you manage Agent Gateway in the
Google Cloud console or use gcloud CLI when authenticated with
Workforce Identity Federation (WIF).

The console displays generic loading or creation errors, such as the following:

- "There was an error while loading..."
- "The server was not able to fulfill your request"
- "Failed to create agent gateway"
- "Failed to load"

Additionally, `gcloud` commands (such as `gcloud network-services agent-gateways
import`) might return an internal error, such as `error 13: an internal error
has occurred`.

To resolve this issue, authenticate with a standard Google Account managed
through Cloud Identity or Google Workspace that has the required permissions,
such as `roles/networkservices.admin`.

Federated identities have limited support across Agent Platform
Governance and Gateway services in Preview. Granting broader IAM
roles to a federated principal doesn't resolve the issue.

## Debugging workflow

If any of the conditions described in the [Egress request flow
section](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#request-flow) are missing, your requests might get blocked.

### Review the IAP decision

To narrow your log search to IAP egress decisions, run the
following query in Logging:

```
protoPayload.serviceName="iap.googleapis.com"
protoPayload.authorizationInfo.permission="iap.resources.egressViaIAP"
protoPayload.metadata.mcp_attributes.base_protocol_method="true"
```

If you don't see a matching IAP log entry at all, then the
gateway might have denied the request before IAP evaluated it.
Move on to the next step.

> [!NOTE]
> **Note:** You can monitor authorization failures by using the built-in [observability
> dashboard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard).

If you do see a matching log entry, review the following fields:

- `protoPayload.authorizationInfo[].granted`: Indicates whether the request was allowed (`true`) or denied (`false`).
- `protoPayload.authenticationInfo.principalSubject`: The SPIFFE ID or `principal://...` identity of the caller. Verify that this matches your agent's identity.
- `protoPayload.authorizationInfo[].resource`: The registered destination resource that the call resolved to.
- `labels."iap.googleapis.com/audited_resource_name"`: If this value is `unregisteredResource`, the destination hostname isn't registered. Register the destination hostname with Agent Registry and make sure the agent has the `iap.resources.egressViaIAP` permission for this destination.
- **Enforcement mode** : Review the request's enforcement mode. To filter for dry-run requests, you can add `protoPayload.metadata.iamEnforcementMode="DRY_RUN"` to the query. In `DRY_RUN` mode, IAP logs denials but does not enforce them. So if the agent fails with a `403` error in dry-run mode, the denial likely comes from either the gateway's egress proxy or the destination resource.

### Review the Agent Gateway decision

To review how Agent Gateway evaluated the request, query the
gateway logs in Logging. In this example we're filtering the logs
for `403` errors only:

```
resource.type="networkservices.googleapis.com/Gateway"
resource.labels.gateway_type="SECURE_WEB_GATEWAY"
resource.labels.location="REGION"
resource.labels.gateway_name="AGENT_GATEWAY_NAME"
httpRequest.status=403
-httpRequest.requestMethod="CONNECT"
```

Review the following fields in the matching log entry:

- `jsonPayload.authzPolicyInfo.policies.result`: The overall authorization result, either `ALLOWED` or `DENIED`.
- `httpRequest.requestUrl`: Note the exact destination URL that the agent attempted to reach. In the next step, we check to see whether the hostname used by the destination resource has been registered in Agent Registry.

### Verify destination registration and IAM access policy coverage

Access to destinations always requires an IAM allow policy
granting the `iap.resources.egressViaIAP` permission to the agent identity.
Registering destinations in Agent Registry is recommended to
enforce granular, per-resource access policies and ensure accurate hostname
matching. For destinations that are not registered, verify whether a policy for
[unregistered endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt) grants
the required permission to the agent identity.

If you rely on per-resource policies, every destination hostname and any
variations of the hostname that the agent attempts to reach must be registered
in Agent Registry. This is because a Google API such as
`aiplatform.googleapis.com` can resolve through multiple hostnames depending on
the SDK version, regional client configuration, or mTLS usage (for example,
`us-central1-aiplatform.googleapis.com` or
`us-central1-aiplatform.mtls.googleapis.com`).

Because the gateway matches hostnames exactly, if you register
`aiplatform.googleapis.com` but the agent calls
`us-central1-aiplatform.googleapis.com`, the gateway considers it an
unregistered resource and denies the request.

> [!NOTE]
> **Note:** You can view logs for outbound traffic to unregistered destinations by using the built-in [observability
> dashboard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard).

Run the following sample script to list your registry entries based on the
resource type and check the entries for the specific hostname used by the
agent's call:

```bash
HOSTNAME="HOSTNAME"
PROJECT_ID="PROJECT_ID"
LOCATION="REGION"

echo "Checking Endpoints..."
gcloud agent-registry endpoints list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"

echo "Checking MCP Servers..."
gcloud agent-registry mcp-servers list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"

echo "Checking Agents..."
gcloud agent-registry agents list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"
```

Replace the following:

- `HOSTNAME`: The destination hostname that the agent is attempting to reach, for example, `us-central1-aiplatform.mtls.googleapis.com`.
- `PROJECT_ID`: Your Google Cloud project ID.
- `REGION`: The location of your Agent Registry and Agent Gateway resources, for example, `us-central1`.

#### Output 1: Hostname is already registered

If the hostname exists in an Agent Registry entry, you see output
similar to the following example:

```bash
Checking Endpoints...
  url: https://us-central1-aiplatform.mtls.googleapis.com
Checking MCP Servers...
Checking Agents...
```

Proceed to [Verify IAM bindings on the destination
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#verify-iam-bindings) to check whether a per-resource or registry-wide
policy grants access to the agent identity.

#### Output 2: Hostname does not exist in the registry

If the hostname does not exist in the registry, you see output similar to the
following example:

```bash
Checking Endpoints...
Checking MCP Servers...
Checking Agents...
```

If you plan to use per-resource or registry-wide policies, register the
destination in Agent Registry first. If you use policies for
unregistered endpoints, proceed to [Verify IAM bindings on the
destination resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#verify-iam-bindings).

> [!NOTE]
> **Note:** In a production environment, you should authorize only the exact
> endpoints needed by the agent. To do this:
>
> 1. Run IAP in dry-run mode to record the endpoint combinations that the agent uses.
> 2. Identify the endpoints in the gateway or IAP logs.
> 3. Register those endpoints, authorize the agent to access them, and then enable IAP enforcement.

### Verify IAM bindings on the destination resource

Ensure that the agent identity or its principal set has the
`iap.googleapis.com/resources.egressViaIAP` permission (`iap.resources.egressViaIAP`
in legacy V1 allow policies) on the destination.

> [!CAUTION]
> **Caution:** Check the `iapPolicyVersion` setting
> on your gateway's authorization extension ([Inspect the authorization policy and
> extension](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#inspect-auth-policy)). When `iapPolicyVersion` is set to `V2`
> (recommended), IAP evaluates only UAPs
> bound to your project or organization---neither project-wide IAM
> allow bindings nor endpoint-level V1 `roles/iap.egressor` bindings
> open traffic under `V2`.

You can configure policy bindings across three scopes:

- **Registry-wide**: Access to every agent, MCP server, and endpoint registered in the registry.
- **Per-resource**: Narrow access. In legacy V1 allow policies, a per-resource binding replaces the registry-wide binding for that specific resource instead of merging with it.
- **Policies for unregistered endpoints**: Access to a scoped domain allowlist of destinations that aren't registered in Agent Registry.

#### Check UAPs (`iapPolicyVersion: "V2"`, recommended)

1. List the UAP bindings attached to the project that
   hosts your Agent Gateway:

   ```bash
   gcloud iam policy-bindings list \
       --project=PROJECT_ID \
       --location=global \
       --filter='target.resource="//cloudresourcemanager.googleapis.com/projects/PROJECT_ID"'
   ```

   > [!NOTE]
   > **Note:** If you bound the policy using the project number instead of the project ID, also check `//cloudresourcemanager.googleapis.com/projects/<var>PROJECT_NUMBER</var>`.

2. Inspect each bound UAP to verify its principals,
   permissions (`iap.googleapis.com/resources.egressViaIAP`), and Common
   Expression Language (CEL) conditions:

   ```bash
   gcloud iam access-policies describe POLICY_ID \
       --project=PROJECT_ID \
       --location=global
   ```

   > [!NOTE]
   > **Note:** If the policy is defined at the organization level, pass `--organization=<var>ORGANIZATION_ID</var>` instead of `--project=<var>PROJECT_ID</var>`.

   Replace the following:
   - `PROJECT_ID`: The project ID where the Agent Gateway is deployed.
   - `PROJECT_NUMBER`: The project number where the Agent Gateway is deployed.
   - `POLICY_ID`: The unique ID of the UAP returned by `gcloud iam policy-bindings list`.
   - `ORGANIZATION_ID`: Your Google Cloud organization ID if the policy is defined at the organization level.

   Verify the following in the policy rules:
   - The `principals` list includes your agent's workload identity
     (`principal://agents.global.org-...`) or project principal set
     (`principalSet://agents.global.org-...`).

   - Registered resource conditions (`destination.agent_registry.endpoint.name`,
     `destination.agent_registry.mcp_server.name`, or
     `destination.agent_registry.agent.name`) omit a leading slash before
     `projects/`.

   - Unregistered endpoint conditions (`destination.is_registered == false`)
     include every standard, regional, and mTLS hostname variant that the
     agent SDK calls in `destination.unregistered.host in [...]`, and no
     blanket `DENY` rule blocks `destination.is_registered == false`.

#### Check legacy V1 allow policies (`iapPolicyVersion: "V1"`)

If your gateway's authorization extension uses `iapPolicyVersion: "V1"`, use one
of the following commands to check for V1 `roles/iap.egressor` bindings:

- To check for **registry-level** IAM policy bindings, run the
  following command:

  ```
  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry:getIamPolicy" \
    -H "Content-Type: application/json"
  ```
- To check for **per-endpoint** IAM policy bindings, run the
  following command:

  ```bash
  export HOSTNAME=HOSTNAME

  ENDPOINT_ID=$(gcloud agent-registry endpoints list \
    --project="PROJECT_ID" \
    --location="REGION" \
    --filter="interfaces.url:$HOSTNAME" \
    --format="value(name.basename())")

  echo "ENDPOINT_ID=$ENDPOINT_ID"

  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry/endpoints/${ENDPOINT_ID}:getIamPolicy"
  ```

  Replace `HOSTNAME` with the hostname of the
  destination that the agent is attempting to reach, for example,
  `us-central1-aiplatform.mtls.googleapis.com`.
- To check for **per-MCP server** IAM policy bindings, run the
  following command:

  ```bash
  export MCP_SERVER=MCP_SERVER

  MCP_SERVER_ID=$(gcloud agent-registry mcp-servers list \
    --project="PROJECT_ID" \
    --location="REGION" \
    --filter="interfaces.url:$MCP_SERVER" \
    --format="value(name.basename())")

  echo "MCP_SERVER_ID=$MCP_SERVER_ID"

  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry/mcpServers/${MCP_SERVER_ID}:getIamPolicy"
  ```

  Replace `MCP_SERVER` with the URL of the MCP server
  (for example, `https://example-abc12345-uc.a.run.app/mcp`).

In the returned policy information, look for a binding with the
`iap.resources.egressViaIAP` permission (`roles/iap.egressor`) that matches the
agent's identity or principal set. If the returned output contains an `"etag"`
field but no bindings, no V1 IAM policy exists on that resource.

If a binding exists but includes a `condition`, verify that the CEL expression
isn't excluding the agent. A condition that filters by an attribute the agent
lacks might be silently excluding the agent.

#### Grant missing egress permissions

If the target destination doesn't have a matching policy binding granting
egress permission to your agent identity or principal set, grant the permission
using one of the following policy options:

- **Registry-level policy (recommended)** : [Configure an agent-to-registry
  policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-registry) to grant access to all resources registered in Agent Registry.
- **Per-resource policy (MCP server or endpoint)** : [Register the MCP
  server](https://docs.cloud.google.com/agent-registry/register-mcp-servers) or [register the
  endpoint](https://docs.cloud.google.com/agent-registry/register-endpoints) in Agent Registry, and create an [agent-to-MCP server
  policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-mcp-server) or [agent-to-endpoint
  policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-endpoint).
- **Scoped domain allowlist for unregistered endpoints** : [Configure a policy for unregistered endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-unregistered-endpoints) to grant access to an explicit list of hostnames without registering the resource.

### Verify policy binding scope

Even if an [IAM
UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)
grants `iap.resources.egressViaIAP` for the destination resource, the policy is
only evaluated if it is bound to the project or the specific
Agent Gateway instance that handles the request:

- **Project binding**: Enforced by all Agent Gateway instances in the project.
- **Agent Gateway instance binding**: Enforced only by that specific Agent Gateway instance.

To verify which policies are bound to your project or
Agent Gateway instance, run the following command:

```
gcloud iam policy-bindings search-target-policy-bindings \
    --project=PROJECT_ID \
    --location=global \
    --target=TARGET_RESOURCE
```

Replace the following:

- `PROJECT_ID`: your Google Cloud project ID.
- `TARGET_RESOURCE`: the full resource URI of the project (`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`) or the Agent Gateway instance (`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`). For an Agent Gateway target, replace the following:
  - `LOCATION`: the region of the Agent Gateway instance, such as `us-central1`.
  - `GATEWAY_NAME`: the name of the Agent Gateway instance.

For detailed troubleshooting of UAP rules, CEL
conditions, and binding errors, see [Troubleshoot IAM
UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap).

### Inspect the authorization policy and extension

In this section we make sure that there is an authorization policy that is
explicitly targeting the Agent Gateway associated with the agent.

1. Get the details of the authorization extension associated with the gateway
   and confirm that the extension you're using is configured as expected.

   ```
     gcloud service-extensions authz-extensions describe AUTHORIZATION_EXTENSION_NAME \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   Replace <var translate="no">AUTHORIZATION_EXTENSION_NAME</var> with the name of the
   extension associated with the gateway. If you don't know the name of the
   extension, you can navigate to the gateway's details page in the
   Google Cloud Google Cloud console and note the value of the **Extension
   name** field under Service Extensions.
2. Verify that an authorization policy explicitly targets the gateway resource
   and links to the same authorization extension. You can navigate to the
   gateway's details page in the Google Cloud Google Cloud console and note
   the value of the **Policy name** field under
   Service Extensions.

   If no policy targets the gateway, or if the gateway-to-policy mapping is
   incorrect, the authorization extension won't be executed.

### Check principal access boundary policies

Principal access boundary policies take precedence over IAM allow
policies. This means even if you have correctly configured all the
IAM bindings, a request will fail if there is an active principal
access boundary policy that excludes the destination resource from the agent's
scope.

To list organization-wide policies run:

```
gcloud iam principal-access-boundary-policies list \
  --organization="ORGANIZATION_ID" \
  --location=global
```

To find policies that are bound to the agent's principal set, run:

```
gcloud iam policy-bindings search-target-policy-bindings \
  --project="PROJECT_ID" \
  --target="PRINCIPAL_SET"
```

Replace the following:

- `ORGANIZATION_ID`: Your Google Cloud organization ID.
- `PROJECT_ID`: Your Google Cloud project ID.
- `PRINCIPAL_SET`: The principal set of the agent identity.

If a binding exists, inspect the `details.rules[].resources[]` field to verify
that the destination is in scope for your agent.

### Test principal versus principal set bindings

If permissions work inconsistently or fail unexpectedly, the issue might relate
to how your agent's group identity (the [principal
set](https://docs.cloud.google.com/iam/docs/principals-overview#crm-principal-sets)) is configured. Principal
set-based permissions might fail for the following reasons:

- **Sync delays**: When you add an identity to a set, it can take a few minutes for IAM to update and recognize the new member.
- **Missing attributes**: If membership in a principal set requires certain attributes, the agent's identity must carry those exact attributes (for example, department or team labels). If the identity is missing these attributes, the agent might be silently excluded from the group.

To test if group membership is the issue, grant permissions directly to the
specific agent by adding a direct `principal://` binding on the affected
resource. If the agent successfully connects with the direct binding, then the
root cause is likely an attribute mismatch or sync delay with the principal set.
To resolve this, verify and correct the agent's identity attributes, or use
direct `principal://` bindings.

## What's next

Codelab

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


Learn how to govern agentic workloads with Agent Gateway on Gemini Enterprise Agent Platform.

Guide

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


Learn how to monitor Agent Gateway.