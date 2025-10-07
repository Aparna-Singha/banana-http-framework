from os.path import isfile
from mimetypes import guess_type

def file_exists(path: str) -> bool:
  return isfile(path)

def read_file_b(path: str) -> bytes:
  with open(path, "rb") as file:
    return file.read()
  
def resolve_mime_type(filename: str) -> str:
  mime_type, _ = guess_type(filename)
  return mime_type or "application/octet-stream"

