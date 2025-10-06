from modules.router import Router
from modules.request import Request
from modules.response import Response
from modules.processor import Processor
from modules.server import Server
from modules.utils import read_file_b

index_router = Router()

@index_router.add_handler("GET", "")
def index_handler(request: Request, response: Response) -> None:
  response.status = 200
  address = request.headers.get("Self-Host", "unknown")
  port = request.headers.get("Self-Port", "unknown")
  response.body = f"Hello from server at {address}:{port}\n".encode()

@index_router.add_handler("GET", "about")
def resource_handler(_: Request, response: Response) -> None:
  response.status = 200
  response.headers["Content-Type"] = "text/html"
  response.body = read_file_b("resources/about.html")

if __name__ == "__main__":
  processor = Processor(index_router)
  server = Server(processor, address=(
    "127.0.0.1",
    8080
  ))

  server.serve()

