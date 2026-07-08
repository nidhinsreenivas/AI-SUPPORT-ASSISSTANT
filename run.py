import subprocess
import sys
import time
import webbrowser

print("=" * 60)
print("Starting AI Support Analytics Assistant...")
print("=" * 60)

# Start FastAPI
api_process = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "uvicorn",
        "main:app",
        "--host",
        "127.0.0.1",
        "--port",
        "8000",
    ]
)

# Wait for API to start
time.sleep(3)

# Start Streamlit
ui_process = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "ui/streamlit_app.py",
    ]
)

# Wait for Streamlit
time.sleep(3)

# Open Streamlit automatically
webbrowser.open("http://localhost:8501")

print("\nApplication started successfully!")
print("-" * 60)
print("FastAPI Docs : http://127.0.0.1:8000/docs")
print("Streamlit UI : http://localhost:8501")
print("-" * 60)
print("Press Ctrl+C to stop the application.\n")

try:
    # Keep the script running
    api_process.wait()
    ui_process.wait()

except KeyboardInterrupt:
    print("\nStopping application...")

    api_process.terminate()
    ui_process.terminate()

    api_process.wait()
    ui_process.wait()

    print("Application stopped successfully.")