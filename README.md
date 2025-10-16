# Money Motion Detector  पैसा मोशन डिटेक्टर

This fun little Python application uses your webcam to detect motion and displays an animated cat meme in response. When it detects your hand and another object at the same time, it shows the "money cat" meme. Otherwise, it shows a "chilling cat" meme.

## Features

*   **Motion Detection**: Uses your webcam to detect the presence of a hand and another object.
*   **Meme Display**: Shows an animated "money cat" when motion is detected, and a "chilling cat" when there is no motion.
*   **Webcam Feed**: Displays your live webcam feed alongside the meme.

## Requirements

*   Python 3.8+
*   The libraries listed in the `requirements.txt` file.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/s9b/motion-detector.git
    cd motion-detector
    ```

2.  **Create and activate a virtual environment**:

    *   **macOS / Linux**:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
    *   **Windows**:
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```

3.  **Install the dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Once you have installed the dependencies, you can run the application with the following command:

```bash
python money_motion_detector.py
```

A window will open showing the meme and your webcam feed. Show your hand and another object to the camera to trigger the "money cat" meme.

Press 'q' to quit the application.

## .gitignore

It is recommended to create a `.gitignore` file to prevent the virtual environment directory from being pushed to GitHub. Here is a sample `.gitignore` file:

```
# Virtual Environment
venv/
venv-new/

# IDE and editor files
.vscode/
.idea/

# Python cache
__pycache__/
*.pyc
```
