from typing import Callable, TypeAlias
from modules.utils import append_to_file

Formatter: TypeAlias = Callable[[str], str]

class Logger:
  def __init__(
    self, *,
    formatter: Formatter = lambda msg: msg,
    save_file: str | None = None,
  ) -> None:
    self.history: list[str] = []
    self.formatter = formatter
    self.save_file = save_file

  def log(self, message: str) -> None:
    formatted_message = self.formatter(message)
    self.history.append(formatted_message)

    if self.save_file is None:
      print(formatted_message, end="")
      return
    
    append_to_file(
      self.save_file,
      formatted_message,
    )

