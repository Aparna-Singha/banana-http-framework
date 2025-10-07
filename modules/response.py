from datetime import datetime

class Response:
  def __init__(self) -> None:
    self.status: int = 200
    self.method: str = "GET"
    self.body: bytes = b""
    self.headers: dict = {
      "Content-Type": "text/plain"
    }

  def generate(self) -> bytes:
    DATE_TIME_FORMAT = "%a, %d %b %Y %H:%M:%S GMT"

    self.headers["Content-Length"] = str(len(self.body))
    self.headers["Connection"] = "close"
    self.headers["Server"] = "SimplePythonServer/0.1"
    self.headers["Date"] = datetime.now().strftime(DATE_TIME_FORMAT)

    status_line = f"HTTP/1.1 {self.status} OK\r"
    body = self.body
    headers: list[str] = [
      f"{key}: {self.headers[key]}"
      for key in self.headers
    ]

    encoded = b""
    encoded += status_line.encode()
    encoded += b"\r\n"
    encoded += b"\r\n".join(header.encode() for header in headers)
    encoded += b"\r\n\r\n"
    encoded += body

    return encoded

