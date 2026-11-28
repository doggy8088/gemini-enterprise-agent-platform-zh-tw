This document describes the features, configurations and APIs in Agent Gateway that align
with the controls for supported control packages. This document assumes that
you're using [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview.md.txt).
Show All Data Boundary for ITAR

## Data Boundary for ITAR

### Supported services

The following table lists the Agent Gateway APIs and versions that meet the requirements of Data Boundary for ITAR.
Service Version Status networkservices.googleapis.com v1 SUPPORTED

### Compliance supported regions

Agent Gateway is available for Data Boundary for ITAR in the following Google Cloud regions:

- us-central1
- us-central2
- us-east1
- us-east4
- us-east5
- us-south1
- us-west1
- us-west2
- us-west3
- us-west4

### Fields not intended for Sensitive data

The following table provides an illustrative list of field categories and specific fields that aren't suitable for sensitive information. To maintain compliance, avoid placing protected data in these fields. For a complete list, contact your Google Cloud representative.
Category Fields Filtering and pagination
- `filter`
- `pageToken`
Gateway network configuration
- `agentGateway.agentConnectivityTemplate`
- `agentGateway.networkConfig.dnsPeeringConfig.domains`
- `agentGateway.networkConfig.dnsPeeringConfig.targetNetwork`
- `agentGateway.networkConfig.dnsPeeringConfig.targetProject`
- `agentGateway.networkConfig.egress.networkAttachment`
Gateway proxy and registry references
- `agentGateway.registries`
- `agentGateway.selfManaged.resourceUri`
- `agentGateway.selfManaged.resourceUris`
Resource descriptions and metadata
- `agentConnectivityTemplate.description`
- `agentConnectivityTemplate.etag`
- `agentGateway.description`
- `agentGateway.etag`
- `etag`
- `updateMask.paths`
Resource identification
- `agentConnectivityTemplate.name`
- `agentConnectivityTemplateId`
- `agentGateway.name`
- `agentGatewayId`
- `name`
- `parent`
Resource labels
- `agentConnectivityTemplate.labels.key`
- `agentConnectivityTemplate.labels.value`
- `agentGateway.labels.key`
- `agentGateway.labels.value`
Template network configuration
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domain`
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domains`
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.targetNetwork`
- `agentConnectivityTemplate.egressNetworkConfig.networkAttachment`
- `agentConnectivityTemplate.egressNetworkConfig.tlsConfig.trustConfig`
- `agentConnectivityTemplate.egressNetworkConfig.trustConfig`

## What's next

- Learn more about [compliance in Google Cloud](https://cloud.google.com/compliance).