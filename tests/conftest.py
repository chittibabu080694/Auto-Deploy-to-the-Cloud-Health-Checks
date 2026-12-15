import subprocess
import time
import pytest
import sys
import os
import urllib.request


from urllib.error import URLError


@pytest.fixture(scope="session", autouse=True)
def run_app():
    base_dir = os.path.dirname(__file__)
    app_path = os.path.join(base_dir, "..", "app.py")
    process = subprocess.Popen(
        [sys.executable, app_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    time.sleep
    start_time = time.time()
    while True:
        try:
            urllib.request.urlopen("http://127.0.0.1:5000/health")
            break
        except URLError as e:
            print(e)
            if time.time() - start_time > 90:
                process.terminate()
                raise RuntimeError("Server failed to start")
    yield
    process.terminate()
    process.wait()
