"""Run the manuscript's isolated probes: python probe_components.py PATH_TO_CORTEX.

Requires Git, Python 3.10+ and a Node release with native TypeScript stripping.
Emits JSON to stdout. Extracts only the pinned component sources to a temp folder.
"""
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
from types import SimpleNamespace

REVISION = "5567488f9c9971e9d96eb7e22e6c8c2c95c34da2"
HERE = Path(__file__).resolve().parent


def snapshot(repo, path):
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{REVISION}:{path}"])


def permission_cases():
    from components.permissions import ToolPermissionManager

    os.environ["AGENT_TOOL_PERMISSION_MANAGER_ENABLED"] = "true"
    manager = ToolPermissionManager()
    records = []
    for enabled in (False, True):
        metadata = {"permission_guard": "desktop_control", "full_control_enabled": enabled}
        context = SimpleNamespace(get_metadata=metadata.get)
        for request in ({"action": "status"}, {"action": "click", "x": 10, "y": 20}):
            decision = manager.evaluate("cua_computer", request, context)
            records.append({"fullControl": enabled, "action": request["action"],
                            "allowed": decision.allowed, "code": decision.code})
    return records


def main(repo):
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        package = root / "components"
        package.mkdir()
        (package / "__init__.py").touch()
        for name in ("permissions.py", "full_control.py", "cua_constants.py"):
            (package / name).write_bytes(snapshot(repo, f"backend/app/tools/{name}"))
        sys.path.insert(0, work)
        decisions = permission_cases()
        controller = root / "controller.mts"
        controller.write_bytes(snapshot(repo, "frontend/src/companion/vrm/MishaLipSyncController.ts"))
        output = subprocess.check_output(["node", str(HERE / "probe-companion.mjs"), str(controller)])
        print(json.dumps({
            "revision": REVISION, "python": platform.python_version(), "os": platform.system(),
            "node": subprocess.check_output(["node", "--version"], text=True).strip(),
            "permission": decisions, "companion": json.loads(output)
        }, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
