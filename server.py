from email import mime
from modules.router import Router
from modules.request import Request
from modules.response import Response
from modules.processor import Processor
from modules.server import Server
from modules.utils import (
  read_file_b,
  file_exists,
  resolve_mime_type,
)

index_router = Router()

@index_router.add_handler("GET", "", alias=["/"])
def index_handler(_: Request, response: Response) -> None:
  response.status = 200
  response.headers["Content-Type"] = "text/html"
  response.body = read_file_b("resources/index.html")

@index_router.add_handler("GET", "/:resource_file")
def resource_handler(request: Request, response: Response) -> None:
  if not file_exists(f"resources/{request.params['resource_file']}"):
    response.status = 404
    response.body = b"404 Not Found\n"
    return
  
  file_path = f"resources/{request.params['resource_file']}"
  mime_type = resolve_mime_type(file_path)
  
  response.status = 200
  response.headers["Content-Type"] = mime_type
  response.body = read_file_b(file_path)

@index_router.add_handler("GET", missed=True)
def not_found_handler(_: Request, response: Response) -> None:
  response.status = 404
  response.body = b"404 Not Found\n"

if __name__ == "__main__":
  processor = Processor(index_router)
  server = Server(processor, address=(
    "127.0.0.1",
    8080
  ))

  server.serve()

