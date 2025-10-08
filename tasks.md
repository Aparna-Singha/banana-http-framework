# 🧩 Multi-threaded HTTP Server — To-Do Checklist

## 🏗️ Setup & Configuration
- [x] Create `project/` folder structure
- [x] Add `resources/` and `resources/uploads/` directories
- [x] Add sample HTML, PNG, JPG, and TXT files
- [x] Create main server file `server.py`
- [x] Parse command-line arguments:
  - [x] Port (default: 8080)
  - [x] Host (default: 127.0.0.1)
  - [x] Max threads (default: 10)

## 🔌 Socket & Server Setup
- [x] Initialize TCP socket (`AF_INET`, `SOCK_STREAM`)
- [x] Bind to `(host, port)`
- [x] Enable `SO_REUSEADDR` option
- [x] Start listening with queue size >= 50
- [x] Accept client connections in loop
- [x] Gracefully close sockets on shutdown

## 🧵 Thread Pool Implementation
- [x] Implement `ThreadPool` class
- [x] Maintain queue for pending connections
- [x] Assign connections to available worker threads
- [x] Implement proper synchronization (locks/mutexes)
- [ ] Log thread pool status periodically
- [x] Return 503 with `Retry-After` if pool saturated

## 🌐 HTTP Request Handling
- [x] Receive raw HTTP requests (<= 8192 bytes)
- [x] Parse:
  - [x] Method
  - [x] Path
  - [x] Version
  - [x] Headers
  - [x] Body
- [x] Validate request format
- [x] Allow only `GET` and `POST` methods
- [x] Respond with `405 Method Not Allowed` for others

## 📄 GET Request Implementation
- [x] Sanitize and canonicalize file path
- [x] Validate `Host` header matches server
  - [x] Return `400` if missing
  - [x] Return `403` if mismatched
- [x] Map `/` -> `index.html`
- [x] Locate file inside `resources/` directory
- [x] Determine correct `Content-Type`:
  - [x] `.html` -> `text/html; charset=utf-8`
  - [x] `.txt`, `.png`, `.jpg`, `.jpeg` -> `application/octet-stream`
- [x] Add `Content-Disposition` for downloads
- [x] Return `415` for unsupported types
- [x] Return `404` if file not found
- [ ] Log GET request, file served, and response size

## 📤 POST Request Implementation
- [x] Validate `Content-Type: application/json`
- [x] Parse and validate JSON body
- [x] Return `400` for invalid JSON
- [x] Save file to `resources/uploads/upload_[timestamp]_[id].json`
- [x] Return `201 Created` with JSON response:
    ```json
    {
      "status": "success",
      "message": "File created successfully",
      "filepath": "/uploads/upload_YYYYMMDD_HHMMSS_id.json"
    }
    ```
- [x]	Return 415 for non-JSON content
- [ ]	Log POST request and created file path

## 🔒 Security Requirements
- [x]	Block paths containing .., ./, or absolute paths
- [x]	Ensure resolved paths stay within resources/
- [x]	Validate Host header:
  - [x]	Return 400 if missing
  - [x]	Return 403 if mismatched
  - [x]	Return 403 for unauthorized path access
- [ ]	Log all security violations

## 🔁 Connection Management
- [x]	Support persistent connections (default keep-alive for HTTP/1.1)
- [x]	Respect Connection: keep-alive and Connection: close
- [x]	Include Keep-Alive: timeout=30, max=100 header
- [x]	Timeout idle connections after 30 seconds
- [x]	Limit 100 requests per persistent connection
- [x]	Close gracefully after timeout or limit

## 📬 HTTP Response Construction
- [x]	Include headers:
  - [x]	Date
  - [x]	Server
  - [x]	Connection
  - [x]	Content-Length
  - [x]	Content-Type
- [x]	Implement responses:
  - [x]	200 OK
  - [x]	201 Created
  - [x]	400 Bad Request
  - [x]	403 Forbidden
  - [x]	404 Not Found
  - [x]	405 Method Not Allowed
  - [x]	415 Unsupported Media Type
  - [x]	500 Internal Server Error
  - [x]	503 Service Unavailable
- [ ]	Log status code and response size

## 🧾 Logging System
- [ ]	Log server startup details (host, port, pool size, directory)
- [ ]	Log each client connection and assigned thread
- [ ]	Log GET/POST requests and file details
- [ ]	Log responses and transferred bytes
- [ ]	Log thread pool queueing events
- [ ]	Log security violations
- [ ]	Include timestamps and thread IDs

## 🧪 Testing
- [x]	✅ GET / -> Serves index.html
- [x]	✅ GET /about.html -> HTML response
- [x]	✅ GET /logo.png -> Binary download
- [x]	✅ GET /photo.jpg -> Binary download
- [x]	✅ GET /sample.txt -> Binary download
- [x]	✅ POST /upload (valid JSON) -> File created
- [x]	❌ GET /nonexistent.png -> 404
- [x]	❌ PUT /index.html -> 405
- [x]	❌ POST /upload (non-JSON) -> 415
- [x]	❌ Host header mismatch -> 403
- [x]	❌ Missing Host header -> 400
- [x]	❌ Path traversal /../etc/passwd -> 403
- [ ]	✅ Handle 5+ concurrent downloads
- [ ]	✅ Test large (>1MB) file transfer
- [ ]	✅ Test queueing when thread pool is full
- [ ]	✅ Verify binary integrity (checksum)

## 📚 Documentation & Submission
- [x]	Write `README.md` with:
  - [x]	Setup & run instructions
  - [x]	Thread pool architecture
  - [x]	Binary handling explanation
  - [x]	Security features
  - [x]	Known limitations
- [x]	Add test files in `resources/`
- [x]	Push complete project to GitHub
- [x]	Verify directory structure
- [ ]	Submit GitHub repo link before 10 Oct 2025

