# 🧩 Multi-threaded HTTP Server — To-Do Checklist

## 🏗️ Setup & Configuration
- [ ] Create `project/` folder structure  
- [x] Add `resources/` and `resources/uploads/` directories  
- [x] Add sample HTML, PNG, JPG, and TXT files  
- [x] Create main server file `server.py`  
- [ ] Parse command-line arguments:
  - [ ] Port (default: 8080)
  - [ ] Host (default: 127.0.0.1)
  - [ ] Max threads (default: 10)

## 🔌 Socket & Server Setup
- [ ] Initialize TCP socket (`AF_INET`, `SOCK_STREAM`)  
- [ ] Bind to `(host, port)`  
- [ ] Enable `SO_REUSEADDR` option  
- [ ] Start listening with queue size ≥ 50  
- [ ] Accept client connections in loop  
- [ ] Gracefully close sockets on shutdown  

## 🧵 Thread Pool Implementation
- [ ] Implement `ThreadPool` class  
- [ ] Maintain queue for pending connections  
- [ ] Assign connections to available worker threads  
- [ ] Implement proper synchronization (locks/mutexes)  
- [ ] Log thread pool status periodically  
- [ ] Return 503 with `Retry-After` if pool saturated  

## 🌐 HTTP Request Handling
- [ ] Receive raw HTTP requests (≤ 8192 bytes)  
- [ ] Parse:
  - [ ] Method  
  - [ ] Path  
  - [ ] Version  
  - [ ] Headers  
  - [ ] Body  
- [ ] Validate request format  
- [ ] Allow only `GET` and `POST` methods  
- [ ] Respond with `405 Method Not Allowed` for others  

## 📄 GET Request Implementation
- [ ] Sanitize and canonicalize file path  
- [ ] Validate `Host` header matches server  
- [ ] Map `/` → `index.html`  
- [ ] Locate file inside `resources/` directory  
- [ ] Determine correct `Content-Type`:
  - [ ] `.html` → `text/html; charset=utf-8`
  - [ ] `.txt`, `.png`, `.jpg`, `.jpeg` → `application/octet-stream`
- [ ] Add `Content-Disposition` for downloads  
- [ ] Return `415` for unsupported types  
- [ ] Return `404` if file not found  
- [ ] Log GET request, file served, and response size  

## 📤 POST Request Implementation
- [ ] Validate `Content-Type: application/json`  
- [ ] Parse and validate JSON body  
- [ ] Return `400` for invalid JSON  
- [ ] Save file to `resources/uploads/upload_[timestamp]_[id].json`  
- [ ] Return `201 Created` with JSON response:
  ```json
  {
    "status": "success",
    "message": "File created successfully",
    "filepath": "/uploads/upload_YYYYMMDD_HHMMSS_id.json"
  }
  ```
- [ ]	Return 415 for non-JSON content
- [ ]	Log POST request and created file path

## 🔒 Security Requirements
- [ ]	Block paths containing .., ./, or absolute paths
- [ ]	Ensure resolved paths stay within resources/
- [ ]	Validate Host header:
- [ ]	Return 400 if missing
- [ ]	Return 403 if mismatched
- [ ]	Return 403 for unauthorized path access
- [ ]	Log all security violations

## 🔁 Connection Management
- [ ]	Support persistent connections (default keep-alive for HTTP/1.1)
- [ ]	Respect Connection: keep-alive and Connection: close
- [ ]	Include Keep-Alive: timeout=30, max=100 header
- [ ]	Timeout idle connections after 30 seconds
- [ ]	Limit 100 requests per persistent connection
- [ ]	Close gracefully after timeout or limit

## 📬 HTTP Response Construction
- [ ]	Include headers:
- [ ]	Date
- [ ]	Server
- [ ]	Connection
- [ ]	Content-Length
- [ ]	Content-Type
- [ ]	Implement responses:
- [ ]	200 OK
- [ ]	201 Created
- [ ]	400 Bad Request
- [ ]	403 Forbidden
- [ ]	404 Not Found
- [ ]	405 Method Not Allowed
- [ ]	415 Unsupported Media Type
- [ ]	500 Internal Server Error
- [ ]	503 Service Unavailable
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
- [ ]	✅ GET / → Serves index.html
- [ ]	✅ GET /about.html → HTML response
- [ ]	✅ GET /logo.png → Binary download
- [ ]	✅ GET /photo.jpg → Binary download
- [ ]	✅ GET /sample.txt → Binary download
- [ ]	✅ POST /upload (valid JSON) → File created
- [ ]	❌ GET /nonexistent.png → 404
- [ ]	❌ PUT /index.html → 405
- [ ]	❌ POST /upload (non-JSON) → 415
- [ ]	❌ Host header mismatch → 403
- [ ]	❌ Missing Host header → 400
- [ ]	❌ Path traversal /../etc/passwd → 403
- [ ]	✅ Handle 5+ concurrent downloads
- [ ]	✅ Test large (>1MB) file transfer
- [ ]	✅ Test queueing when thread pool is full
- [ ]	✅ Verify binary integrity (checksum)

## 📚 Documentation & Submission
- [ ]	Write README.md with:
- [ ]	Setup & run instructions
- [ ]	Thread pool architecture
- [ ]	Binary handling explanation
- [ ]	Security features
- [ ]	Known limitations
- [ ]	Add test files in resources/
- [ ]	Push complete project to GitHub
- [ ]	Verify directory structure
- [ ]	Submit GitHub repo link before 10 Oct 2025

