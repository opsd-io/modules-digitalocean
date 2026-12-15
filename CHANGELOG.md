# Changelog

## [0.3.1](https://github.com/opsd-io/modules-digitalocean/compare/v0.3.0...v0.3.1) (2026-12-15)


### Bug Fixes

* **modules:** restrict DOKS edits to rendered resources ([#31](https://github.com/opsd-io/modules-digitalocean/issues/31)) ([7cfde1a](https://github.com/opsd-io/modules-digitalocean/commit/7cfde1a9f6952dd93f8b0e2b7d67e8018c4f1ab9))

## [0.3.0](https://github.com/opsd-io/modules-digitalocean/compare/v0.2.0...v0.3.0) (2026-12-14)


### Features

* **release:** add App checks to module qualification ([#26](https://github.com/opsd-io/modules-digitalocean/issues/26)) ([5568350](https://github.com/opsd-io/modules-digitalocean/commit/556835080492683a45745c6d145231ba1a161eb1))


### Bug Fixes

* **ci:** restore release qualification exemptions for ordinary PRs ([#30](https://github.com/opsd-io/modules-digitalocean/issues/30)) ([07bc43e](https://github.com/opsd-io/modules-digitalocean/commit/07bc43ea22c8128595f53096cba81fdaa4fdc0c0))
* **modules:** enforce destroy protection for DOKS and managed databases ([#29](https://github.com/opsd-io/modules-digitalocean/issues/29)) ([3341a69](https://github.com/opsd-io/modules-digitalocean/commit/3341a69d647a24f224674564d942adaafa078677))

## [0.2.0](https://github.com/opsd-io/modules-digitalocean/compare/v0.1.0...v0.2.0) (2026-10-02)


### Features

* **modules:** add DOKS bastion module ([3e09446](https://github.com/opsd-io/modules-digitalocean/commit/3e094465a6cc54837d23371eca4a6291c4e20788))
* **modules:** provision and harden DOKS bastion access ([#22](https://github.com/opsd-io/modules-digitalocean/issues/22)) ([3e09446](https://github.com/opsd-io/modules-digitalocean/commit/3e094465a6cc54837d23371eca4a6291c4e20788))


### Bug Fixes

* **modules:** align kubernetes layer defaults ([06cb905](https://github.com/opsd-io/modules-digitalocean/commit/06cb9051f4fbb2a060cac3190147b49cc08d6879))
* **modules:** align Kubernetes layer defaults ([#20](https://github.com/opsd-io/modules-digitalocean/issues/20)) ([06cb905](https://github.com/opsd-io/modules-digitalocean/commit/06cb9051f4fbb2a060cac3190147b49cc08d6879))

## [0.1.0](https://github.com/opsd-io/modules-digitalocean/compare/v2.1.0...v0.1.0) (2026-09-21)


### ⚠ BREAKING CHANGES

* **modules:** rename Redis module to Valkey ([#7](https://github.com/opsd-io/modules-digitalocean/issues/7))

### Features

* add DigitalOcean provider catalog and Kubernetes foundation blueprint ([#5](https://github.com/opsd-io/modules-digitalocean/issues/5)) ([a1d9e7b](https://github.com/opsd-io/modules-digitalocean/commit/a1d9e7bdc2fc42474489e7ca663e7a558c701ef3))
* add shared workflows ([98e1c3d](https://github.com/opsd-io/modules-digitalocean/commit/98e1c3d0e03fc0bc00744f01fd12d3d75989920d))
* add shared workflows ([8d7a457](https://github.com/opsd-io/modules-digitalocean/commit/8d7a457ef0d23ac7ec46db68309c69dfa8cbde7c))
* migrate DigitalOcean modules ([#4](https://github.com/opsd-io/modules-digitalocean/issues/4)) ([bad136f](https://github.com/opsd-io/modules-digitalocean/commit/bad136f2a893ccc4ab68a564d6abf8567cbb17e4))
* **modules:** add project resource assignment module ([#9](https://github.com/opsd-io/modules-digitalocean/issues/9)) ([4c7d0d5](https://github.com/opsd-io/modules-digitalocean/commit/4c7d0d505023d83690de260964b9094f7d0b1a57))
* **modules:** rename Redis module to Valkey ([#7](https://github.com/opsd-io/modules-digitalocean/issues/7)) ([a73a0c9](https://github.com/opsd-io/modules-digitalocean/commit/a73a0c9ba4b6d046c31fe97d0994c438b1d4b04a))
* provider catalog kuberetes foundation ([a1d9e7b](https://github.com/opsd-io/modules-digitalocean/commit/a1d9e7bdc2fc42474489e7ca663e7a558c701ef3))


### Bug Fixes

* **ci:** identify qualification runs uniquely ([#18](https://github.com/opsd-io/modules-digitalocean/issues/18)) ([ca2e8bc](https://github.com/opsd-io/modules-digitalocean/commit/ca2e8bcabf6346d64dd172c256bb9f6bff29ab04))
* **modules:** parse project resource urn types ([#11](https://github.com/opsd-io/modules-digitalocean/issues/11)) ([341222c](https://github.com/opsd-io/modules-digitalocean/commit/341222ceca0933d7764fea9ef5bd9b4c18ed5fab))
* **modules:** parse resource urn types ([341222c](https://github.com/opsd-io/modules-digitalocean/commit/341222ceca0933d7764fea9ef5bd9b4c18ed5fab))
* **release:** reset first module release to 0.1.0 ([#15](https://github.com/opsd-io/modules-digitalocean/issues/15)) ([7ed85a6](https://github.com/opsd-io/modules-digitalocean/commit/7ed85a65ca0bdca5b9d94372a102bc419e874d7d))

## [2.1.0](https://github.com/opsd-io/modules-digitalocean/compare/v2.0.0...v2.1.0) (2026-09-17)


### Features

* **modules:** add project resource assignment module ([#9](https://github.com/opsd-io/modules-digitalocean/issues/9)) ([4c7d0d5](https://github.com/opsd-io/modules-digitalocean/commit/4c7d0d505023d83690de260964b9094f7d0b1a57))

## [2.0.0](https://github.com/opsd-io/modules-digitalocean/compare/v1.0.0...v2.0.0) (2026-09-17)


### ⚠ BREAKING CHANGES

* **modules:** rename Redis module to Valkey ([#7](https://github.com/opsd-io/modules-digitalocean/issues/7))

### Features

* **modules:** rename Redis module to Valkey ([#7](https://github.com/opsd-io/modules-digitalocean/issues/7)) ([a73a0c9](https://github.com/opsd-io/modules-digitalocean/commit/a73a0c9ba4b6d046c31fe97d0994c438b1d4b04a))

## 1.0.0 (2026-09-15)


### Features

* add DigitalOcean provider catalog and Kubernetes foundation blueprint ([#5](https://github.com/opsd-io/modules-digitalocean/issues/5)) ([a1d9e7b](https://github.com/opsd-io/modules-digitalocean/commit/a1d9e7bdc2fc42474489e7ca663e7a558c701ef3))
* add shared workflows ([98e1c3d](https://github.com/opsd-io/modules-digitalocean/commit/98e1c3d0e03fc0bc00744f01fd12d3d75989920d))
* add shared workflows ([8d7a457](https://github.com/opsd-io/modules-digitalocean/commit/8d7a457ef0d23ac7ec46db68309c69dfa8cbde7c))
* migrate DigitalOcean modules ([#4](https://github.com/opsd-io/modules-digitalocean/issues/4)) ([bad136f](https://github.com/opsd-io/modules-digitalocean/commit/bad136f2a893ccc4ab68a564d6abf8567cbb17e4))
* provider catalog kuberetes foundation ([a1d9e7b](https://github.com/opsd-io/modules-digitalocean/commit/a1d9e7bdc2fc42474489e7ca663e7a558c701ef3))
