"""Bundle a candidate and its configuration; contract tests are separate."""
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
profile = os.environ.get("RELEASE_PROFILE", "valid")
if profile not in {"valid", "invalid"}:
    raise SystemExit("unknown release profile")
config = (ROOT / "profiles" / f"{profile}.json").read_bytes()
manifest = {
    "profile": profile,
    "source_revision": os.environ.get("GITHUB_SHA", "local"),
    "config_sha256": hashlib.sha256(config).hexdigest(),
}
output = ROOT / "dist" / "release-candidate.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w", ZIP_DEFLATED) as bundle:
    bundle.write(ROOT / "releaseguard" / "policy.py", "releaseguard/policy.py")
    bundle.write(ROOT / "releaseguard" / "__init__.py", "releaseguard/__init__.py")
    bundle.writestr("deployment.json", config)
    bundle.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
print(f"Built {output.name} for {profile} profile")
