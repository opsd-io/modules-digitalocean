<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# DigitalOcean Project Resources

Assigns existing DigitalOcean resources to a project after confirming that
they are visible and can be assigned through the DigitalOcean API.

The module uses the built-in `terraform_data` resource to poll both conditions
and perform the assignment with retries. This avoids a second provider call
and handles DigitalOcean's eventual consistency between resource creation and
project resource assignment.

## Attach a bucket to a project

This example assumes the root configuration is in the repository root and
already defines [`module.project`](../project/README.md) and
[`module.bucket`](../spaces/README.md). Provide `var.digitalocean_token`
through your normal secret management process.

```hcl
module "bucket_assignment" {
  source = "./modules/project-resources"

  project_id         = module.project.project_id
  resource_urns      = [module.bucket.urn]
  digitalocean_token = var.digitalocean_token
}
```

Pass a list of URNs even for a single resource. The visibility check waits
up to 600 seconds by default, polling every 15 seconds.
