from typing import Callable, TypeAlias

from modules.logger import Logger
from modules.request import Request
from modules.response import Response

Address: TypeAlias = tuple[str, int]
Handler: TypeAlias = Callable[[
  Request, Response, Logger | None
], None]
HandlerDecorator: TypeAlias = Callable[[Handler], Handler]
Middleware: TypeAlias = Callable[[
  Request, Response, Logger | None
], bool]

