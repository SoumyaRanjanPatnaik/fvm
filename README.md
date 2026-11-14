# FVM Workshop SDK

An SDKcraft package for [FVM](https://fvm.app/), the Flutter Version Manager.
It bundles FVM 4.3.2 for Ubuntu 22.04 and 24.04 on amd64.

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
upstream release while building; when updating the version in `sdkcraft.yaml`,
also update its SHA-256 checksum from the upstream release.

`install.sh` is the upstream FVM installer, included for reference; the SDK
packages the release archive directly rather than running the installer.
