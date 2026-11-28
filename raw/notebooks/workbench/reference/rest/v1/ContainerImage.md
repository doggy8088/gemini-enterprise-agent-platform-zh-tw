# ContainerImage

Definition of a container image for starting a notebook instance with the environment installed in a container.

| JSON representation |
|---|
| ``` { "repository": string, "tag": string } ``` |

| Fields ||
|---|---|
| `repository` | `string` Required. The path to the container image repository. For example: `gcr.io/{projectId}/{imageName}` |
| `tag` | `string` The tag of the container image. If not specified, this defaults to the latest tag. |