This page describes how to route Agent Runtime traffic through
Agent Gateway. Agent Gateway is a central networking and
security component of the Gemini Enterprise Agent Platform ecosystem.
It provides secure and governed connectivity for all agentic interactions,
whether they occur between users and agents, agents and tools, or among agents
themselves.

## Before you begin

- Make sure you are familiar with [deploying agents on
  Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent).

- Learn about
  [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt).
  You can use Agent Gateway in Agent-to-Anywhere (egress) mode to
  secure and govern all outbound communications with outbound traffic to tools,
  models, APIs, and other agents. You use the gateway in Client-to-Agent
  (ingress) mode to control which clients can access your agents. The gateway
  lets you choose which IAP policies and
  Model Armor templates must be applied to these interactions.

  A single Runtime instance can bind to both an Agent-to-Anywhere
  (egress) gateway and a Client-to-Agent (ingress) gateway simultaneously.
- Review the [Limitations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#limitations) associated with
  Runtime deployments that are associated with
  Agent Gateway.

## Route Agent Runtime traffic through Agent Gateway

To route Agent Runtime traffic through Agent Gateway, perform
the following steps:

1. **Create the Agent Gateway**

   Create an Agent Gateway resource and attach any authorization
   policies as needed. You can create a gateway either
   in Agent-to-Anywhere (egress) mode or Client-to-Agent (ingress) mode.
   - For Client-to-Agent (ingress) mode, the agent and the gateway must be created in the same project and region.
   - For Agent-to-Anywhere (egress) mode, the gateway can be created in a different project than the agent, but must be created in the same region. Note that any associated Agent Registry registrations and IAM policy bindings must be created in the same project as the Agent Gateway.

   For instructions, see [Set up
   Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway).

   Ensure that the gateway is configured to meet your deployment's needs. For
   example, if your agent requires LLM access, configure the gateway to allow
   this access to prevent potential Agent Runtime deployment failures.
2. **Optional: Configure cross-project egress gateway access**

   If your Agent-to-Anywhere (egress) gateway is in a different project than
   your Runtime agent, perform the following steps to grant the
   Runtime service agent access to the egress gateway project:

   ### gcloud

   1. Create a custom IAM role in the Agent Gateway project:

   ```bash
   gcloud iam roles create ar_agw_cross_project_sa \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --title="Runtime Agent Gateway Cross-Project SA" \
       --description="Custom role for the cross-project service agent to access Agent Gateway" \
       --permissions="networkservices.agentGateways.get,networkservices.operations.get"
   ```

   Replace `AGENT_GATEWAY_PROJECT_ID` with the project
   ID where the Agent Gateway is deployed.
   1. Assign the custom role in the gateway project to the Agent Runtime service agent of the agent project:

   ```bash
   gcloud projects add-iam-policy-binding AGENT_GATEWAY_PROJECT_ID \
       --member="serviceAccount:service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
       --role="projects/AGENT_GATEWAY_PROJECT_ID/roles/ar_agw_cross_project_sa"
   ```

   Replace `AGENT_RUNTIME_PROJECT_NUMBER` with the
   project number of the project where the Runtime agent is
   deployed.

   ### Terraform

   To grant cross-project access from multiple Runtime workload
   projects to a central Agent Gateway project declaratively,
   create the custom IAM role in the central gateway project and
   grant it to each workload project's Runtime service agent:

   ```terraform
   variable "runtime_project_numbers" {
     type        = set(string)
     description = "Project numbers hosting cross-project Agent Runtime workloads"
     default     = ["AGENT_RUNTIME_PROJECT_NUMBER"]
   }

   resource "google_project_iam_custom_role" "ar_agw_cross_project_sa" {
     project     = "AGENT_GATEWAY_PROJECT_ID"
     role_id     = "ar_agw_cross_project_sa"
     title       = "Runtime Agent Gateway Cross-Project SA"
     description = "Custom role for cross-project service agents to access Agent Gateway"
     permissions = [
       "networkservices.agentGateways.get",
       "networkservices.operations.get",
     ]
   }

   resource "google_project_iam_member" "ar_agw_cross_project_binding" {
     for_each = var.runtime_project_numbers

     project = "AGENT_GATEWAY_PROJECT_ID"
     role    = google_project_iam_custom_role.ar_agw_cross_project_sa.name
     member  = "serviceAccount:service-${each.value}@gcp-sa-aiplatform.iam.gserviceaccount.com"
   }
   ```
3. **Configure your agent to route traffic through Agent Gateway**

   > [!CAUTION]
   > **Caution:** Binding your agent to an enforcing gateway immediately routes its outbound traffic, including platform calls (such as the Agent Platform Sessions API), through the gateway. If you have not yet allowlisted the required endpoints (see [Allowlist essential APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#allowlist-essential-apis)), all agent invocations will fail with a `498` error. To avoid this, either allowlist the essential APIs *before* performing this binding step, or ensure that the associated IAP policies are in `DRY_RUN` mode until allowlisting is complete.

   Depending on whether you are deploying a new agent or configuring an existing
   agent, choose one of the following options:
   - **For new agents using the Python SDK**

     Specify the gateway resource while deploying your agent. For example, to
     deploy the agent on Agent Runtime, use `client.runtimes.create` to
     pass in the `local_agent` object along with any
     [optional configurations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent).

     If you want to use gateway-mediated platform features such as
     [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)
     or
     [Semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)
     with this agent, set both `agent_gateway_config` and
     [`identity_type=AGENT_IDENTITY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)
     in the create call, as shown in this example. The backend enforces
     `identity_type = "AGENT_IDENTITY"` at the API level whenever
     `agent_gateway_config` is specified, causing deployment validation to
     fail if the identity of the Runtime instance is
     omitted or misconfigured.

     ### Agent-to-Anywhere

     ```python
     remote_agent = client.runtimes.create(
       agent=local_agent,
       config={
           "agent_gateway_config": {
             "agent_to_anywhere_config": {"agent_gateway": projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME}
           },
           "identity_type": types.IdentityType.AGENT_IDENTITY,
           # Other optional configuration ...
           # "requirements": requirements,
           # "gcs_dir_name": gcs_dir_name,
           # https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity#opt-out-caa
           "env_vars": {
             "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
           }
       },
     )
     ```

     Replace the following:
     - `AGENT_GATEWAY_PROJECT_ID`: the project ID where the Agent Gateway is deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`: the name of the Agent Gateway you created in Agent-to-Anywhere (egress) mode

     ### Client-to-Agent

     ```python
     remote_agent = client.runtimes.create(
       agent=local_agent,
       config={
           "agent_gateway_config": {
             "client_to_agent_config": {"agent_gateway": projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME}
           },
           "identity_type": types.IdentityType.AGENT_IDENTITY,
           # Other optional configuration ...
           # "requirements": requirements,
           # "gcs_dir_name": gcs_dir_name,
           # https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity#opt-out-caa
           "env_vars": {
             "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
           }
       },
     )
     ```

     Replace the following:
     - `PROJECT_ID`: the project ID where the agent and gateway are deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`: the name of the Agent Gateway you created in Client-to-Agent (ingress) mode
   - **For new agents using Terraform**

     When you provision your agent with Terraform, use the `google-beta`
     provider and configure the `agent_gateway_config` block inside the
     `google_vertex_ai_reasoning_engine` resource. For details on Terraform
     setup, see [Provision agents with
     Terraform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform).

     > [!NOTE]
     > **Note:** Deployments that specify `agent_gateway_config` must set `identity_type = "AGENT_IDENTITY"`. Without `identity_type = "AGENT_IDENTITY"`, resource validation fails.

     ### Agent-to-Anywhere

     Use the following Terraform configuration to associate an agent with an
     Agent-to-Anywhere gateway for egress.

     ```terraform
     resource "google_vertex_ai_reasoning_engine" "agent" {
     provider = google-beta

     project      = "AGENT_RUNTIME_PROJECT_ID"
     region       = "REGION"
     display_name = "AGENT_DISPLAY_NAME"
     description  = "AGENT_DESCRIPTION"

     spec {
       identity_type = "AGENT_IDENTITY"

       container_spec {
         image_uri = "REGION-docker.pkg.dev/AGENT_RUNTIME_PROJECT_ID/REPOSITORY/IMAGE:TAG"
       }

       deployment_spec {
         agent_gateway_config {
           agent_to_anywhere_config {
             agent_gateway = "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME"
           }
         }
       }
     }
     }
     ```

     Replace the following:
     - `AGENT_RUNTIME_PROJECT_ID`: the project ID where the agent is deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_DISPLAY_NAME`: the display name for your agent
     - `AGENT_DESCRIPTION`: a description of your agent
     - `REPOSITORY`: the Artifact Registry repository containing your container image
     - `IMAGE`: the container image name
     - `TAG`: the container image tag
     - `AGENT_GATEWAY_PROJECT_ID`: the project ID where the Agent Gateway is deployed
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`: the name of the Agent Gateway you created in Agent-to-Anywhere (egress) mode

     ### Client-to-Agent

     Use the following Terraform configuration to associate an agent with a
     Client-to-Agent gateway for ingress.

     ```terraform
     resource "google_vertex_ai_reasoning_engine" "agent" {
     provider = google-beta

     project      = "PROJECT_ID"
     region       = "REGION"
     display_name = "AGENT_DISPLAY_NAME"
     description  = "AGENT_DESCRIPTION"

     spec {
       identity_type = "AGENT_IDENTITY"

       container_spec {
         image_uri = "REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG"
       }

       deployment_spec {
         agent_gateway_config {
           client_to_agent_config {
             agent_gateway = "projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME"
           }
         }
       }
     }
     }
     ```

     Replace the following:
     - `PROJECT_ID`: the project ID where the agent and gateway are deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_DISPLAY_NAME`: the display name for your agent
     - `AGENT_DESCRIPTION`: a description of your agent
     - `REPOSITORY`: the Artifact Registry repository containing your container image
     - `IMAGE`: the container image name
     - `TAG`: the container image tag
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`: the name of the Agent Gateway you created in Client-to-Agent (ingress) mode
   - **For existing agents using the REST API**

     > [!NOTE]
     > **Note:** Updating an existing reasoning engine to set `agentGatewayConfig` does *not* change its `identity_type`. If the engine was originally created without `identity_type=AGENT_IDENTITY`, you cannot retroactively make it eligible for [Semantic governance
     > policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance) by patching it. You must redeploy a new reasoning engine with both `agent_gateway_config` and `identity_type=AGENT_IDENTITY` set at agent creation time.

     ### Agent-to-Anywhere

     Use the following REST API request to associate an existing agent with an
     **Agent-to-Anywhere gateway** for egress.

     ```yaml
     curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "spec": {
         "deploymentSpec": {
           "agentGatewayConfig": {
             "agentToAnywhereConfig": {
               "agentGateway": "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME"
             }
           }
         }
       }
     }' \
     "https://REGION-aiplatform.googleapis.com/v1/projects/AGENT_RUNTIME_PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig"
     ```

     Replace the following:
     - `AGENT_GATEWAY_PROJECT_ID`: the project ID where the gateway is deployed
     - `AGENT_RUNTIME_PROJECT_ID`: the project ID where the agent is deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`: the name of the Agent Gateway you created in Agent-to-Anywhere (egress) mode
     - `RESOURCE_ID`: the [resource
       ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#resource-identifier) of the agent

     ### Client-to-Agent

     Use the following REST API request to associate an existing agent with an
     **Client-to-Agent gateway** for ingress.

     ```yaml
     curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "spec": {
         "deploymentSpec": {
           "agentGatewayConfig": {
             "clientToAgentConfig": {
               "agentGateway": "projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME"
             }
           }
         }
       }
     }' \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig"
     ```

     Replace the following:
     - `PROJECT_ID`: the project ID where the agent and gateway are deployed
     - `REGION`: the region where the agent and gateway are deployed
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`: the name of the Agent Gateway you created in Client-to-Agent (ingress)
     - `RESOURCE_ID`: the [resource ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier) of the agent
4. **Register the agent with Agent Registry**

   Ensure that the agent is registered with the Agent Registry instance
   in the same project and region as the Agent Gateway.

   ### gcloud

   ```
   gcloud agent-registry services create RUNTIME_AGENT_SERVICE_NAME \
    --project=AGENT_GATEWAY_PROJECT_ID \
    --location=REGION \
    --display-name="RUNTIME_AGENT_DISPLAY_NAME" \
    --endpoint-spec-type=no-spec \
    --interfaces=url="https://REGION-aiplatform.mtls.googleapis.com/v1/projects/RUNTIME_AGENT_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID",protocolBinding="jsonrpc" \
    --format="value(registryResource)"
   ```

   Replace the following:
   - `RUNTIME_AGENT_SERVICE_NAME`: the name you want to give to your agent entry in the registry
   - `AGENT_GATEWAY_PROJECT_ID`: the project ID where the gateway is deployed
   - `REGION`: the region where the agent and gateway are deployed
   - `RUNTIME_AGENT_DISPLAY_NAME`: the human-readable display name of the agent entry in the registry
   - `RUNTIME_AGENT_PROJECT_NUMBER`: the project number of the project where the Runtime agent is deployed
   - `ENGINE_ID`: the [resource
     ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#resource-identifier) of the agent

   ### Terraform

   ```terraform
   resource "google_agent_registry_service" "runtime_agent_entry" {
     project      = "AGENT_GATEWAY_PROJECT_ID"
     location     = "REGION"
     service_id   = "RUNTIME_AGENT_SERVICE_NAME"
     display_name = "RUNTIME_AGENT_DISPLAY_NAME"

     endpoint_spec {
       no_spec {}
     }

     interfaces {
       url              = "https://REGION-aiplatform.mtls.googleapis.com/v1/projects/RUNTIME_AGENT_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID"
       protocol_binding = "jsonrpc"
     }
   }
   ```

   For more information, see [Register agents](https://docs.cloud.google.com/agent-registry/register-agents.md.txt).
   To learn about manual registration of agents in multi-project setups, see
   [Register an agent from another
   project](https://docs.cloud.google.com/agent-registry/manual-registration#cross-project).
5. **Authorize outbound egress to registered destinations**

   When your Agent Gateway authorization extension is configured
   with `iapPolicyVersion: "V2"` (the recommended setting in
   [Set up Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)),
   IAP evaluates
   [IAM Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
   bound to your project or organization.

   > [!CAUTION]
   > **Caution:** Under `iapPolicyVersion: "V2"`,
   > neither project-wide IAM allow bindings nor endpoint-level
   > `roles/iap.egressor` bindings
   > (`gcloud iap web add-iam-policy-binding --resource-type=agent-registry`)
   > open outbound traffic. You must create and bind a
   > UAP that grants
   > `iap.googleapis.com/resources.egressViaIAP`. Use
   > `roles/iap.egressor` only if your gateway's authorization
   > extension is explicitly configured with legacy
   > `iapPolicyVersion: "V1"`.

   ### gcloud (UAP---V2, recommended)

   1. Create a UAP that grants `iap.googleapis.com/resources.egressViaIAP` on the registered endpoint:

   ```sh
   gcloud iam access-policies create POLICY_ID \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --location=global \
       --display-name="Allow agent egress to registered endpoint" \
       --details-rules='[
         {
           "description": "Allow agent egress to registered endpoint",
           "effect": "ALLOW",
           "principals": [
             "MEMBER"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "(destination.is_registered == true) && (destination.agent_registry.endpoint.name == '\''projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/endpoints/AGENT_ENDPOINT_ID'\'')"
             }
           }
         }
       ]'
   ```
   1. Bind the UAP to the project that hosts your Agent Gateway:

   ```sh
   gcloud iam policy-bindings create POLICY_BINDING_ID \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --location=global \
       --policy-kind=ACCESS \
       --target-resource="//cloudresourcemanager.googleapis.com/projects/AGENT_GATEWAY_PROJECT_ID" \
       --policy="projects/AGENT_GATEWAY_PROJECT_ID/locations/global/accessPolicies/POLICY_ID"
   ```

   ### Terraform (UAP---V2, recommended)

   ```terraform
   resource "google_iam_project_access_policy" "egress_policy" {
   project          = "AGENT_GATEWAY_PROJECT_ID"
   location         = "global"
   access_policy_id = "POLICY_ID"
   display_name     = "Allow agent egress to registered endpoint"

   details {
    rules {
      description = "Allow agent egress to registered endpoint"
      effect      = "ALLOW"
      principals  = ["MEMBER"]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == true) && (destination.agent_registry.endpoint.name == 'projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/endpoints/AGENT_ENDPOINT_ID')"
      }
    }
   }
   }

   resource "google_iam_projects_policy_binding" "egress_binding" {
   project           = "AGENT_GATEWAY_PROJECT_ID"
   location          = "global"
   policy_binding_id = "POLICY_BINDING_ID"
   policy_kind       = "ACCESS"
   policy            = "projects/AGENT_GATEWAY_PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.egress_policy.access_policy_id}"

   target {
    resource = "//cloudresourcemanager.googleapis.com/projects/AGENT_GATEWAY_PROJECT_ID"
   }
   }
   ```

   ### gcloud (Legacy V1 allow policy)

   If your gateway's authorization extension is configured with
   `iapPolicyVersion: "V1"`, bind `roles/iap.egressor` in the same project and
   region as the Agent Gateway:

   ```sh
   gcloud iap web add-iam-policy-binding \
    --resource-type=agent-registry \
    --endpoint=AGENT_ENDPOINT_ID \
    --region=REGION \
    --project=AGENT_GATEWAY_PROJECT_ID \
    --member=MEMBER \
    --role=roles/iap.egressor
   ```

   ### Terraform (Legacy V1 allow policy)

   ```terraform
   resource "google_iap_agent_registry_endpoint_iam_member" "egress_binding" {
     project     = "AGENT_GATEWAY_PROJECT_ID"
     location    = "REGION"
     endpoint_id = "AGENT_ENDPOINT_ID"
     role        = "roles/iap.egressor"
     member      = "MEMBER"
   }
   ```

   Replace the following:
   - `POLICY_ID`: A unique ID for the
     UAP, such as `agent-endpoint-egress-policy`.

   - `POLICY_BINDING_ID`: A unique ID for the policy
     binding, such as `agent-endpoint-egress-binding`.

   - `AGENT_GATEWAY_PROJECT_ID`: The project ID where
     the Agent Gateway and Agent Registry
     endpoint are configured.

   - `REGION`: The region where the
     Agent Gateway and endpoint are located.

   - `AGENT_ENDPOINT_ID`: The service endpoint ID of the
     registered endpoint in Agent Registry, returned in the
     `registryResource` output in step 4. This ID differs from
     `RUNTIME_AGENT_SERVICE_NAME`. Don't include a leading slash before
     `projects/` in `destination.agent_registry.endpoint.name`.

   - `MEMBER`: The agent identity principal to grant
     access to. The format for an individual reasoning engine is:
     `principal://TRUST_DOMAIN/resources/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID`.

     Replace the following in the principal string:
     - `TRUST_DOMAIN`: `agents.global.org-ORGANIZATION_ID.system.id.goog`, where `ORGANIZATION_ID` is your Google Cloud organization ID.
     - `AGENT_RUNTIME_PROJECT_NUMBER`: The project number where the Runtime agent is deployed.
     - `ENGINE_ID`: The resource ID of the agent runtime deployment.

     If you want to grant egress access to all agents in a project or across
     the organization rather than binding individual instances, you can bind
     the policy to a principal set:
     - To grant access to all agents in a project:
       `principalSet://TRUST_DOMAIN/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER`

     - To grant access to all agents across the organization:
       `principalSet://TRUST_DOMAIN/*`

6. **Allowlist essential APIs for Runtime operations**

   At this point your agent traffic is now directed through the
   Agent Gateway. However, Agent Gateway adopts a
   *default deny* policy. To enable certain
   Agent Platform functions, you must ensure
   that the agent can communicate with the following endpoints:

   Hostname matching in Agent Gateway is exact. Wildcards, such as `*.googleapis.com`, or prefix forms aren't supported. You must register each standard, regional, and secure (mTLS) hostname variant that your agent SDK or client application resolves to.

   To enable certain Agent Platform functions and ensure successful initialization and telemetry, you must allow traffic to the following endpoints in the Agent Registry:

   ### Essential platform endpoints

   The following table lists the essential platform endpoints that your agents require for standard operations, tracing, logging, and metadata resolution:

   | Service name | Standard hostname | mTLS hostname | Regional and other variants |
   |---|---|---|---|
   | **Agent Registry** | `agentregistry.googleapis.com` | --- | --- |
   | **Cloud Logging** | `logging.googleapis.com` | `logging.mtls.googleapis.com` | --- |
   | **Cloud Trace / Telemetry** | `telemetry.googleapis.com` | `telemetry.mtls.googleapis.com` | --- |
   | **Trace API** | `cloudtrace.googleapis.com` | `cloudtrace.mtls.googleapis.com` | --- |
   | **Cloud Monitoring** | `monitoring.googleapis.com` | `monitoring.mtls.googleapis.com` | --- |
   | **Secret Manager** | `secretmanager.googleapis.com` | `secretmanager.mtls.googleapis.com` | --- |
   | **Resource Manager** | `cloudresourcemanager.googleapis.com` | `cloudresourcemanager.mtls.googleapis.com` | --- |
   | **IAM credentials** | `iamcredentials.googleapis.com` | `iamcredentials.mtls.googleapis.com` | --- |
   | **Agent Platform (aiplatform)** | `aiplatform.googleapis.com` | `aiplatform.mtls.googleapis.com` | `REGION-aiplatform.googleapis.com` `REGION-aiplatform.mtls.googleapis.com` `aiplatform.REGION.rep.googleapis.com` |

   ### Feature-specific endpoints

   Additionally, if your agents use features such as [Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) or [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt), you must ensure that the agents can communicate with the specific endpoints used by these services:
   - **For Sessions** : `https://REGION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID/sessions`
   - **For Memory Bank** : `https://REGION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID/memories`

   For security reasons, we recommend that you register and allowlist only the
   specific URIs that the agent accesses. Because the gateway matches hostnames
   directly, you must ensure that you register all the variants that the agent
   SDK uses. For example, depending on the SDK version, regional client
   configuration, or mTLS usage, a Google API can resolve through the following
   endpoint hostnames:
   - `https://REGION-aiplatform.googleapis.com`
   - `https://REGION-aiplatform.mtls.googleapis.com`
   - `https://aiplatform.REGION.rep.googleapis.com`

   > [!CAUTION]
   > **Caution:** While you can register a base URI (such as `https://REGION-aiplatform.googleapis.com/`) for convenience, doing so provides a broad access policy that lets the agent access any service under that domain. Note that even if you register a base URI, you are still required to register all its regional and mTLS variants.

   To learn how to register endpoints, see [Register
   endpoints](https://docs.cloud.google.com/agent-registry/register-endpoints).
   If you have a multi-project setup, you can register multiple core Google
   API endpoints in a single Agent Registry service. For more
   information, see [Register a composite Google APIs
   endpoint](https://docs.cloud.google.com/agent-registry/register-endpoints#google-apis-endpoint).
   You must also ensure that
   the agent has the `iap.googleapis.com/resources.egressViaIAP` permission for
   these endpoints. For instructions, see [Create an agent-to-endpoint egress
   policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-endpoint).

   Alternatively, if you don't register these platform endpoints in
   Agent Registry, add a scoped domain allowlist rule to your
   UAP that explicitly lists the required hostnames:

   ```text
   (destination.is_registered == false) && (destination.unregistered.host in ['agentregistry.googleapis.com', 'logging.googleapis.com', 'logging.mtls.googleapis.com', 'telemetry.googleapis.com', 'telemetry.mtls.googleapis.com', 'cloudtrace.googleapis.com', 'cloudtrace.mtls.googleapis.com', 'monitoring.googleapis.com', 'monitoring.mtls.googleapis.com', 'secretmanager.googleapis.com', 'secretmanager.mtls.googleapis.com', 'cloudresourcemanager.googleapis.com', 'cloudresourcemanager.mtls.googleapis.com', 'iamcredentials.googleapis.com', 'iamcredentials.mtls.googleapis.com', 'aiplatform.googleapis.com', 'aiplatform.mtls.googleapis.com', 'REGION-aiplatform.googleapis.com', 'REGION-aiplatform.mtls.googleapis.com', 'aiplatform.REGION.rep.googleapis.com'])
   ```

   Replace the following:
   - `REGION`: The region where the Agent Gateway and endpoint are located, such as `us-central1`.

   > [!CAUTION]
   > **Caution:** Never use a wildcard unregistered egress rule
   > (such as allowing `destination.is_registered == false` without
   > a `destination.unregistered.host` allowlist) in production. A
   > wildcard unregistered rule bypasses Agent Gateway egress
   > governance and allows the agent to reach arbitrary external hosts. For
   > more information, see [Create
   > an agent-to-unregistered endpoint
   > UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#example-unregistered-endpoints).

7. **Verify agent configuration**

   ### Console

   1. In the Google Cloud console, go to the Agent Platform **Deployments** page.  

      [Go to Deployments](https://console.cloud.google.com/agent-platform/runtimes)
   2. Click the name of the agent you deployed.

   3. Click **Service configuration** . The **Observability** pane for
      the agent opens.

   4. Click **Deployment details** . The Agent Gateway ingress
      and egress configurations are available under the **Deployment
      spec** field.

   ### gcloud

   Use the following REST API request to validate that the agent is now
   associated with the gateway. If the output returned is `null`, that means
   Runtime has failed to bind to the gateway.

   ```yaml
   curl -s -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://REGION-aiplatform.googleapis.com/v1/projects/AGENT_RUNTIME_PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID" \
     | jq '.spec.deploymentSpec.agentGatewayConfig'
   ```

   Replace the following:
   - `AGENT_RUNTIME_PROJECT_ID`: the project ID
   - `REGION`: the region where the agent is deployed
   - `RESOURCE_ID`: the [resource ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier) of the agent

## Configure custom container (BYOC) agents for Agent Gateway

If you want to route outbound traffic through an Agent-to-Anywhere (egress)
Agent Gateway for an agent deployed with a
custom container image ([Bring Your Own Container / BYOC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#byoc)),
you must bake the gateway's root certificate authority (CA) certificate into
the custom container image's trust store.

Because Agent Gateway performs TLS decryption and inspection on
outbound agent communications, non-BYOC (source-based) agent deployments
automatically inject the CA's certificate during image creation. For custom
container images, you must explicitly retrieve the gateway's CA certificate,
install it into the system CA trust store inside your `Dockerfile`, and set the
certificate bundle environment variables required by Python SDKs, HTTP client
libraries, and gRPC.

To configure a BYOC container image for Agent Gateway egress,
perform the following steps:

1. Retrieve the root certificates from the Agent Gateway resource.

   Export the CA root certificate PEM string directly from the
   `agentGatewayCard.rootCertificates` field of your
   Agent Gateway resource:

   ```bash
   export AGW_CERT=$(gcloud network-services agent-gateways describe AGENT_GATEWAY_NAME \
      --location=REGION \
      --project=PROJECT_ID \
      --format="value[delimiter=\\n](agentGatewayCard.rootCertificates)")
   ```

   Alternatively, you can use the REST API to retrieve the gateway resource:

   ```bash
   curl -s -X GET \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_NAME" \
      | jq -r '.agentGatewayCard.rootCertificates[]'
   ```

   Replace the following:
   - `AGENT_GATEWAY_NAME`: the name of your egress Agent Gateway
   - `REGION`: the region where the gateway is deployed
   - `AGENT_GATEWAY_PROJECT_ID`: the project ID where the gateway is deployed
2. Update your `Dockerfile` to trust the CA certificate.

   Add the `AGENT_GATEWAY_ROOT_CERTIFICATES` build argument to your
   `Dockerfile`. The build commands split the certificates into separate files,
   install them using `update-ca-certificates`, and set environment variables so
   OpenSSL, Python HTTP client libraries (`requests`, `httpx`), and gRPC
   recognize the custom CA:

   > [!NOTE]
   > **Note:** The following example assumes a Debian or Ubuntu-based container image. If you are using a different Linux distribution (such as RHEL, CentOS, or Alpine), the commands to update the CA store (such as `update-ca-certificates` versus `update-ca-trust`), the directories for certificate files, and the system certificate bundle paths may differ. Adjust these commands and paths according to your distribution's documentation.

   ```docker
   # Install root certificates under root user
   USER root

   ARG AGENT_GATEWAY_ROOT_CERTIFICATES
   RUN if [ -n "$AGENT_GATEWAY_ROOT_CERTIFICATES" ]; then \
        echo "Installing Agent Gateway root certificates..."; \
        printf "%b" "$AGENT_GATEWAY_ROOT_CERTIFICATES" | awk 'BEGIN {c=0} /BEGIN CERTIFICATE/ {c++} c > 0 { print > "/usr/local/share/ca-certificates/agw-" c ".crt" }'; \
        update-ca-certificates; \
      fi

   # Configure SSL/TLS trust paths for Python HTTP libraries, OpenSSL, and gRPC
   ENV GRPC_DEFAULT_SSL_ROOTS_FILE_PATH=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV REQUESTS_CA_BUNDLE=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV SSL_CERT_FILE=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV AGENT_GATEWAY_ROOT_CERT_302034098528=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}

   # Switch back to application execution user
   USER 1000
   ```
3. Build the container image using Cloud Build.

   Create a `cloudbuild.yaml` file to pass the root certificate string to
   Cloud Build using substitutions:

   ```yaml
   steps:
   - name: 'gcr.io/cloud-builders/docker'
     args:
     - 'build'
     - '--build-arg'
     - 'AGENT_GATEWAY_ROOT_CERTIFICATES=${_AGW_CERT}'
     - '-t'
     - '$_IMAGE_URI'
     - '.'

   images:
   - '$_IMAGE_URI'
   ```

   Submit the container image build to Cloud Build:

   ```
   export IMAGE_URI="REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME:latest"

   gcloud builds submit \
      --project=PROJECT_ID \
      --region=REGION \
      --config=cloudbuild.yaml \
      --substitutions=_IMAGE_URI="$IMAGE_URI",_AGW_CERT="$AGW_CERT" \
      .
   ```

   Replace `REPOSITORY_NAME` and `IMAGE_NAME`
   with your Artifact Registry repository and image names.
4. Deploy your containerized agent.

   Specify the built container image URI along with your
   Agent Gateway configuration in your deployment request (using
   `agent_gateway_config` under `spec.deploymentSpec` or using SDK deployment
   calls).

## Restrict Agent Runtime to approved Agent Gateways

You can create custom organization policy constraints to define the set
of eligible Agent Gateway resources that can be used while
deploying agents.

### Create custom organization policy constraints

This example creates custom constraints that only allow traffic to and from a
pre-approved list of gateways.

### Agent-to-Anywhere

1. To define a custom constraint for Agent-to-Anywhere mode (egress), create a
   file named `constraint-agent-gateway-egress.yaml`.

   In the following example, the `condition` field specifies that the operation
   is allowed only if an Agent Gateway resource is specified
   (field is present and not empty) and if the specified gateway is in the
   pre-approved list.

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.allowlistedEgressAgentGatewaysForAgentEngine
   resource_types:
   - aiplatform.googleapis.com/ReasoningEngine
   condition: >-
   has(resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway) &&
   resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway != '' &&
   (resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway in [
     'projects/AGENT_PROJECT_ID_1/locations/REGION_1/agentGateways/AGENT_GATEWAY_ID_1',
     'projects/AGENT_PROJECT_ID_2/locations/REGION_2/agentGateways/AGENT_GATEWAY_ID_2',
   ])
   method_types:
   - CREATE
   - UPDATE
   action_type: ALLOW
   display_name: Restrict Reasoning Engine Egress to Approved Agent Gateways
   description: Reasoning Engines can only be bound to a pre-approved list of
   Agent Gateway instances. Binding to any other gateway is denied.
   ```

   Replace the following:
   - <var translate="no">ORGANIZATION_ID</var>: your organization ID.
   - <var translate="no">AGENT_PROJECT_ID</var>: your project ID.
   - <var translate="no">REGION</var>: the region where the gateway was created.
   - <var translate="no">AGENT_GATEWAY_ID</var>: your gateway ID.
2. Apply the custom constraint.

   ```
   gcloud org-policies set-custom-constraint EGRESS_CONSTRAINT_PATH
   ```

   Replace <var translate="no">EGRESS_CONSTRAINT_PATH</var> with the full path to the custom
   constraint file created in the previous step.
3. Create the organization policy to enforce the constraint. To define the
   organization policy, create a policy YAML file named
   `policy-agent-gateway-egress.yaml`. In this example we enforce this
   constraint at the project level but you might also set this at the
   organization or folder level.

   ```yaml
   name: projects/AGENT_PROJECT_ID/policies/custom.allowlistedEgressAgentGatewaysForAgentEngine
   spec:
     rules:
     - enforce: true
   ```

   Replace `AGENT_PROJECT_ID` with your project ID.
4. Enforce the organization policy.

   ```
   gcloud org-policies set-policy EGRESS_POLICY_PATH
   ```

   Replace <var translate="no">EGRESS_POLICY_PATH</var> with the full path to the organization policy
   YAML file created in the previous step. The policy requires up to 15 minutes
   to take effect.

### Client-to-Agent

1. To define a custom constraint for Client-to-Agent mode (ingress), create a
   file named `constraint-agent-gateway-ingress.yaml`.

   In the following example, the `condition` field specifies that the operation
   is allowed only if an Agent Gateway resource is specified
   (field is present and not empty) and if the specified gateway is in the
   pre-approved list.

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.allowlistedIngressAgentGatewaysForAgentEngine
   resource_types:
   - aiplatform.googleapis.com/ReasoningEngine
   condition: >-
   has(resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway) &&
   resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway != '' &&
   (resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway in [
     'projects/AGENT_PROJECT_ID_1/locations/REGION_1/agentGateways/AGENT_GATEWAY_ID_1',
     'projects/AGENT_PROJECT_ID_2/locations/REGION_2/agentGateways/AGENT_GATEWAY_ID_2',
   ])
   method_types:
   - CREATE
   - UPDATE
   action_type: ALLOW
   display_name: Restrict Reasoning Engine Ingress to Approved Agent Gateways
   description: Reasoning Engines can only be bound to a pre-approved list of
   Agent Gateway instances. Binding to any other gateway is denied.
   ```

   Replace the following:
   - <var translate="no">ORGANIZATION_ID</var>: your organization ID.
   - <var translate="no">AGENT_PROJECT_ID</var>: your project ID.
   - <var translate="no">REGION</var>: the region where the gateway was created.
   - <var translate="no">AGENT_GATEWAY_ID</var>: your gateway ID.
2. Apply the custom constraint.

   ```
   gcloud org-policies set-custom-constraint INGRESS_CONSTRAINT_PATH
   ```

   Replace <var translate="no">INGRESS_CONSTRAINT_PATH</var> with the full path to the custom
   constraint file created in the previous step.
3. Create the organization policy to enforce the constraint. To define the
   organization policy, create a policy YAML file named
   `policy-agent-gateway-ingress.yaml`. In this example we enforce this
   constraint at the project level but you might also set this at the
   organization or folder level.

   ```yaml
   name: projects/AGENT_PROJECT_ID/policies/custom.allowlistedIngressAgentGatewaysForAgentEngine
   spec:
     rules:
     - enforce: true
   ```

   Replace `AGENT_PROJECT_ID` with your project ID.
4. Enforce the organization policy.

   ```
   gcloud org-policies set-policy INGRESS_POLICY_PATH
   ```

   Replace <var translate="no">INGRESS_POLICY_PATH</var> with the full path to the organization policy
   YAML file created in the previous step. The policy requires up to 15 minutes
   to take effect.

For more information about how to use custom organization policy constraints,
see [Create custom constraints](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt).

### Limitations

- Cross-project governance has the following limitations:

  - Cross-project bindings between agents and gateways are supported only in Agent-to-Anywhere (egress) mode. In Client-to-Agent (ingress) mode, the agent and the Agent Gateway must be in the same project.
  - You must use the REST API or gcloud to configure end-to-end cross-project governance. The Google Cloud Google Cloud console doesn't support creating cross-project IAM policy bindings or Agent Registry entries.
- An Agent Gateway can't be bound to Runtime
  Reasoning Engines created before April 29, 2026.

- While a single project and region can host multiple Agent-to-Anywhere (egress)
  and Client-to-Agent (ingress) Agent Gateway instances, all
  Agent Runtime agents deployed within that same project and region must bind
  to the same specific egress and ingress Agent Gateway
  instances.

  For example, if a project and region contains `egress-gateway-X` and
  `egress-gateway-Y`, all agents in that project and region must be configured
  to use the same gateway for egress. That is, either all agents use
  `egress-gateway-X` or all agents use `egress-gateway-Y`. You can't configure
  `agent-A` to use `egress-gateway-X` and `agent-B` to use `egress-gateway-Y`.

  This same binding rule applies to ingress gateways within a project and region
  as well.
- The [Security Command Center Agent Engine Threat Detection
  service](https://docs.cloud.google.com/security-command-center/docs/agent-platform-threat-detection-overview)
  isn't available when Agent Gateway is enabled for an agent.

- In Client-to-Agent (ingress) mode, Agent Gateway can only
  govern Agent Runtime's `query` and `streamQuery` methods. To protect other
  unsupported methods (such as `asyncQuery`), you can
  apply Model Armor templates directly from your application or
  agent. See [Sanitize prompts and
  responses](https://docs.cloud.google.com/model-armor/sanitize-prompts-responses) or this codelab on
  [Building a secure agent system with
  Model Armor](https://codelabs.developers.google.com/secure-agent-modelarmor).

- Changing an Agent Gateway binding on a
  Runtime agent archives every pre-existing
  [revision](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt) of the
  agent. Archiving is irreversible. See
  [Agent Gateway and revisions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#agent-gateway).

  > [!NOTE]
  > **Note:** Binding changes are only allowed while all traffic is on the latest revision --- either `traffic_config.traffic_split_always_latest` is set, or `traffic_config` is unset.

  To update an agent without changing its reasoning engine ID or breaking policy
  bindings, update your agent instance in-place as described in
  [Updating an Agent Runtime
  instance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration#updating-runtime-instance).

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