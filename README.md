# Gemini API example

A small Python script that sends a prompt to the Gemini API and prints the response.

## Setup

1. Install Python 3.9 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project directory and add your API key:

   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

   Keep `.env` private. It is excluded from Git; never paste an API key into source code or commit it.
5. Run the example:

   ```powershell
   python app.py
   ```

This repository contains a Python command-line example, not a hosted website. GitHub Pages cannot run the Python API client. The API key must remain on a private machine or a secured backend, not in a public browser page.
