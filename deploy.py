import json, os, shutil, signal, subprocess, sys, time, urllib.request
from pathlib import Path

target = Path.home() / "gha-local-app"
target.mkdir(exist_ok=True)
pid_file = target / "app.pid"
version = os.environ.get("GITHUB_SHA", "local")[:7]

# Stop the previous version, if it is running
if pid_file.exists():
    try:
        os.kill(int(pid_file.read_text()), signal.SIGTERM)
        time.sleep(1)
    except OSError:
        pass

shutil.copy("app.py", target / "app.py")
(target / "version.txt").write_text(version)

# Start the new version so it keeps running after this script exits
if os.name == "nt":
    options = {"creationflags": subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
else:
    options = {"start_new_session": True}

with open(target / "app.log", "a") as log:
    process = subprocess.Popen(
        [sys.executable, str(target / "app.py")],
        stdin=subprocess.DEVNULL, stdout=log, stderr=log, **options,
    )
pid_file.write_text(str(process.pid))

# Health check: the running app must report the new version
for _ in range(10):
    time.sleep(1)
    try:
        with urllib.request.urlopen("http://127.0.0.1:8000", timeout=2) as response:
            if json.load(response)["version"] == version:
                print(f"Deployed {version} at http://localhost:8000")
                sys.exit(0)
    except OSError:
        pass

sys.exit("Health check failed. See app.log in " + str(target))
