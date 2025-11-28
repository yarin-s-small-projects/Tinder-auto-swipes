# Tinder Auto Swipes

A Python script that uses Selenium to automate swiping right on Tinder.

## Prerequisites

- Python 3.x
- Google Chrome Browser

## Setup

1.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\Activate
    # Mac/Linux
    source venv/bin/activate
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure credentials:**
    - Open `.env` file.
    - Add your Facebook login email and password:
      ```dotenv
      FB_EMAIL=your_email@example.com
      FB_PASSWORD=your_password
      ```

## Usage

Run the script:

```bash
python main.py
```

The bot will launch Chrome, log in to Tinder using Facebook, handle initial popups, and start swiping right.
