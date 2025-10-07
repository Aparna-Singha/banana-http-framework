from modules.router import Router
from modules.request import Request
from modules.response import Response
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
  resource_file = request.params["resource_file"]

  if not file_exists(f"resources/{resource_file}"):
    response.status = 404
    response.body = b"404 Not Found\n"
    return

  file_path = f"resources/{resource_file}"
  mime_type = resolve_mime_type(file_path)
  disposition = f'attachment; filename="{resource_file}"'

  if mime_type and mime_type.startswith("text/html"):
    disposition = "inline"

  if not mime_type:
    response.status = 415
    response.body = b"415 Unsupported Media Type\n"
    return
  
  response.status = 200
  response.headers["Content-Type"] = mime_type
  response.headers["Content-Disposition"] = disposition
  response.body = read_file_b(file_path)

@index_router.add_handler(missed=True)
def not_found_handler(request: Request, response: Response) -> None:
  if request.method == "":
    response.status = 400
    response.body = b"400 Bad Request\n"
    return
  
  if request.method not in ["GET", "POST"]:
    response.status = 405
    response.body = b"405 Method Not Allowed\n"
    return
  
  response.status = 404
  response.body = b"404 Not Found\n"

