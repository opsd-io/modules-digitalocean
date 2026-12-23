<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# vpc

Creates a DigitalOcean VPC for private networking between resources.

## What this module manages

- `digitalocean_vpc`

## Key inputs

- `name` (required)
- `region` (required)
- `description` (optional)
- `ip_range` (optional)

## Outputs

- `id`, `urn`, `name`, `region`, `ip_range`
