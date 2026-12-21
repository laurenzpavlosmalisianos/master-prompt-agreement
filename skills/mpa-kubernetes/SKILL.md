---
name: mpa-kubernetes
description: "Kubernetes and Gateway API release changes through Kubernetes 1.38 and Gateway API v1.7 and checks that are easy to miss. Use for any work on manifests, Helm charts, Kustomize overlays, RBAC, NetworkPolicy, Gateway API, or a cluster upgrade."
---

# Kubernetes

Current to Kubernetes 1.38.0 and Gateway API v1.7.1. The entries are the changes that are easy to miss, not the full release notes: for a change they do not mention, and for anything newer than those versions, read the release notes (https://github.com/kubernetes/kubernetes/tree/master/CHANGELOG, https://github.com/kubernetes-sigs/gateway-api/releases) before relying on this file.

## Manifests

- A successful render does not mean the API server, admission chain, or controller will accept the resource. An admission denial is a policy to understand, not an obstacle to route around.
- Reference release images by digest and name the rollback path for rollout, Service, Ingress, Secret, configuration, and storage changes.

## Security and tenancy

- Check `securityContext` settings (`runAsNonRoot`, `allowPrivilegeEscalation: false`, dropped capabilities, `seccompProfile`, `readOnlyRootFilesystem`) and set `automountServiceAccountToken: false` on the PodSpec or ServiceAccount when API access is unneeded.
- Prevent workloads from obtaining node credentials through cloud instance metadata. On EC2, require IMDSv2 and use a response hop limit of 1 where workloads do not need IMDS; restrict `hostNetwork` separately and verify isolation. Give workloads scoped identities and check node dependencies before disabling metadata.
- A cross-namespace Gateway API reference needs a `ReferenceGrant` in the target namespace, except attachment to a Gateway, which the listener's `allowedRoutes` (or, for a ListenerSet in Gateway API 1.5+, the Gateway's `allowedListeners`) controls; do not loosen either to make routing work.
- For live debugging, use ephemeral debug containers; do not add shells or tools to production images.

## Cluster access

- Say plainly when no server-side validation, policy engine, or cluster access was available.

## Cluster upgrade order

Upgrade one minor version at a time, starting from the newest patch release of the current one, in the order of the version skew policy:

1. Every kube-apiserver instance, once the admission webhooks can handle the new resource versions. The API server does not skip a minor version.
2. kube-controller-manager, kube-scheduler, and cloud-controller-manager, in any order, after every API server they talk to.
3. The kubelet, node by node, after draining the node: a minor kubelet upgrade in place is not supported.
4. kube-proxy.

The kubelet and kube-proxy may stay up to three minor versions behind the API server and are never newer than it; a node three versions behind is upgraded before the control plane moves again.

## Release changes, newest first

- Require 1.38.0, 1.37.4, 1.36.8, or 1.35.12 for kube-apiserver and kube-controller-manager, and client-go v0.38.0, v0.37.4, v0.36.8, or v0.35.12 in controllers built on it. Older releases let a user who can write CRDs crash kube-apiserver or run code in it through the JSONPath `range` keyword in an `additionalPrinterColumns[].jsonPath` (CVE-2026-124275), and let a crafted owner reference send the garbage collector to a proxy subresource, which leaks its service account token (CVE-2026-126533). On a cluster below these releases, write no `range` into a printer column `jsonPath`.
- 1.38: OIDC JWK parsing rejects RSA keys larger than 4096 bits, so tokens signed with those keys fail verification (other supported keys from the same issuer still work). In kubelet env files, separate a comment from a single-quoted value with a space or tab, and put a literal `#` inside the quotes; invalid entries can prevent container startup. On Windows, `node_memory_working_set_bytes`, `pod_memory_working_set_bytes`, and `container_memory_working_set_bytes` report committed memory instead of working set, which can raise `kubectl top`, alerts, and autoscaling readings without a workload change.
- 1.38: removed feature gates (`PodSchedulingReadiness`, `SeparateTaintEvictionController`, `DynamicResourceAllocation`, `RecoverVolumeExpansionFailure`, `SupplementalGroupsPolicy`, `CustomResourceFieldSelectors`, `CRDValidationRatcheting`, `AggregatedDiscoveryRemoveBetaType`) fail component startup if left in `--feature-gates`, and `DRADeviceTaints`, `DRADeviceTaintRules`, `DRADeviceBindingConditions`, `DRAPartitionableDevices`, `StrictIPCIDRValidation`, `PodCertificateRequest`, `WatchList`, `WatchListClient`, and the WebSocket streaming gates are locked enabled at the default emulation version (`KUBECTL_REMOTE_COMMAND_WEBSOCKETS` and `KUBECTL_PORT_FORWARD_WEBSOCKETS` are removed; `kubectl` always uses WebSockets with SPDY fallback for `exec`, `attach`, `cp`, and `port-forward`). Stable from 1.38: `PodLevelResources`, `InPlacePodLevelResourcesVerticalScaling`, and `kuberc` (`kubectl.config.k8s.io/v1`; `v1alpha1` is deprecated). The `apidiscovery.k8s.io/v2beta1` Go types (`k8s.io/api/apidiscovery/v2beta1`) are removed.
- 1.37: on nodes with SELinux, a volume whose CSIDriver sets `seLinuxMount: true` is mounted with the Pod's label and is no longer relabelled file by file, so two Pods with different labels cannot share it on one node and the second fails to start. `securityContext.seLinuxChangePolicy: Recursive` on the Pod keeps the old behaviour.
- 1.37: a static Pod that references a Secret, a ConfigMap, or another API object is refused; the kubelet has denied these since 1.34 and the opt-out is gone. kube-proxy warns when `mode` is unset, because the default is to move from `iptables` to `nftables`; `ipvs` mode is deprecated since 1.35 and planned for removal in 1.40. Admission webhooks no longer receive TokenReview and access review requests by default. `kubectl run -f` and kube-dns are deprecated. kubeadm no longer reads its `v1beta3` configuration; convert to `v1beta4` with `kubeadm config migrate` from an earlier release before the upgrade.
- 1.36: Service `spec.externalIPs` is deprecated and returns a warning; kube-proxy support is to go off by default in 1.40 at the earliest and for good in 1.43 at the earliest. Use a LoadBalancer or NodePort Service or Gateway API. `gitRepo` volumes no longer run (off by default since 1.33); fetch with an init container. The API server rejects an IP or CIDR value with leading zeros or with host bits set, such as `192.0.2.5/24`. Stable from this release: user namespaces (`hostUsers: false`), image volumes, and MutatingAdmissionPolicy in `admissionregistration.k8s.io/v1`. For user namespaces, from 1.37.3, 1.36.7, and 1.35.11 the kubelet refuses to start when the subordinate ID range of the `kubelet` user in `/etc/subuid` or `/etc/subgid` reaches 4294967295, or while a Pod on the node still holds a range that does.
- Ingress NGINX, the `ingress-nginx` controller, is retired and gets no further fixes, security fixes included. Build nothing new on it; move to Gateway API (`ingress2gateway` converts Ingress resources) or to a maintained Ingress controller.
- 1.35: the kubelet does not start on a cgroup v1 node unless `failCgroupV1: false` is set. It also checks pull credentials for an image that is already on the node: a Pod that uses a private image pulled for another Pod needs credentials of its own, with `imagePullPolicy: IfNotPresent` or `Never` as well; images loaded onto the node outside the kubelet are exempt by default. CPU and memory of a running Pod can be changed through its `resize` subresource. The kubelet flag `--pod-infra-container-image` is removed, and a kubelet that still gets it does not start.
- 1.34: Service `trafficDistribution: PreferClose` is deprecated; `PreferSameZone` means the same, and `PreferSameNode` is new. A Pod that sets `host` in a probe or a lifecycle handler no longer meets the Baseline Pod Security standard, and so not Restricted either. Dynamic Resource Allocation is stable in `resource.k8s.io/v1`.
- 1.33: the `v1` Endpoints API is deprecated and warns on every read and write; use EndpointSlices. The annotation `service.kubernetes.io/topology-mode` is deprecated in favour of `trafficDistribution`. Sidecars are stable as init containers with `restartPolicy: Always`.
- No beta or stable API version stops being served in 1.33 to 1.37; alpha versions do.
- Gateway API 1.7.1, Experimental `ExternalAuth`: for HTTP authorization, an empty `http.allowedResponseHeaders` copies no authorization-response headers into the backend request. List only the headers the backend needs. Reject control and routing headers in that list, and verify that the implementation also rejects headers named by the authorization response's `Connection` field.
- Gateway API 1.7.1 requires HTTP 413 when a request body exceeds a positive `forwardBody.maxSize`; an unset or zero limit disables body forwarding. Check existing filters, the installed Experimental CRDs and `external-auth-headers.gateway.networking.k8s.io` ValidatingAdmissionPolicy and binding, and the controller's behaviour before relying on these protections.
- Gateway API 1.7: HTTPRoute `retry` (`codes`, `attempts`, `backoff`) is in the Standard channel; `attempts` defaults to 1, and 0 turns retries off. Rule names must be unique within an HTTPRoute or GRPCRoute.
- Gateway API 1.6: TCPRoute and UDPRoute are `v1`, and their `v1alpha2` versions are deprecated.
- Gateway API 1.5: the HTTPRoute CORS filter is in the Standard channel. The ValidatingAdmissionPolicy `safe-upgrades.gateway.networking.k8s.io` refuses experimental CRDs on top of Standard ones and a downgrade below 1.5; delete it first when either is intended.
