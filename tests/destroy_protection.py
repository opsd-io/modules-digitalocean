"""Plan with synthetic state and a loopback provider endpoint. Never apply."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

MODULES = Path(__file__).resolve().parents[1] / "modules"
TARGETS = {
    "kubernetes": "digitalocean_kubernetes_cluster.this",
    "managed-postgres": "module.cluster.digitalocean_database_cluster.this",
    "managed-mysql": "module.cluster.digitalocean_database_cluster.this",
}


def check(binary, directory):
    def run(*args, failure=None):
        result = subprocess.run([binary, *args], cwd=directory, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        if failure is None and result.returncode == 0:
            return result.stdout
        if failure and result.returncode == 1 and failure in result.stderr:
            return result.stderr
        raise RuntimeError(f"{args}: {result.stdout} {result.stderr}")

    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("TF_", "TOFU_", "DIGITALOCEAN_")) or key == "TF_CLI_CONFIG_FILE"}
    env["CHECKPOINT_DISABLE"] = "1"

    def configure(protected, tags=False):
        root = MODULES / "protected-v1" if protected else MODULES
        config = {
            "terraform": {"required_providers": {"digitalocean": {"source": "digitalocean/digitalocean"}}},
            "provider": {"digitalocean": {"token": "fixture-only", "api_endpoint": "http://127.0.0.1:1/"}},
            "module": {name: {"source": os.path.relpath(root / name, directory),
                              "name": name, "region": "fra1", "tags": ["test"] if tags else []}
                       for name in TARGETS},
        }
        (directory / "main.tf.json").write_text(json.dumps(config))
        run("init", "-backend=false", "-input=false", "-no-color")

    def plan(*args, failure=None):
        output = run("plan", "-input=false", "-refresh=false", "-no-color", "-out=plan", *args, failure=failure)
        return output if failure else json.loads(run("show", "-json", "plan"))

    configure(False)
    run("validate", "-no-color")
    initial = plan()
    # Populate state from the real provider's planned attributes without cloud access.
    resources = []
    for change in initial["resource_changes"]:
        values = change["change"]["after"]
        values["id"] = change["address"]
        if change["type"] in ("digitalocean_database_db", "digitalocean_database_user"):
            values["cluster_id"] = change["module_address"] + ".module.cluster.digitalocean_database_cluster.this"
        instance = {"attributes": values, "schema_version": 0}
        if "index" in change:
            instance["index_key"] = change["index"]
        resources.append({"module": change["module_address"], "mode": "managed", "type": change["type"],
                          "name": change["name"], "provider": f'provider["{change["provider_name"]}"]',
                          "instances": [instance]})
    (directory / "terraform.tfstate").write_text(json.dumps({"version": 4, "serial": 1, "resources": resources}))

    def actions(result):
        return {c["address"]: c["change"]["actions"] for c in result["resource_changes"]}

    targets = [f"module.{name}.{address}" for name, address in TARGETS.items()]
    protected = targets + [f"module.{name}.digitalocean_database_db.app[0]"
                           for name in TARGETS if name.startswith("managed-")]
    baseline = actions(plan())
    assert all(v in (["no-op"], ["update"]) for v in baseline.values()), baseline
    configure(True)
    run("validate", "-no-color")
    assert actions(plan()) == baseline, "Changing module sources must preserve resource addresses"
    configure(True, tags=True)
    updated = actions(plan())
    assert all(updated[t] == ["update"] for t in targets), updated

    errors = plan("-destroy", failure="cannot be destroyed")
    for address in protected:
        assert address in errors, errors
    for target in targets:
        assert target in plan(f"-replace={target}", failure="cannot be destroyed")

    # The Kubernetes override must retain the original networking precondition.
    config_path = directory / "main.tf.json"
    config = json.loads(config_path.read_text())
    config["module"]["kubernetes"]["cluster_subnet"] = "10.0.0.0/16"
    config_path.write_text(json.dumps(config))
    plan("-target=module.kubernetes", failure="cluster_subnet and service_subnet")

    configure(False)
    assert actions(plan()) == baseline
    removed = actions(plan("-destroy"))
    assert all(removed[t] == ["delete"] for t in protected), removed
    configure(True)
    # Removing a whole module also removes its lifecycle rule. The CI plan
    # verifier must reject this case independently of the current manifest.
    config = json.loads(config_path.read_text())
    del config["module"]
    config_path.write_text(json.dumps(config))
    missing = actions(plan())
    assert all(missing[t] == ["delete"] for t in protected), missing
    print(f"{Path(binary).name}: protected and unprotected plans passed")


if __name__ == "__main__":
    for binary in sys.argv[1:] or ["terraform", "tofu"]:
        with tempfile.TemporaryDirectory() as work:
            check(binary, Path(work).resolve())
