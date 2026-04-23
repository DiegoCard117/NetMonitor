import tkinter as tk
import threading
import time
from queue import Queue

from ui import App
from network import get_all_status

def worker(queue):
    while True:
        data = get_all_status()
        queue.put(data)
        time.sleep(2)


def update_ui(app, queue):
    if not queue.empty():
        data = queue.get()
        app.update_ui(data)
    
    app.root.after(500, lambda: update_ui(app, queue))


root = tk.Tk()
app = App(root)
queue = Queue()

threading.Thread(target=worker, args=(queue,), daemon=True).start()

update_ui(app, queue)

root.mainloop()