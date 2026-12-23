<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# managed-valkey

Valkey wrapper over `managed-database`.

## What this module manages

- Valkey cluster via `managed-database`
- optional firewall rules (forwarded to core module)

## Key inputs

- `name` (required)
- `valkey_version` (default `8`)
- `region` (required)
- `size` (default `db-s-1vcpu-1gb`)
- `node_count`
- `firewall_rules` (optional)
- `private_network_uuid` (optional)
- `project_id` (optional)

## Outputs

- `cluster_id`, `cluster_urn`, `urn`
- `host`, `private_host`, `port`
- `password` (sensitive)
- `uri`, `private_uri` (sensitive)

## Project attachment

- Set `project_id` to assign the cluster to a project during creation.
- To attach an existing resource, include its `urn` in `resource_urns` on
  [project-resources](../project-resources/README.md) and pass the target `project_id`.
  `project-resources` also requires `digitalocean_token` for its visibility check.
