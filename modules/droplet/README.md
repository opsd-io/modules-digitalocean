<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# droplet

Creates a single DigitalOcean Droplet VM.

Typical usage:
- baseline VM workloads
- single-node environments
- building block for multi-node and load-balanced blueprints

Key capabilities:
- attach additional block storage volumes (`volume_ids`)
- install SSH keys through generated cloud-init user configuration

Cloud-init precedence:
- if `user_data` is set, module uses it directly
- otherwise, when `cloudinit_ssh_authorized_keys` is non-empty, module generates cloud-init for provisioning user
