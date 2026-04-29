# GitHub Python UI Sample

A small Flask task manager with a clean web UI. You can use it as a practice project for GitHub.

## Features
- Add tasks with categories
- Mark tasks as done
- Delete tasks
- Progress summary cards
- Clean responsive interface

## Project structure
- `app.py` - Flask app
- `templates/index.html` - UI layout
- `static/style.css` - styles
- `create_and_push.py` - Python script to initialize git and push to GitHub

## Run locally
1. Create and activate a virtual environment (recommended)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   python app.py
   ```
4. Open the local URL shown in the terminal

## Push to GitHub
1. Create an empty repository on GitHub
2. Open `create_and_push.py`
3. Replace `YOUR-USERNAME` and `YOUR-REPO`
4. Run:
   ```bash
   python create_and_push.py
   ```

## Notes
- Make sure Git is installed
- Make sure you are already authenticated with GitHub
