from modules.processor import Processor
from modules.server import Server

from app.routes import index_router
from app.middlewares import middlewares
from app.configs import ADDRESS

processor = Processor(
  index_router=index_router,
  middlewares=middlewares
)

server = Server(
  processor=processor,
  address=ADDRESS
)

if __name__ == "__main__":
  server.serve()

