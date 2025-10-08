from socket import (
  socket as Socket,
  AF_INET,
  SOCK_STREAM,
  SOL_SOCKET,
  SO_REUSEADDR,
)

from modules.logger import Logger
from modules.processor import Processor
from modules.response import Response
from modules.thread_pool import ThreadPool
from modules.types import Address

class Server:
  socket: Socket
  processor: Processor
  address: Address

  def __init__(
    self,
    processor: Processor, *,
    address: Address = ("127.0.0.1", 8080),
    queue_size: int = 50,
    max_requests: int = 100,
    thread_pool: ThreadPool | None = None,
    logger: Logger | None = None,
  ) -> None:
    self.processor = processor
    self.address = address
    self.max_requests = max_requests
    self.thread_pool = thread_pool
    self.logger = logger

    self.socket = Socket(AF_INET, SOCK_STREAM)
    self.socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    self.socket.bind(address)
    self.socket.listen(queue_size)

  def log(self, message: str) -> None:
    if self.logger is None: return
    self.logger.log(message)

  def close(self) -> None:
    self.socket.close()
    if self.logger is None: return
    self.logger.log("Server stopped")
  
  def accept(self) -> None:
    conn, addr = self.socket.accept()
    conn.settimeout(30)

    def handle_connection() -> None:
      self.processor.process(conn, addr)
      conn.close()
    
    if not self.thread_pool:
      handle_connection()
      return
    
    submitted = self.thread_pool.submit(handle_connection)
    if submitted: return
    
    resp = Response()
    resp.status = 503
    resp.headers["Retry-After"] = "5"
    resp.body = b"503 Service Unavailable\n"
    conn.send(resp.generate())
    conn.close()
  
  def serve(self) -> None:
    host, port = self.address
    url = f"http://{host}:{port}"
    thread_count = 0
    
    if self.thread_pool:
      thread_count = self.thread_pool.max_size

    self.log(f"HTTP Server started on {url}")
    self.log(f"Thread pool size: {thread_count}")
    self.log("Serving files from 'resources' directory")
    self.log("Press Ctrl+C to stop the server")

    try:
      for _ in range(self.max_requests):
        self.accept()
    except KeyboardInterrupt:
      self.close()

