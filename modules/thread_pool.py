from queue import Queue, Full
from threading import Thread, Event
from typing import Callable

class ThreadPool:
  def __init__(
    self,
    num_workers: int = 10,
    max_queue: int = 50,
  ) -> None:
    self.queue: Queue = Queue(maxsize=max_queue)
    self.workers: list[Thread] = []
    self.shutdown_flag = Event()

    for _ in range(num_workers):
      t = Thread(target=self.worker_loop, daemon=True)
      t.start()
      self.workers.append(t)

  def worker_loop(self) -> None:
    while not self.shutdown_flag.is_set():
      try:
        func, args, kwargs = self.queue.get(timeout=1)
      except:
        continue

      try:
        func(*args, **kwargs)
      finally:
        self.queue.task_done()

  def submit(self, func: Callable[[], None]) -> bool:
    try:
      self.queue.put_nowait((func, (), {}))
      return True
    except Full:
      return False

  def shutdown(self) -> None:
    self.shutdown_flag.set()
    for t in self.workers:
      t.join()

