from modules.logger import Logger
from modules.request import Request
from modules.response import Response
from modules.types import Handler, HandlerDecorator

class Router:
  path: str
  handlers: dict[str, Handler]
  missed_handler: Handler | None
  logger: Logger | None

  def __init__(
    self,
    path: str = "", *,
    handlers: dict[str, Handler] = {},
    missed_handler: Handler | None = None,
    logger: Logger | None = None,
  ) -> None:
    self.path = path
    self.handlers = handlers
    self.missed_handler = missed_handler
    self.logger = logger

  def set_logger(self, logger: Logger) -> None:
    self.logger = logger

  def handler_priority(self, handler_key: str) -> tuple[float, int]:
    _, path = handler_key.split(" ", 1)
    segments = path.split("/")
    param_count = handler_key.count("/:")
    first_param_index = float("inf")

    for i, seg in enumerate(segments):
      if seg.startswith(":"):
        first_param_index = i
        break

    return -first_param_index, param_count

  def handler_keys(self) -> list[str]:
    sorted_keys = sorted(
      self.handlers.keys(),
      key=self.handler_priority
    )

    return list(sorted_keys)

  def add_handler(
    self,
    method: str = "GET",
    path: str | None = None, *,
    alias: list[str] = [],
    missed: bool = False,
  ) -> HandlerDecorator:
    if missed:
      def missed_decorator(func: Handler) -> Handler:
        self.missed_handler = func
        return func
      
      return missed_decorator
    
    def decorator(func: Handler) -> Handler:
      if path is not None:
        alias.append(path)

      if len(alias) == 0:
        alias.append("")

      for alt in alias:
        alias_key = f"{method} {alt}"
        self.handlers[alias_key] = func
      
      return func
    
    return decorator
  
  def call_handler(
    self,
    request: Request,
    response: Response,
    handler_key: str,
  ) -> bool:
    method, path = handler_key.split(" ", 1)
    if request.method != method: return False

    path_segments = [
      segment
      for segment in path.split("/")
    ]

    if len(request.path) != len(path_segments):
      return False
    
    params: dict[str, str] = {}
    zipped_segments = zip(request.path, path_segments)

    for req_segment, handler_segment in zipped_segments:
      if handler_segment.startswith(":"):
        param_name = handler_segment[1:]
        params[param_name] = req_segment
      elif req_segment != handler_segment:
        return False
      
    request.params = params
    self.handlers[handler_key](request, response, self.logger)
    return True

  def process(
    self,
    request: Request,
    response: Response,
  ) -> None:
    for handler_key in self.handler_keys():
      if self.call_handler(
        request, response, handler_key
      ): return

    if self.missed_handler is not None:
      self.missed_handler(request, response, self.logger)

