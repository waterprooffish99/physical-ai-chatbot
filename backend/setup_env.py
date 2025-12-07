import subprocess
import sys
import os
import shutil
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def check_poetry_installed():
    logging.info("Checking if Poetry is installed...")
    try:
        subprocess.run(["poetry", "--version"], check=True, capture_output=True)
        logging.info("Poetry is installed.")
        return True
    except FileNotFoundError:
        logging.error("FATAL Error: Poetry executable not found. Please ensure Poetry is installed and its executable is in your system's PATH.")
        return False
    except subprocess.CalledProcessError as e:
        logging.error(f"Error checking Poetry installation: {e}")
        return False

def install_dependencies():
    logging.info("Installing project dependencies with Poetry...")
    try:
        poetry_cmd = ["poetry", "install"]
        subprocess.run(poetry_cmd, check=True, cwd=os.path.dirname(__file__))
        logging.info("Project dependencies installed successfully.")
        return True
    except subprocess.CalledProcessError as e:
        logging.error(f"Error installing dependencies: {e}")
        return False
    except FileNotFoundError:
        logging.error("FATAL Error: Poetry executable not found. Please ensure Poetry is installed and its executable is in your system's PATH.")
        return False

def create_env_file():
    env_example_path = os.path.join(os.path.dirname(__file__), ".env.example")
    env_path = os.path.join(os.path.dirname(__file__), ".env")

    if not os.path.exists(env_example_path):
        logging.error(f"FATAL Error: Missing .env.example file at {env_example_path}. Cannot create .env file.")
        return False

    if not os.path.exists(env_path):
        logging.info(f"Creating .env file from {env_example_path}...")
        try:
            shutil.copy(env_example_path, env_path)
            logging.info(".env file created successfully.")
            return True
        except Exception as e:
            logging.error(f"Error creating .env file: {e}")
            return False
    else:
        logging.info(".env file already exists, skipping creation.")
        return True

if __name__ == "__main__":
    logging.info("Starting backend setup script.")
    if not check_poetry_installed():
        sys.exit(1)
    
    if not install_dependencies():
        sys.exit(1)
    
    if not create_env_file():
        sys.exit(1)

    logging.info("Backend setup complete.")