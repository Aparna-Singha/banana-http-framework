from __future__ import annotations

class Request:
  def __init__(self) -> None:
    self.method: str = ""
    self.path: list[str] = []
    self.params: dict[str, str] = {}
    self.query: dict = {}
    self.body: str = ""
    self.headers: dict = {}

  @classmethod
  def from_str(cls, data: str) -> Request:
    lines = data.split("\r\n")

    body = ""
    headers = {}

    if len(lines[0].split(" ")) < 3: return cls()
    method, endpoint, _ = lines[0].split(" ")

    if "?" not in endpoint:
      endpoint += "?"
    
    path_string, query_string = endpoint.split("?", 1)

    path = [""] + [
      segment
      for segment in path_string.split("/")
      if segment != ""
    ]

    query = {
      key: value
      for key, value in (
        param.split("=", 1)
        for param in query_string.split("&")
        if "=" in param
      )
    }

    mode = "headers"

    for line in lines[1:]:
      if line == "":
        mode = "body"
        continue

      if mode == "body":
        body += line + "\n"
        continue
      
      if ": " not in line:
        return cls()

      key, value = line.split(": ", 1)
      headers[key] = value

    instance = cls()
    
    instance.method = method
    instance.path = path
    instance.query = query
    instance.headers = headers
    instance.body = body

    return instance

