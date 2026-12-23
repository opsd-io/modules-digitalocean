<a href="https://opsd.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://opsd.io/logo_white.svg">
    <img src="https://opsd.io/logo_dark.svg" alt="OPSd" width="136" height="44">
  </picture>
</a>

# DigitalOcean modules

Build a Kubernetes environment with the OPSd CLI or use individual
Terraform and OpenTofu modules in your own project.

[Try the CLI locally](https://opsd.io/docs/local-preview) · [Check capabilities](https://opsd.io/docs/digitalocean/cloud-providers#capabilities) · [Review costs](https://opsd.io/docs/doks-evaluation#worker-costs)

## Start with the Kubernetes blueprint

The [Kubernetes foundation](blueprints/kubernetes-foundation.yaml) defines
a DigitalOcean project, VPC and DOKS cluster. Its editable settings let you
scale the worker pool, add up to two managed databases (PostgreSQL or MySQL)
and add a Valkey cache.

The catalog below also contains standalone modules. This blueprint does
not let you add standalone load balancers, Spaces buckets or CDN endpoints
as manifest edits. Check the blueprint at your selected module revision
before changing an existing environment.

## Module catalog

| Area | Modules |
| --- | --- |
| Project and access | [project](modules/project/README.md), [project-resources](modules/project-resources/README.md), [bastion](modules/bastion/README.md) |
| Networking | [vpc](modules/vpc/README.md), [firewall](modules/firewall/README.md), [load-balancer](modules/load-balancer/README.md), [reserved-ip](modules/reserved-ip/README.md) |
| Compute and images | [kubernetes](modules/kubernetes/README.md), [droplet](modules/droplet/README.md), [container-registry](modules/container-registry/README.md) |
| Managed data | [managed-database](modules/managed-database/README.md), [managed-postgres](modules/managed-postgres/README.md), [managed-mysql](modules/managed-mysql/README.md), [managed-valkey](modules/managed-valkey/README.md) |
| Object storage | [spaces](modules/spaces/README.md), [spaces-with-cdn](modules/spaces-with-cdn/README.md) |
| Domains and TLS | [dns-zone](modules/dns-zone/README.md), [dns-record](modules/dns-record/README.md), [certificate](modules/certificate/README.md) |
| Lifecycle | [protected-v1](modules/protected-v1/README.md) |

Use [project-resources](modules/project-resources/README.md) to attach
existing resources to a project by URN. Review [destroy protection](modules/protected-v1/README.md)
before migrating a cluster or a database.

See the [contribution guide](https://github.com/opsd-io/.github/blob/main/CONTRIBUTING.md)
for module checks, scenario coverage and release validation.
