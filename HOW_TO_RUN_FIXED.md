# How to Run the AI Psychological Profiling System

## Prerequisites
- **Git** installed
- **Node.js** installed
- **Python 3.7+** installed

## Step 1: Install Backend Dependencies
We have created a script to install the correct versions of libraries for your Python environment.
1. Open the project folder in File Explorer.
2. Double-click **`install_deps.bat`**.
3. Wait for the window to close or say "Dependencies installed successfully".

## Step 2: Start the System
1. Double-click **`start_full_system.bat`**.
2. This will open two new terminal windows:
   - **Backend Window**: Runs the Python/FastAPI server on port 8000.
   - **Frontend Window**: Runs the React development server on port 3000.

## Step 3: Access the Application
- Open your browser and go to: **[http://localhost:3000](http://localhost:3000)**
- You can now Register and Login.

## Troubleshooting
- **Backend closes immediately?** 
  - Run `install_deps.bat` again and watch for errors.
  - Ensure you are not running another service on port 8000.
- **Frontend shows "Network Error"?** 
  - Ensure the Backend window is open and says "Application startup complete".

