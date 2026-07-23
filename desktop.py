'''

import subprocess
import sys
import time
from pathlib import Path

import webview


PROJECT_ROOT = Path(__file__).resolve().parent
REQUIREMENTS_FILE = PROJECT_ROOT / "requirements.txt"

# You can change this port number if you want to run multiple instances of the app or if this port is already in use.
# Just make sure to update the APP_URL variable below accordingly.

STREAMLIT_PORT = "8501"
APP_URL = f"http://127.0.0.1:{STREAMLIT_PORT}"


def install_requirements():
    if not REQUIREMENTS_FILE.exists():
        raise FileNotFoundError("requirements.txt was not found.")

    subprocess.check_call([
        sys.executable,
        "-m",
        "pip",
        "install",
        "-r",
        str(REQUIREMENTS_FILE),
        "--disable-pip-version-check"
    ])

    # Make sure any changes to the requirements.txt file are saved before running this program.
    # This will ensure that all required packages are installed and up to date.
    # Otherwise, you may run into errors when running the program.


def start_streamlit_server():
    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "main.py",
        "--server.headless=true",
        "--server.address=127.0.0.1",
        f"--server.port={STREAMLIT_PORT}",
        "--browser.gatherUsageStats=false"
    ]

    return subprocess.Popen(
        command,
        cwd=PROJECT_ROOT
    )


def open_desktop_window():
    webview.create_window(
        title="SDAD - Simple Data Audit Dashboard",
        url=APP_URL,
        width=1400,
        height=900,
        resizable=True
    )

    webview.start()


def run_desktop_app():
    install_requirements()

    streamlit_process = start_streamlit_server()

    try:
        time.sleep(3)
        open_desktop_window()

    finally:
        streamlit_process.terminate()


if __name__ == "__main__":
    run_desktop_app()

'''