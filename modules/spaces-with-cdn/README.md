<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# spaces-with-cdn

Creates a DigitalOcean Spaces bucket with optional CDN endpoint.

This module wraps `modules/spaces` (bucket core) and adds CDN resources.

Typical usage:
- host static frontend assets
- expose content through DigitalOcean CDN
- attach bucket URN to project governance modules

## Outputs

- `bucket_id`, `bucket_name`
- `bucket_urn`, `urn`
- `bucket_domain_name`, `bucket_endpoint`
- `cdn_id`, `cdn_endpoint`

## Project attachment

- This module does not accept `project_id` directly.
- To attach an existing resource, include its `urn` in `resource_urns` on
  [project-resources](../project-resources/README.md) and pass the target `project_id`.
  `project-resources` also requires `digitalocean_token` for its visibility check.
- The module does not expose a separate attachment for the CDN endpoint.
