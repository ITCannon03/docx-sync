# CloudSync-Watchdog: Local-to-Azure Automation Engine

A lightweight, event‑driven Python background worker that monitors a local directory for document changes and automatically synchronizes them to Microsoft Azure Blob Storage in real time.

## 🚀 Features

- **Event‑Driven Architecture:** Uses system‑level hooks via the `watchdog` library to capture file creation and modification instantly, avoiding resource‑heavy polling loops.
- **Smart Microsoft Office Filtering:** Automatically ignores temporary Word lock files (`~$`) to ensure only complete, stable `.docx` files are uploaded.
- **Connection Efficiency:** Initializes the Azure Blob Service Client once at startup and reuses it for all events, eliminating unnecessary reconnections.
- **Production‑Grade Logging:** Replaces `print` statements with Python’s built‑in `logging` module for timestamped, structured diagnostics.
- **Environment Isolation:** Keeps credentials out of source control by loading secrets from a `.env` file using `python-dotenv`.

## 🛠️ Tech Stack

- **Language:** Python 3
- **Cloud Provider:** Microsoft Azure (Blob Storage SDK)
- **Core Libraries:** Watchdog, Python‑Dotenv

## 📦 Setup & Installation

Follow these steps to deploy and run the automation engine locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/azure-file-sync.git
   cd azure-file-sync
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   - Create a `.env` file in the project root.
   - Add your Azure Storage connection string:
     ```
     CONNECTION_STRING="your_azure_storage_connection_string_here"
     ```

## 💻 Usage

To launch the background engine and begin monitoring your workspace:

```bash
python file_sync.py
```

When the script starts, you’ll see logs confirming a successful connection and active monitoring:

```
2026-05-19 14:15:00 - [INFO] - Successfully connected to Azure Storage
2026-05-19 14:15:00 - [INFO] - Watching /your/local/directory for changes...
```

