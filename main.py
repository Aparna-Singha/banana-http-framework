from modules.processor import Processor
from modules.server import Server

from app.routes import index_router
from app.middlewares import middlewares
from app.configs import ADDRESS, POOL_SIZE
from modules.thread_pool import ThreadPool

thread_pool = ThreadPool(
  num_workers=POOL_SIZE,
  max_queue=50,
)

processor = Processor(
  index_router=index_router,
  middlewares=middlewares
)

server = Server(
  processor=processor,
  address=ADDRESS,
  thread_pool=thread_pool,
)

if __name__ == "__main__":
  server.serve()

