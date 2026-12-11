import signal
import time

running = True


def handle_shutdown(signum, frame):
    global running

    print("Shutdown requested", flush=True)
    running = False


signal.signal(signal.SIGTERM, handle_shutdown) # request process termination
signal.signal(signal.SIGINT, handle_shutdown)

print("Application started", flush=True)

try:
    while running:
        print("Application is working...", flush=True)
        time.sleep(2)

finally:
    print("Performing cleanup...", flush=True)
  

print("Application stopped", flush=True)