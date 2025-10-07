from modules.request import Request
from modules.response import Response
from modules.types import Middleware

middlewares: list[Middleware] = []

def add_middleware(middleware: Middleware) -> Middleware:
  middlewares.append(middleware)
  return middleware

@add_middleware
def validation_middleware(request: Request, response: Response) -> bool:
  allowed_hosts = ["localhost", "127.0.0.1"]

  if "Host" not in request.headers:
    response.status = 400
    response.body = b"400 Bad Request\n"
    return False
  
  host = request.headers["Host"].split(":")[0]
  if host not in allowed_hosts:
    response.status = 403
    response.body = b"403 Forbidden\n"
    return False
  
  return True

