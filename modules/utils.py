from os.path import isfile

def file_exists(path: str) -> bool:
  return isfile(path)

def read_file_b(path: str) -> bytes:
  with open(path, "rb") as file:
    return file.read()
  
def resolve_mime_type(filename: str) -> str | None:
  extension = filename.split(".")[-1].lower()
  mime_types = {
    "html": "text/html; charset=utf-8",
    "htm": "text/html; charset=utf-8",
    "txt": "application/octet-stream",
    "png": "application/octet-stream",
    "jpg": "application/octet-stream",
    "jpeg": "application/octet-stream",
  }

  return mime_types.get(extension, None)

