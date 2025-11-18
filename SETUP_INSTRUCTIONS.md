# Setup Instructions

To run the tobacco curing control system, please follow these steps carefully.

### 1. File Structure

Ensure all the following files and directories are **in the same folder** on your device. The application will not work if the files are in different locations.

-   `1.3.py` (the main application)
-   `servo_control.py`
-   `mock_servo_control.py`
-   `requirements.txt`
-   `templates/` (this directory must contain `index.html`)
-   `static/` (this directory must contain `script.js` and `style.css`)

**Important:** Do not modify the `import` statements at the beginning of the Python files. The main script, `1.3.py`, is designed to automatically handle whether it's running on a Raspberry Pi or a different computer.

### 2. Install Required Python Packages

Open a terminal or command prompt in the project directory (where `1.3.py` is located) and run the following command:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

Once the dependencies are installed, you can start the application with:

```bash
python 1.3.py
```

### 4. Access the Web Interface

Open a web browser and navigate to `http://localhost:5000` to view and use the control panel.
