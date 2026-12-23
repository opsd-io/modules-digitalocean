<img src="https://opsd.io/favicon.svg" width="16" height="18" alt=""> [OPSd](https://opsd.io/) / [DigitalOcean modules](../../README.md)

# Destroy protection v1

Select a protected source for each module that needs protection. For example,
change `./modules/managed-postgres` to `./modules/protected-v1/managed-postgres`
without changing the module label, inputs or instance keys. Keep the Git
revision pinned. Run init and inspect the plan again. Switching sources alone
preserves the module and resource addresses. Never approve an unexpected
replacement as part of this change.

| Variant | Protected resources |
| --- | --- |
| kubernetes | DOKS cluster |
| managed-database | Managed database cluster |
| managed-postgres, managed-mysql | Cluster and application database |

The versioned directory is the capability contract. Only revisions containing
these variants support this option. Relative symlinks reuse the original
module files. Keep the entire repository layout and preserve symlinks when
packaging modules. The wrappers resolve their sibling `../managed-database`
inside this directory. The JSON overrides set a literal
`lifecycle.prevent_destroy` on the existing resource declarations. Do not
change that value into a variable.

The CLI supports this policy for DOKS, PostgreSQL and MySQL. The firewall,
database user, other engines and unrelated resources are outside that policy.
To opt out, switch back to the original source and review a plan before
removing anything. Removing a whole module removes its protection. Require
an independent plan check for deletes and replacements. Direct API and
console operations bypass these rules.

Run `python3 tests/destroy_protection.py` from the repository root with
Terraform and OpenTofu on PATH. The test uses provider binaries, isolated
synthetic state, disabled refresh and a loopback endpoint. It never applies.
