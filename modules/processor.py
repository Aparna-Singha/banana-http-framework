from socket import socket as Socket, timeout as Timeout

from modules.logger import Logger
from modules.request import Request
from modules.response import Response
from modules.router import Router
from modules.types import Address, Middleware

class Processor:
  index_router: Router
  middlewares: list[Middleware]
  logger: Logger | None

  def __init__(
    self,
    index_router: Router, *,
    middlewares: list[Middleware] = [],
    logger: Logger | None = None,
  ) -> None:
    self.index_router = index_router
    self.middlewares = middlewares
    self.logger = logger

  def get_data(self, conn: Socket) -> bytes:
    data = b""
    chunk_size = 1024

    try:
      while True:
        chunk = conn.recv(chunk_size)
        data += chunk

        if len(chunk) < chunk_size:
          break
    except Timeout:
      pass

    return data

  def send_data(self, conn: Socket, response: Response) -> None:
    chunk_size = 1024
    data = response.generate()

    if self.logger is not None:
      status = (data.split(b"\r")[0] if data else b"No data").decode()
      content_length = response.headers.get("Content-Length", "0")
      self.logger.log(f"Response: {status} ({content_length} bytes transferred)")

    for i in range(0, len(data), chunk_size):
      conn.send(data[i:i+chunk_size])

  def process(self, conn: Socket, addr: Address) -> None:
    if self.logger is not None:
      self.logger.log(f"Connection from {addr[0]}:{addr[1]}")

    data = self.get_data(conn).decode()

    if self.logger is not None:
      http_line = data.split("\r\n")[0] if data else "No data"
      self.logger.log(f"Request: {http_line}")

    request = Request.from_str(data)
    response = Response()

    request.headers["Self-Host"] = addr[0]
    request.headers["Self-Port"] = str(addr[1])

    for middleware in self.middlewares:
      if not middleware(request, response, self.logger):
        self.send_data(conn, response)
        return

    self.index_router.process(request, response)
    self.send_data(conn, response)

