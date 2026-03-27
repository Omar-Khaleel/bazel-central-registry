from pathlib import Path
import shutil
import tempfile

repo_root = Path(r"C:\Users\x66\Desktop\test\bazelbuuild\bazel-central-registry").resolve()

# هذا يحاكي الفكرة الضعيفة: source_root يصبح المسار المطلق الذي نحدده
strip_prefix = str(repo_root)

output_dir = Path(tempfile.mkdtemp()).joinpath("source_root")

overlay_file = Path(r"modules\foo\1.0\presubmit.yml")
overlay_src = repo_root / "modules" / "foo" / "1.0" / "overlay" / "modules" / "foo" / "1.0" / "presubmit.yml"

source_root = output_dir.joinpath(strip_prefix)
overlay_dst = source_root / overlay_file

print("[+] repo_root   =", repo_root)
print("[+] output_dir  =", output_dir)
print("[+] strip_prefix=", strip_prefix)
print("[+] source_root =", source_root)
print("[+] overlay_src =", overlay_src)
print("[+] overlay_dst =", overlay_dst)

# نفس منطق التحقق الضعيف
overlay_dst.resolve().relative_to(source_root.resolve())

overlay_dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(overlay_src, overlay_dst)

print("[+] copied successfully")