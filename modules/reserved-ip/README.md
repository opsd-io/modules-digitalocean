<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# reserved-ip

Allocates a DigitalOcean Reserved IP and optionally assigns it to a droplet.

Typical usage:
- keep stable public endpoint independent from droplet lifecycle
- support failover/migration between droplets
- use DNS records against reserved IP instead of droplet ephemeral endpoint
