from datetime import datetime
from random import randint
from json import loads, dumps

from modules.logger import Logger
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
def index_handler(
  request: Request,
  response: Response,
  logger: Logger | None = None,
) -> None:
  response.status = 200
  response.headers["Content-Type"] = "text/html"
  response.body = read_file_b("resources/index.html")

@index_router.add_handler("GET", "/:resource_file")
def resource_handler(
  request: Request,
  response: Response,
  logger: Logger | None = None,
) -> None:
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

  if disposition != "inline" and logger is not None:
    filename = resource_file.split("/")[-1]
    filesize = len(response.body)
    logger.log(f"Sending binary file: {filename} ({filesize} bytes)")

@index_router.add_handler("POST", "/upload")
def upload_handler(
  request: Request,
  response: Response,
  logger: Logger | None = None,
) -> None:
  content_type = request.headers.get("Content-Type", "")
  if content_type != "application/json":
    response.status = 415
    response.body = b"415 Unsupported Media Type\n"
    return
  
  if not request.body:
    response.status = 400
    response.body = b"400 Bad Request\n"
    return
  
  timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
  unique_id = randint(1000, 9999)
  file_path = f"resources/uploads/upload_{timestamp}_{unique_id}.json"

  try:
    json_data = loads(request.body)
  except Exception:
    response.status = 400
    response.body = b"400 Bad Request\n"
    return

  with open(file_path, "wb") as f:
    f.write(dumps(json_data, indent=2).encode())
  
  response.status = 201
  response.headers["Content-Type"] = "application/json"
  response.body = dumps({
    "status": "success",
    "message": "File created successfully",
    "filepath": f"/uploads/upload_{timestamp}_{unique_id}.json"
  }).encode()

  if logger is not None:
    filename = file_path.split("/")[-1]
    filesize = len(response.body)
    logger.log(f"Received and saved JSON file: {filename} ({filesize} bytes)")

@index_router.add_handler(missed=True)
def not_found_handler(
  request: Request,
  response: Response,
  logger: Logger | None = None,
) -> None:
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

