# Multi-threaded HTTP Server (Python)

## Description

A custom-built HTTP/1.1 server implemented from scratch using low-level socket programming and a modular architecture. It supports multi-threading, route handling, binary content, and secure request validation — built for educational and performance experimentation.

## Setup & Run Instructions:

### Requirements:
- Python 3.8+
- macOS / Linux / Windows

### Installation:

1.	Clone the repository:
    ```sh
    git clone https://github.com/Aparna-Singha/banana-http-framework
    ```
2.	Navigate into the directory:
    ```sh
    cd banana-http-framework
    ```

### Run the Server

1. Create a virtual environment (optional but recommended):
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
2. Run the server:
    ```python
    python main.py
    ```
3. Set custom host/port/thread pool size (optional):
    ```python
    python main.py <host> <port> <thread_pool_size>
    ```

### Default Configuration
- Host: 127.0.0.1
- Port: 8080
- Thread Queue Size: 50
- Thread Pool Size: 10 (configurable)

## Thread Pool Architecture

The server uses a custom ThreadPool to handle multiple concurrent connections efficiently.

- Each worker thread waits for incoming connection tasks.
- Tasks are added to a synchronized queue.
- If the queue is full, the server returns 503 Service Unavailable with a `Retry-After: 5` header.
- Concurrency is managed using Python’s queue.Queue and threading.Lock for safe access.

## Directory Structure
```
project/
├── .gitignore
├── README.md
├── main.py
├── app
│   ├── __init__.py
│   ├── configs.py
│   ├── middlewares.py
│   └── routes.py
├── modules
│   ├── __init__.py
│   ├── processor.py
│   ├── request.py
│   ├── response.py
│   ├── router.py
│   ├── server.py
│   ├── thread_pool.py
│   ├── types.py
│   └── utils.py
├── resources
│   ├── about.html
│   ├── contact.html
│   ├── dummy.txt
│   ├── index.html
│   ├── logo.png
│   ├── photo.jpg
│   ├── sample.txt
│   └── uploads
└── tasks.md
```

## Core Features

- Routing system with dynamic parameters (/:file)
- Binary handling (serves .png, .jpg, .txt, .html)
- POST JSON uploads to /upload
- Thread pool for concurrency
- Middleware support for request filtering
- Persistent connection management (keep-alive)
- Graceful shutdown and connection limits

## Security Features

- Path traversal prevention (/../etc/passwd → 403)
- Host header validation middleware
- Content-Type validation (application/json)
- MIME-based response with proper headers
- Limits on concurrent and persistent connections

## Binary Handling Explanation

Binary files (images, text, downloads) are served using safe binary reads via read_file_b().

- Automatic MIME resolution is done through resolve_mime_type(). Available types:
  - `.html` / `.htm`: `text/html; charset=utf-8`
  - `.txt`: `application/octet-stream`
  - `.png`, `.jpg`, `.jpeg`: `application/octet-stream`
- The Content-Disposition header is used smartly:
  - `inline` for HTML
  - `attachment` for downloads

## Known Limitations:

- No HTTPS (TLS not implemented)
- Basic plain-text error responses only

## Testing Summary

- Static routes (HTML, text, binary): `Passed`
- JSON uploads with validation: `Passed`
- Security tests (403/415/405): `Passed`
- Thread pool saturation handling: `Passed`
- Keep-alive and connection limits: `Passed`

## Submission

- Verify resources exist in the `resources/` folder: `Done`
- Push final code to GitHub: `Done`
- Submit your GitHub repository link before 10 Oct 2025: `Done`

## Author

- Name: `Aparna Singha`
- GitHub: `https://github.com/Aparna-Singha/`
- LinkedIn: `https://www.linkedin.com/in/aparna-singha-305479330/`

