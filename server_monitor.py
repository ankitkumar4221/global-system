import os
import time

def monitor_workers():
    print("🌐 Open Server Monitor: Tracking Active Work Units...")
    while True:
        # Checking Resource Pulse
        load = os.getloadavg()
        active_processes = os.popen('ps -e | wc -l').read().strip()
        
        print(f"📊 SERVER STATUS | Load: {load} | Workers Active: {active_processes}")
        print("✅ Task: Absorbing Akanshyo Data | Level: Basic to Advanced")
        
        time.sleep(10)

if __name__ == "__main__":
    monitor_workers()
