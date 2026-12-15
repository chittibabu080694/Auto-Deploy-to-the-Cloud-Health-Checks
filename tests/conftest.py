import subprocess
import time
import pytest
import sys
import os


from urllib.request import urlopen


@pytest.fixture(scope="session", autouse=True)
def run_app():
    base_dir = os.path.dirname(__file__)
    app_path = os.path.join(base_dir, "..", "app.py")
    process = subprocess.Popen(
        [sys.executable, app_path],
    )
    time.sleep(0.5)
    start_time = time.time()
    while True:
        try:
            urlopen("http://127.0.0.1:5000/health")
            break
        except Exception as e:
            print(e)
            if process.poll() is not None:
                raise RuntimeError("Server failed to start")
            if time.time() - start_time > 90:
                process.terminate()
                raise RuntimeError("Server failed to start")
    yield
    process.terminate()
    process.wait()
