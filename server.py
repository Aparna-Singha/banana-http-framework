from modules.processor import Processor
from modules.server import Server
from routes import index_router
from configs import ADDRESS

if __name__ == "__main__":
  processor = Processor(index_router)
  server = Server(processor, address=ADDRESS)

  server.serve()

