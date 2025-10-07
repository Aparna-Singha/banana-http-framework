from socket import socket as Socket, timeout as Timeout

from modules.request import Request
from modules.response import Response
from modules.router import Router
from modules.types import Address, Middleware

class Processor:
  def __init__(
    self,
    index_router: Router, *,
    middlewares: list[Middleware] = [],
  ) -> None:
    self.index_router = index_router
    self.middlewares = middlewares
  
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

    for i in range(0, len(data), chunk_size):
      conn.send(data[i:i+chunk_size])

  def process(self, conn: Socket, addr: Address) -> None:
    print(f"Connection from {addr}")
    data = self.get_data(conn).decode()

    request = Request.from_str(data)
    response = Response()

    request.headers["Self-Host"] = addr[0]
    request.headers["Self-Port"] = str(addr[1])

    for middleware in self.middlewares:
      if not middleware(request, response):
        self.send_data(conn, response)
        return

    self.index_router.process(request, response)
    self.send_data(conn, response)

