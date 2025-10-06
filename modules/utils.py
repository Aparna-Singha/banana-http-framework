def read_file_b(path: str) -> bytes:
  with open(path, "rb") as file:
    return file.read()

