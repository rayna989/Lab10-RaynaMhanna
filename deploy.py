"""Simple local deployment script for Lab 10 (Rayna Mhanna, 202404585).

Copies the application into a deployment folder, writes a version file,
and runs a smoke test on the deployed copy.
"""
import importlib.util
import os
import shutil
import sys
from datetime import datetime

DEPLOY_DIR = os.environ.get("DEPLOY_DIR", "deploy_target")
FILES_TO_DEPLOY = ["app.py", "requirements.txt"]


def deploy(target_dir=DEPLOY_DIR):
    os.makedirs(target_dir, exist_ok=True)
    for name in FILES_TO_DEPLOY:
        shutil.copy2(name, os.path.join(target_dir, name))
        print(f"Copied {name} -> {target_dir}/{name}")

    build = os.environ.get("BUILD_NUMBER", "local")
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(os.path.join(target_dir, "VERSION.txt"), "w") as f:
        f.write(f"build={build}\ndeployed_at={stamp}\n")
    print(f"Wrote VERSION.txt (build {build}, {stamp})")
    return target_dir


def smoke_test(target_dir=DEPLOY_DIR):
    path = os.path.join(target_dir, "app.py")
    spec = importlib.util.spec_from_file_location("deployed_app", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.greet("World")
    print(f"Smoke test output: {result}")
    return result == "Hello, World from Rayna Mhanna!"


if __name__ == "__main__":
    target = deploy()
    if not smoke_test(target):
        print("Deployment smoke test FAILED")
        sys.exit(1)
    print("Deployment successful!")
