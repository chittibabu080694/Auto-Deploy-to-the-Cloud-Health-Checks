import os
import subprocess
import sys
import time
from urllib.request import urlopen
import pytest


@pytest.fixture(scope="session", autouse=True)
def run_app():
    app_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "app.py"
    )
    process = subprocess.Popen(
        [sys.executable, app_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    start_time = time.time()
    while True:
        try:
            with urlopen("http://127.0.0.1:5000/health", timeout=1) as response:
                if response.status == 200:
                    break
        except Exception as e:
            if process.poll() is not None:
                _, stderr = process.communicate()
                raise RuntimeError(
                    f"Server failed to start (exit code {process.returncode}):\n{stderr}"
                )
            if time.time() - start_time > 90:
                process.terminate()
                process.wait()
                raise RuntimeError(f"Server failed to start within 90s: {e}")
            time.sleep(0.5)

    yield

    process.terminate()
    process.wait()
