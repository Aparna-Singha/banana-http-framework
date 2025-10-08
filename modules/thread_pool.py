from queue import Queue, Full
from threading import Thread, Event, current_thread
from typing import Callable

from modules.logger import Logger

class ThreadPool:
  max_size: int
  queue: Queue
  workers: list[Thread]
  shutdown_flag: Event
  logger: Logger | None

  def __init__(
    self,
    num_workers: int = 10,
    max_queue: int = 50, *,
    logger: Logger | None = None,
  ) -> None:
    self.max_size = num_workers
    self.queue: Queue = Queue(maxsize=max_queue)
    self.workers: list[Thread] = []
    self.shutdown_flag = Event()
    self.logger = logger

    for _ in range(num_workers):
      t = Thread(target=self.worker_loop, daemon=True)
      t.start()
      self.workers.append(t)

  def worker_loop(self) -> None:
    thread_name = current_thread().name
    while not self.shutdown_flag.is_set():
      try:
        func, args, kwargs = self.queue.get(timeout=1)
        if self.logger is not None:
          self.logger.log(" ".join([
            f"[{thread_name}]",
            f"Connection dequeued, assigned to {thread_name}"
          ]))
      except:
        continue

      try:
        func(*args, **kwargs)
      finally:
        self.queue.task_done()
        if self.logger is not None:
          active = sum(1 for t in self.workers if t.is_alive())
          self.logger.log(f"Thread pool status: {active}/{self.max_size} active")

  def submit(self, func: Callable[[], None]) -> bool:
    try:
      self.queue.put_nowait((func, (), {}))
      return True
    except Full:
      if self.logger is not None:
        self.logger.log("Warning: Thread pool saturated, queuing connection")
      return False

  def shutdown(self) -> None:
    self.shutdown_flag.set()
    for t in self.workers:
      t.join()

