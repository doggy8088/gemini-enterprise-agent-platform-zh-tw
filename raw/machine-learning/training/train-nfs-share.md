You can configure your serverless training jobs to mount Network File System (NFS)
shares to the container where your code is running. This lets your jobs
access remote files as if they were local, enabling high throughput and
low latency.

This guide shows how to mount a Network File System share when running a
serverless training job.

## Before you begin

1. Create an NFS share in a
   [Virtual Private Cloud (VPC)](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt). Your share must be
   accessible without authentication.

   You can use a first-party managed NFS service like
   [Filestore](https://docs.cloud.google.com/filestore) or
   [Google Cloud NetApp Volumes](https://docs.cloud.google.com/netapp/volumes/docs/discover/overview.md.txt) as your
   NFS share. If you are using Filestore and plan to use VPC peering
   for Gemini Enterprise Agent Platform in the next step, select **private service
   access** as the connect mode when you create an instance. For an example, see
   [Create instances](https://docs.cloud.google.com/filestore/docs/creating-instances.md.txt)
   in the Filestore documentation.
2. To connect Gemini Enterprise Agent Platform with the VPC that hosts your NFS share,
   follow the instructions in [Use Private Service Connect interface for Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt) (recommended), or [Set up VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt).

## Network File System information for serverless training

When you create a serverless training job that mounts an NFS share, you must
specify the following:

- The name of the network for Gemini Enterprise Agent Platform to access. The way that you
  specify the network name differs depending on the type of serverless training
  job. For details, see [Perform serverless training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#perform-serverless-training).

- Your NFS configuration in the [WorkerPoolSpec field](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#WorkerPoolSpec).
  Include the following fields:

  | Field | Description |
  |---|---|
  | `nfsMounts.server` | The IP address of your NFS server. This must be a private address in your VPC. |
  | `nfsMounts.path` | The NFS share path. This must be an absolute path that begins with `/`. |
  | `nfsMounts.mountPoint` | The local mount point. This must be a valid UNIX directory name. For example, if the local mount point is `sourceData`, then specify the path `/mnt/nfs/sourceData` from your training VM instance. |

  For more information, see [Where to specify compute resources](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#where_to_specify_compute_resources).

## Example: create a custom job using the gcloud CLI

1. Follow the steps in
   [Create a Python training application for a prebuilt container](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)
   to build a training application to run on Gemini Enterprise Agent Platform.

2. Create a file named `config.yaml` that describes the PSA or Private Service Connect interface config
   mount settings for your training job. Use one of the following formats:

### Private Service Connect interface


> [!WARNING]
>
> **Preview
> --- Private Service Connect interface**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

<br />

1. To use Private Service Connect interface:

   ```bash
   pscInterfaceConfig:
        network_attachment: NETWORK_ATTACHMENT_NAME
   workerPoolSpecs:
       - machineSpec:
           machineType: MACHINE_TYPE
       replicaCount: 1
       pythonPackageSpec:
          executorImageUri: PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or PRE_BUILT_CONTAINER_IMAGE_URI
          packageUris:
          -  PYTHON_PACKAGE_URIS
          pythonModule: PYTHON_MODULE
       nfsMounts:
         - server: NFS_SERVER_IP
         path: NFS_SHARE_NAME
         mountPoint: LOCAL_FOLDER
   ```

   Replace the following:
   - <var translate="no">NETWORK_ATTACHMENT_NAME</var>: The name of your network attachment.

   - <var translate="no">MACHINE_TYPE</var>: The identifier of your virtual machine type.

   - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI</var> or <var translate="no">PRE_BUILT_CONTAINER_IMAGE_URI</var>:
     The URI of a container image in Artifact Registry that will run the provided
     Python package. Gemini Enterprise Agent Platform provides a
     [wide range of executor images with pre-installed packages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)
     to meet users' various use cases.

   - <var translate="no">PYTHON_PACKAGE_URIS</var>: A comma-separated list of
     Cloud Storage URIs that specify the Python package files that
     make up the training program and its dependent packages. The maximum
     number of package URIs is 100.

   - <var translate="no">PYTHON_MODULE</var>: The Python module name to run after installing
     the packages.

   - <var translate="no">NFS_SERVER_IP</var>: The IP address of your NFS server.

   - <var translate="no">NFS_SHARE_NAME</var>: The NFS share path, which is an
     absolute path that begins with `/`.

   - <var translate="no">LOCAL_FOLDER</var>: The local mount point (UNIX directory name).

   Make sure that your network name is formatted correctly and that your NFS
   share exists in the specified network.
2. Create your custom job and pass your `config.yaml` file to the `--config`
   parameter.

   ```bash
   gcloud ai custom-jobs create \
     --region=LOCATION \
     --display-name=JOB_NAME \
     --config=config.yaml
   ```

   Replace the following:
   - <var translate="no">LOCATION</var>: Specify the region to create the job in.

   - <var translate="no">JOB_NAME</var>: A name for the custom job.

### VPC peering

1. Use VPC Peering if you want the job to use VPC Peering/PSA on the job
   or not.

   ```bash
   network: projects/PROJECT_NUMBER/global/networks/NETWORK_NAME
   workerPoolSpecs:
       - machineSpec:
           machineType: MACHINE_TYPE
         replicaCount: 1
         pythonPackageSpec:
           executorImageUri: PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or
                 PRE_BUILT_CONTAINER_IMAGE_URI
           packageUris:
             -  PYTHON_PACKAGE_URIS
           pythonModule: PYTHON_MODULE
         nfsMounts:
           - server: NFS_SERVER_IP
             path: NFS_SHARE_NAME
             mountPoint: LOCAL_FOLDER
   ```

   Replace the following:
   - <var translate="no">PROJECT_NUMBER</var>: The project ID of your Google Cloud project.

   - <var translate="no">NETWORK_NAME</var>: The name of your private or Shared VPC.

   - <var translate="no">MACHINE_TYPE</var>: The identifier of your virtual machine type.

   - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or PRE_BUILT_CONTAINER_IMAGE_URI</var>:
     The URI of a container image in Artifact Registry that will run the provided
     Python package. Gemini Enterprise Agent Platform provides a
     [wide range of executor images with pre-installed packages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)
     to meet users' various use cases.

   - <var translate="no">PYTHON_PACKAGE_URIS</var>: A comma-separated list of
     Cloud Storage URIs that specify the Python package files that
     make up the training program and its dependent packages. The maximum
     number of package URIs is 100.

   - <var translate="no">PYTHON_MODULE</var>: The Python module name to run after installing
     the packages.

   - <var translate="no">NFS_SERVER_IP</var>: The IP address of your NFS server.

   - <var translate="no">NFS_SHARE_NAME</var>: The NFS share path, which is an
     absolute path that begins with `/`.

   - <var translate="no">LOCAL_FOLDER</var>: The local mount point (UNIX directory name).

   Make sure that your network name is formatted correctly and that your NFS
   share exists in the specified network.
2. Create your custom job and pass your `config.yaml` file to the `--config`
   parameter.

   ```bash
   gcloud ai custom-jobs create \
     --region=LOCATION \
     --display-name=JOB_NAME \
     --config=config.yaml
   ```

Replace the following:

- <var translate="no">LOCATION</var>: Specify the region to create the job in.

- <var translate="no">JOB_NAME</var>: A name for the custom job.

## Limitations

- You must mount your NFS share using an IP address that is internal to your
  VPC; using public URLs isn't allowed.

- Training jobs mount NFS shares without authentication, and will fail
  if a username and password are required.

  To secure your data, set permissions
  on your NFS share. If you are using Filestore, see
  [access control](https://docs.cloud.google.com/filestore/docs/access-control.md.txt) in the Filestore
  documentation.
- You can't run two training jobs that mount NFS shares from different
  VPC networks at the same time. This is due to the
  [network peering restriction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#run-jobs-networks).