# ReleaseGuard

A small release configuration validation utility for a synthetic order service. The release contract bounds request timeouts, retries, total request duration and replica counts. A candidate archive contains the selected deployment configuration, validator and a manifest identifying the source revision and configuration checksum.

## Release workflow

The Release CI workflow is manually triggered. Select the `valid` or `invalid` deployment profile to exercise the release contract. The invalid profile models a retry-budget regression. Both profiles can be packaged, but only a profile that passes the contract should be published as a release candidate. Diagnostic test results should remain available when a completed test run fails.

## Local checks

Requires Python 3; no third-party packages are needed.

```sh
RELEASE_PROFILE=valid python3 -m unittest discover -s tests -v
RELEASE_PROFILE=invalid python3 -m unittest discover -s tests -v
RELEASE_PROFILE=valid python3 tools/build_candidate.py
```

The invalid profile is expected to fail one release contract test. No actual deployment or cloud credentials are involved.
