from modules.logger import Logger
from modules.processor import Processor
from modules.server import Server
from modules.thread_pool import ThreadPool
from modules.utils import log_format

from app.routes import index_router
from app.middlewares import middlewares
from app.configs import ADDRESS, POOL_SIZE

logger = Logger(formatter=log_format)
index_router.set_logger(logger)

thread_pool = ThreadPool(
  num_workers=POOL_SIZE,
  max_queue=50,
  logger=logger,
)

processor = Processor(
  index_router=index_router,
  middlewares=middlewares,
  logger=logger,
)

server = Server(
  processor=processor,
  address=ADDRESS,
  thread_pool=thread_pool,
  logger=logger,
)

if __name__ == "__main__":
  server.serve()

