# FVM Workshop SDK

An SDKcraft package for [FVM](https://fvm.app/), the Flutter Version Manager.
It bundles FVM for Ubuntu 22.04 and 24.04 on amd64.

## Try it

Install SDKcraft, Workshop, and LXD, then run:

```bash
sdkcraft try
workshop launch
workshop shell
```

Inside the workshop, run `fvm --version` or `fvm --help`. The example
`workshop.yaml` uses the locally packaged `try-fvm` SDK on Ubuntu 24.04.

Run the integration tests with `sdkcraft test`. The SDK downloads the pinned
upstream release while building; when updating the version in `VERSION`,
also update its SHA-256 checksum from the upstream release.

`install.sh` is the upstream FVM installer, included for reference; the SDK
packages the release archive directly rather than running the installer.

## CI and releases

GitHub Actions runs the SDKcraft build and Spread tests on pushes and pull
requests using Canonical's shared SDK workflows. A daily check opens a pull
request when a new stable FVM release is available, updating `VERSION` and
the Linux x64 archive checksum together, and dispatches the build workflow
against the update branch so its tests run before merge. After a version
update is merged to `main` and tests pass, CI creates a `v<VERSION>` GitHub
release and publishes both Ubuntu platform builds to `latest/edge`.

Independently published GitHub releases also trigger an edge upload. To retry
an upload, run **Publish GitHub release to edge** with the release tag. To
promote tested edge builds, run **Promote SDK revisions to stable** with the
Store revision number for each Ubuntu base; this releases those existing
revisions to `latest/stable` without rebuilding them.

Repository setup:

- Register the `fvm` name in the production SDK Store and add exported
  SDKcraft credentials as the `SDKCRAFT_STORE_CREDENTIALS_PROD` Actions secret.
- Allow GitHub Actions to create pull requests in repository settings. The
  updater uses the built-in `GITHUB_TOKEN`; because pull requests opened with
  that token do not trigger workflows automatically, the updater dispatches
  the build workflow against the update branch instead.
- The GitHub-hosted x64 runner needs LXD nested-VM support and sufficient disk
  space for SDKcraft and Spread. Verify this on the first Actions run.
