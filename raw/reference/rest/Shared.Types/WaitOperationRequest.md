# WaitOperationRequest

The request message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/wait#google.longrunning.Operations.WaitOperation`.
Fields `name` `string` The name of the operation resource to wait on.
`timeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used.

A duration in seconds with up to nine fractional digits, ending with '`s`'. Example: `"3.5s"`.

| JSON representation |
|---|
| ``` { "name": string, "timeout": string } ``` |