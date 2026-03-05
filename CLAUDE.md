# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Architecture

This is a full-stack web application with a Python backend and a React frontend.

-   **Backend**: A Python web server, likely using the FastAPI framework. It serves a REST API that the frontend consumes. It runs on port 8000.
-   **Frontend**: A single-page application built with React. The source code is in the `frontend/` directory.

## Backend Development

The backend is a Python application.

### Setup

1.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    ```
2.  **Activate the virtual environment:**
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the server

The backend server is run with `uvicorn`. Assuming the main application instance is in `main.py` and is named `app`:

```bash
uvicorn main:app --reload --port 8000
```

## Frontend Development

The frontend is a React application created with Create React App.

### Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```
2.  **Install dependencies:**
    ```bash
    npm install
    ```

### Common Commands

All commands should be run from the `frontend/` directory.

-   **`npm start`**: Runs the app in development mode. Open [http://localhost:3000](http://localhost:3000) to view it in the browser. The page will reload if you make edits.
-   **`npm test`**: Launches the test runner in interactive watch mode.
-   **`npm run build`**: Builds the app for production to the `build` folder.
