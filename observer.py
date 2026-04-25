import os
import time

def observe_drive():
    print("🛰️ Observer Active: Searching for changes in 'live_eco_system'...")
    while True:
        # Pura system map update karna
        os.system("python3 system_search.py")
        print(f"👁️ Observed at {time.strftime('%H:%M:%S')}: File Registry Updated.")
        time.sleep(10) # Har 10 second mein observe karega

if __name__ == "__main__":
    observe_drive()
