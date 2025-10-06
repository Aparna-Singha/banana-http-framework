from typing import Callable, TypeAlias

from modules.request import Request
from modules.response import Response

Handler: TypeAlias = Callable[[Request, Response], None]
HandlerDecorator: TypeAlias = Callable[[Handler], Handler]

class Router:
  path: str
  handlers: dict[str, Handler]

  def __init__(
    self,
    path: str = "", *,
    handlers: dict[str, Handler] = {},
  ) -> None:
    self.path = path
    self.handlers = handlers

  def add_handler(
    self,
    method: str,
    path: str = "",
  ) -> HandlerDecorator:
    def decorator(func: Handler) -> Handler:
      handler_key = f"{method} {path}"
      self.handlers[handler_key] = func
      
      return func
    
    return decorator

  def process(
    self,
    request: Request,
    response: Response,
  ) -> None:
    key = f"{request.method} {request.path[0]}"
    if key in self.handlers:
      self.handlers[key](request, response)

