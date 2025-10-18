from queue import Queue
import threading

class HarmonyBus:
    def __init__(self):
        self.queue = Queue()
        self.subscribers = {}

    def subscribe(self, topic, callback):
        self.subscribers.setdefault(topic, []).append(callback)

    def publish(self, topic, message):
        self.queue.put((topic, message))

    def start(self):
        def worker():
            while True:
                topic, msg = self.queue.get()
                for cb in self.subscribers.get(topic, []):
                    cb(msg)
        threading.Thread(target=worker, daemon=True).start()
