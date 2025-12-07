import sys
import os
import time
import subprocess
import requests
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def verify_fastapi_startup():
    logging.info("Verifying FastAPI server startup...")

    # CRITICAL FIX: Use sys.executable to run uvicorn as a module
    # This ensures we use the EXACT same python environment that calls this script
    command = [sys.executable, "-m", "uvicorn", "src.main:app", "--host", "127.0.0.1", "--port", "8001"]

    # Start the server process
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=os.path.dirname(os.path.abspath(__file__))
    )

    try:
        # Wait for the server to boot up
        logging.info("Waiting 5 seconds for server to boot...")
        time.sleep(5)

        # Check if the process crashed immediately
        if process.poll() is not None:
            stdout, stderr = process.communicate()
            logging.error(f"Server crashed! Error logs:\n{stderr.decode()}")
            return False

        # Try to ping the server
        urls = ["http://127.0.0.1:8001/health", "http://127.0.0.1:8001/"]
        
        for url in urls:
            try:
                logging.info(f"Pinging {url}...")
                response = requests.get(url, timeout=2)
                if response.status_code == 200:
                    logging.info(f"Success! Server responded 200 OK at {url}")
                    return True
            except requests.exceptions.ConnectionError:
                continue

        # If we get here, the server is running but not responding on the port
        # Let's print the server output to see WHY
        logging.error("Server is unreachable. Fetching server logs...")
        process.terminate()
        stdout, stderr = process.communicate()
        logging.error(f"Server Output:\n{stderr.decode()}")
        return False

    finally:
        if process.poll() is None:
            logging.info("Shutting down test server...")
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()

if __name__ == "__main__":
    if verify_fastapi_startup():
        logging.info("Backend verification successful.")
        sys.exit(0)
    else:
        logging.error("Backend verification failed.")
        sys.exit(1)
