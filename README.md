# YBBNSLLM - Local Ollama Desktop Chat

A Desktop GUI application that manages full interaction with a locally hosted Language Model via Ollama. This project was developed as part of an academic assignment to demonstrate the use of local LLMs, API integrations, and professional engineering documentation.

## Features
- **Clean Graphical User Interface:** Built with Python's `customtkinter` to provide a modern, simple chat interface inspired by popular web chats like ChatGPT or Claude.
- **Direct API Integration:** Communicates with the local Ollama instance using direct API requests.
- **API Key Simulation:** Adheres to the assignment requirements by simulating an API Key authentication via `Authorization: Bearer` headers.
- **Virtual Environment:** Strict dependency management using a Python `venv` and `requirements.txt`.
- **Asynchronous Execution:** API calls run on a separate thread to prevent GUI freezing.

## Prerequisites
- [Python 3.8+](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/) installed and running on your local machine.

## Setup Instructions

1. **Navigate to the project directory**:
   ```bash
   cd YBBNSLLM
   ```

2. **Pull the required Ollama model**:
   By default, the application is configured to use a very small model for fast testing. Open your terminal and run:
   ```bash
   ollama pull qwen:0.5b
   ```

3. **Install dependencies and run**:
   You can simply use the provided batch script which will automatically activate the virtual environment and start the application:
   - Double click `run.bat` (on Windows)

   *Alternatively, to do it manually:*
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python main.py
   ```

## Technical Details
- **GUI Framework:** CustomTkinter
- **HTTP Client:** Python `requests`
- **Default Local Endpoint:** `http://localhost:11434/api/chat`
- **Default Model:** `qwen:0.5b`
- **Group Code / Project ID:** YBBNSLLM

## Project Architecture
The code is structured cleanly into:
- `main.py`: The main GUI code and API request logic.
- `requirements.txt`: The required dependencies for the virtual environment.
- `run.bat`: A quick-start batch script for executing the application inside its virtual environment.
