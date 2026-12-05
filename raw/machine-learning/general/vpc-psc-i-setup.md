This guide shows how to set up a
[Private Service Connect interface](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces.md.txt)
for Gemini Enterprise Agent Platform resources.

You can configure Private Service Connect interface connections for certain
resources in Gemini Enterprise Agent Platform, including:

- [Ray on Vertex AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#enable-psc-i)
- [Custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)
- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt)
- [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i)

Unlike [VPC peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)
connections, Private Service Connect interface connections are
transitive. This requires fewer IP addresses in the

network. This allows greater flexibility in connecting to other
VPC networks in your Google Cloud project and on-premises.

This guide is for network administrators familiar with Google Cloud networking
concepts.

## Objectives

This guide covers the following tasks:

- Configure a network, subnet, and network attachment.
- Add firewall rules to your Google Cloud network host project.
- Create an Agent Platform resource specifying the network attachment to use a Private Service Connect interface.

## Before you begin

Use the following instructions to create or select a Google Cloud project
and configure it for use with Gemini Enterprise Agent Platform and
Private Service Connect.

1. If you're not the project owner and don't have the [Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj.md.txt#resourcemanager.projectIamAdmin) role, ask the owner to grant you the [Compute Network Admin
   (`roles/compute.networkAdmin`)](https://docs.cloud.google.com/compute/docs/access/iam#compute.networkAdmin) role to manage networking resources. If you're only creating a network attachment in an existing VPC network, you can instead use a custom role that includes the `compute.networkAttachments.create` permission.
2. Assign the required roles to the [AI Platform Service Agent](https://docs.cloud.google.com/iam/docs/service-agents.md.txt#ai-platform-service-agent). For details about which roles to grant in different scenarios, see the [Gemini Enterprise Agent Platform service agent required role](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#service-agent-required-role) section of this document.

## Set up a VPC network and subnet

> [!NOTE]
> **Note:** If you already have an existing VPC network, ensure the subnet IPv4 range is in the [valid RFC 1918 ranges](https://docs.cloud.google.com/vpc/docs/subnets.md.txt#valid-ranges), and then go to the [Create a network attachment section](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#create-network-attachment).

Follow the configuration steps to create a new VPC network if you don't have an existing network.

1. [Create a VPC network:](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#gcloud_1)

   ```bash
   gcloud compute networks create NETWORK \
       --subnet-mode=custom
   ```

   Replace <var translate="no">NETWORK</var> with a name for the VPC network.
2. [Create a subnet:](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#add-subnets)

   ```bash
   gcloud compute networks subnets create SUBNET_NAME \
       --network=NETWORK \
       --range=PRIMARY_RANGE \
       --region=REGION
   ```

   Replace the following:
   - <var translate="no">SUBNET_NAME</var>: a name for the subnet.
   - <var translate="no">PRIMARY_RANGE</var>: the primary IPv4 range for the new
     subnet, in CIDR notation.

     The following are the IP requirements and limitations for Agent Platform:
     - Agent Platform recommends a `/28` subnetwork.
     - The subnet of the network attachment supports RFC 1918 and non RFC 1918 addresses with the exception of subnets 100.64.0.0/20 and 240.0.0.0/4.
     - Agent Platform can only connect to RFC 1918 IP address ranges that are routable from the specified network.
     - Agent Platform can't reach a privately used public IP address or these non-RFC 1918 ranges:

       - `100.64.0.0/20`
       - `192.0.0.0/24`
       - `192.0.2.0/24`
       - `198.18.0.0/15`
       - `198.51.100.0/24`
       - `203.0.113.0/24`
       - `240.0.0.0/4`

     For more information, see
     [IPv4 subnet ranges](https://docs.cloud.google.com/vpc/docs/subnets.md.txt#manually_created_subnet_ip_ranges).
   - <var translate="no">REGION</var>: the Google Cloud region where you create the
     new subnet.

## Create a network attachment

In a Shared VPC deployment, create the subnet used for the Network
Attachment in the Host Project, then create the
Private Service Connect Network Attachment in the Service Project.

The following example shows how to
[Create a network attachment](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments.md.txt)
that automatically accepts connections.

```bash
   gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME \
       --region=REGION \
       --connection-preference=ACCEPT_AUTOMATIC \
       --subnets=SUBNET_NAME
```

Replace <var translate="no">NETWORK_ATTACHMENT_NAME</var> with a name for the network
attachment.

If the network attachment is created in a project different from the Service Project, you need to pass the full network attachment path when calling the Gemini Enterprise.

## Gemini Enterprise Agent Platform service agent required role

The [Gemini Enterprise Agent Platform service agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) (AI Platform Service Agent) requires specific IAM roles to manage networking resources and facilitate Private Service Connect (Private Service Connect) interface connections.

Depending on your network configuration, grant the following roles to the service agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`):

1. **Compute Network Admin (`roles/compute.networkAdmin`)**

   In the project where you create the network attachment, you must grant the `roles/compute.networkAdmin` role to the service agent. If you don't want to grant the `roles/compute.networkAdmin` role, you can create a [custom role](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt) with the following permissions and grant it to the service agent:
   - `compute.networkAttachments.get`
   - `compute.networkAttachments.update`
   - `compute.regionOperations.get`
2. **Compute Network User (`roles/compute.networkUser`)**

   If you are using a [Shared VPC](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc.md.txt#setting_up) and you create the network attachment in a service project, grant the service agent (located in the service project) the `roles/compute.networkUser` role on the VPC host project.

   If the network attachment is in a different project from the project where you deploy the Agent Platform resource (for example, in a Shared VPC host project), grant the service agent of the project where you deploy the resource the `roles/compute.networkUser` role on the project that contains the network attachment. If you don't want to grant the `roles/compute.networkUser` role, you can create a [custom role](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt) with the `compute.networkAttachments.get` permission and grant it to that service agent on the project that contains the network attachment.
3. **DNS Peer (`roles/dns.peer`)**

   To enable resources like Agent Platform Managed Training or Agent Runtime to resolve private DNS records, grant the `roles/dns.peer` role to the service agent. Grant this role in the project where you are using the services. If using a Shared VPC, you must also grant the `roles/dns.peer` role to the service agent in the VPC host project.

## Configure firewall rules

The system applies [Ingress firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls.md.txt)
in the

to enable communication
with the Private Service Connect interface network attachment subnet
from compute and on-premises endpoints.

Configuring firewall rules is optional. However, we recommend that you set
common firewall rules as shown in the following examples.

1. Create a firewall rule that allows SSH access on TCP port 22:

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall1 \
       --network NETWORK \
       --allow tcp:22
   ```
2. Create a firewall rule that allows HTTPS traffic on TCP port 443:

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall2 \
       --network NETWORK \
       --allow tcp:443
   ```
3. Create a firewall rule that allows ICMP traffic (such as ping requests):

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall3 \
       --network NETWORK \
       --allow icmp
   ```

## Set up a private DNS peering

To enable Agent Platform Managed Training jobs or Agent Runtime agents configured with Private Service Connect interfaces to resolve private DNS records in customer-managed Cloud DNS zones, you can specify your network attachment and create private DNS peering while configuring or deploying your resource.

You can configure DNS peering by specifying target networks and domain suffixes in the `dns_peering_configs` field under `psc_interface_config`:

- **`dns_peering_configs`** : A list of DNS peering configurations:
  - **`domain`**: The DNS name of the private Cloud DNS zone.
  - **`target_project`**: The project that hosts the VPC network. It can be different from the project where you created the network attachment.
  - **`target_network`**: The VPC network name in the target project to which the DNS peering is established.

For example, when creating a resource in Python, you can configure the private DNS peering as follows:

```python
psc_interface_config = {
    "network_attachment": "NETWORK_ATTACHMENT",
    "dns_peering_configs": [
        {
            "domain": "DOMAIN_SUFFIX",
            "target_project": "TARGET_PROJECT",
            "target_network": "TARGET_NETWORK",
        },
    ],
}
```

Replace the following:

- <var translate="no">NETWORK_ATTACHMENT</var>: the name or full path of your network attachment. For example, `projects/SERVICE_PROJECT/regions/REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`. If you create the network attachment in a project different from the service project where you use Agent Platform, you must pass the full path of the network attachment.
- <var translate="no">DOMAIN_SUFFIX</var>: the DNS name of the private Cloud DNS zone (for example, `example.com.`).
- <var translate="no">TARGET_PROJECT</var>: the project that hosts the VPC network. It can be different from the project where you created the network attachment.
- <var translate="no">TARGET_NETWORK</var>: the VPC network name in the target project to which the DNS peering is established.

## Troubleshooting

This section covers some common issues for configuring Private Service Connect
with Gemini Enterprise Agent Platform.

When configuring Agent Platform with a Shared VPC, create
the network attachment in the service project where you use Agent Platform.
This approach helps prevent certain error messages, such as:

    _Please make sure that the Agent Platform API is enabled for the
    project_, by ensuring the
    necessary permissions and APIs are enabled in the correct project.

## What's next

- Learn how to use Private Service Connect interface egress for [Ray on Vertex AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt).
- Learn how to use Private Service Connect interface egress for [custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt).
- Learn how to use Private Service Connect interface egress for [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt).
- Learn how to use Private Service Connect interface egress for [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i)