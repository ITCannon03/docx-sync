import os
from dotenv import load_dotenv
import logging
from azure.storage.blob import BlobServiceClient
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    handlers=[logging.StreamHandler()]
)

# Load environment variables
load_dotenv()
conn_str = os.getenv("CONNECTION_STRING")
container_name = "docs"

try:
    blob_service_client = BlobServiceClient.from_connection_string(conn_str)
    container_client = blob_service_client.get_container_client(container_name)
    logging.info("Successfully connected to Azure Storage")
except Exception as e:
    logging.error(f"Error connecting to Azure Storage: {e}")
    raise SystemExit(e)

# Upload function
def upload_file(local_path):
    try:
        blob_name = os.path.basename(local_path)  # use the filename as blob name

        logging.info(f"Detected file change. Uploading {blob_name} to Azure...")
        with open(local_path, "rb") as data:
            container_client.upload_blob(name=blob_name, data=data, overwrite=True)

        logging.info(f"Successfully uploaded {blob_name} to Azure")

    except Exception as e:
        logging.error(f"Error uploading file to Azure: {e}")

# Watchdog handler
class Handler(FileSystemEventHandler):
    def on_modified(self, event):
        if (
             not event.is_directory 
             and event.src_path.endswith(".docx") 
             and not os.path.basename(event.src_path).startswith("~$")
    ):
            upload_file(event.src_path)

    def on_created(self, event):
        if (
             not event.is_directory 
             and event.src_path.endswith(".docx") 
             and not os.path.basename(event.src_path).startswith("~$")
    ):
            upload_file(event.src_path)

if __name__ == "__main__":
    folder_to_watch = os.getcwd()  # watch the current folder
    event_handler = Handler()
    observer = Observer()
    observer.schedule(event_handler, folder_to_watch, recursive=False)
    observer.start()

    logging.info(f"Watching {folder_to_watch} for changes...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logging.info("Stopping watcher...")
        observer.stop()
        observer.join()

    