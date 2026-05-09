import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class LogHandler(FileSystemEventHandler):
    def __init__(self, callback):
        self.callback = callback

    def on_modified(self, event):
        if event.src_path.endswith("log.txt"):
            with open(event.src_path, "r", encoding="utf-16", errors="ignore") as f:
                lines = f.readlines()
                if lines:
                    last_line = lines[-1].strip()
                    if "error" in last_line.lower() or "failed" in last_line.lower():
                        self.callback(False, last_line)
                    elif "successfully compiled" in last_line.lower():
                        self.callback(True, last_line)

def start_monitoring(path_to_log, callback):
    """
    path_to_log: Directorio donde reside log.txt de NinjaTrader
    """
    if not os.path.exists(path_to_log):
        # Crear un archivo ficticio para el orquestador si no existe
        with open(os.path.join(path_to_log, "log.txt"), "w") as f:
            f.write("Iniciando validador...\n")

    event_handler = LogHandler(callback)
    observer = Observer()
    observer.schedule(event_handler, path=path_to_log, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    def test_callback(success, msg):
        status = "ÉXITO" if success else "FALLO"
        print(f"[{status}] {msg}")

    print("Monitoreando log.txt (Simulado)...")
    start_monitoring(".", test_callback)
