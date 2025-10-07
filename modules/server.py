from socket import (
  socket as Socket,
  AF_INET,
  SOCK_STREAM,
  SOL_SOCKET,
  SO_REUSEADDR,
)

from modules.processor import Processor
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
  ) -> None:
    self.processor = processor
    self.address = address

    self.socket = Socket(AF_INET, SOCK_STREAM)
    self.socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    self.socket.bind(address)
    self.socket.listen(queue_size)

  def close(self) -> None:
    self.socket.close()
    print("Server closed")
  
  def accept(self) -> None:
    conn, addr = self.socket.accept()
    self.processor.process(conn, addr)
    conn.close()
  
  def serve(self) -> None:
    print(f"Serving: {self.address[0]}:{self.address[1]}")
    
    try:
      while True:
        self.accept()
    except KeyboardInterrupt:
      self.close()

