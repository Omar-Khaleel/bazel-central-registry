from pathlib import Path
import sys
import importlib.util
import os

bcr_root = Path(r"C:\Users\x66\Desktop\test\bazelbuuild\bazel-central-registry").resolve()
ci_root = Path(r"C:\Users\x66\Desktop\test\bazelbuuild\continuous-integration").resolve()

# ???: bazelci.py ????? ???? buildkite
sys.path.insert(0, str(ci_root / "buildkite"))

bcr_presubmit_path = ci_root / "buildkite" / "bazel-central-registry" / "bcr_presubmit.py"
spec = importlib.util.spec_from_file_location("bcr_presubmit", bcr_presubmit_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

os.chdir(bcr_root)

cfg = mod.get_test_module_task_config("foo", "1.0")

print("=" * 80)
print("[+] Loaded downstream config from overwritten presubmit.yml")
print("=" * 80)
print(cfg)

print("\n" + "=" * 80)
print("[+] Key proof fields")
print("=" * 80)

tasks = cfg.get("tasks", {})
for task_id, task_cfg in tasks.items():
    print("task_id       :", task_id)
    print("task_name     :", task_cfg.get("name"))
    print("platform      :", task_cfg.get("platform"))
    print("shell_commands:", task_cfg.get("shell_commands"))
    print("-" * 40)
