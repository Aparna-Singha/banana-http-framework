from typing import Callable, TypeAlias
from modules.request import Request
from modules.response import Response

Address: TypeAlias = tuple[str, int]
Handler: TypeAlias = Callable[[Request, Response], None]
HandlerDecorator: TypeAlias = Callable[[Handler], Handler]
Middleware: TypeAlias = Callable[[Request, Response], bool]

