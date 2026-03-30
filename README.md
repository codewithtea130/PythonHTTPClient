# Python HTTP Client

A lightweight and clean **HTTP Client built in Python** that sends HTTP requests, follows redirects, manages cookies, and prints formatted server responses directly in the terminal.

This project is designed to help understand how HTTP works internally without relying on high-level libraries.

---

## Features

- Accepts a URL from the user
- Parses and validates the URL
- Sends HTTP requests using low-level networking
- Receives and prints server responses in a readable format
- Automatically follows redirects (3xx responses)
- Stores cookies and reuses them on redirected requests
- Displays response headers and body properly

---

## Tech Stack

- **Python**
- `socket`
- URL parsing
- Redirect handling
- Cookie storage & reuse

---

## Project Structure

```bash
PythonHTTPClient/
│
├── main.py               
├── ConnectionPart.py      
├── ResponseChecker.py    
├── RequestBuilder.py       
└── ResponseCleaner.py
