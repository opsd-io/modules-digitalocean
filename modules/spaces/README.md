<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# spaces

Creates a DigitalOcean Spaces bucket without CDN.

Use this module when you only need object storage and want CDN concerns
handled separately.

## Outputs

- `bucket_id`, `bucket_name`
- `bucket_urn`, `urn`
- `bucket_domain_name`, `bucket_endpoint`

## Project attachment

- This module does not accept `project_id` directly.
- To attach an existing resource, include its `urn` in `resource_urns` on
  [project-resources](../project-resources/README.md) and pass the target `project_id`.
  `project-resources` also requires `digitalocean_token` for its visibility check.
