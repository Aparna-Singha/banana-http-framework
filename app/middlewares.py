from modules.logger import Logger
from modules.request import Request
from modules.response import Response
from modules.types import Middleware

middlewares: list[Middleware] = []

def add_middleware(middleware: Middleware) -> Middleware:
  middlewares.append(middleware)
  return middleware

@add_middleware
def validation_middleware(
  request: Request,
  response: Response,
  logger: Logger | None = None,
) -> bool:
  allowed_hosts = ["localhost", "127.0.0.1"]

  if "Host" not in request.headers:
    response.status = 400
    response.body = b"400 Bad Request\n"
    
    if logger is not None:
      logger.log("Host validation: Missing Host header ✗")
    
    return False
  
  host = request.headers["Host"].split(":")[0]
  if host not in allowed_hosts:
    response.status = 403
    response.body = b"403 Forbidden\n"
    
    if logger is not None:
      logger.log(f"Host validation: Invalid Host '{host}' ✗")
    
    return False
  
  if logger is not None:
    logger.log("Host validation: localhost:8080 ✓")
  
  return True

