from socket import socket as Socket

from modules.request import Request
from modules.response import Response
from modules.router import Router

Address = tuple[str, int]

class Processor:
  def __init__(self, index_router: Router) -> None:
    self.index_router = index_router
  
  def get_data(self, conn: Socket) -> bytes:
    data = b""
    chunk_size = 1024

    while True:
      chunk = conn.recv(chunk_size)
      data += chunk

      if len(chunk) < chunk_size:
        break

    return data

  def send_data(self, conn: Socket, data: bytes) -> None:
    chunk_size = 1024

    for i in range(0, len(data), chunk_size):
      conn.send(data[i:i+chunk_size])

  def process(self, conn: Socket, addr: Address) -> None:
    print(f"Connection from {addr}")
    data = self.get_data(conn).decode()

    request = Request.from_str(data)
    response = Response()

    request.headers["Self-Host"] = addr[0]
    request.headers["Self-Port"] = str(addr[1])

    request.path.pop(0)
    self.index_router.process(request, response)

    resp_data = response.generate()
    self.send_data(conn, resp_data)

