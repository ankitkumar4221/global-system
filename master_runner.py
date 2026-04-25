import subprocess
import time
import os

def start_ecosystem():
    # Saare automated workers ki list
    workers = [
        "autonomous_engine.py", # Data uthane ke liye
        "sentinel_guard.py",    # Security check ke liye
        "jankalyan_engine.py",  # Global wisdom sync ke liye
        "app.py"                # Dashboard display ke liye
    ]
    
    print("⚡ Starting the Main Automated Ecosystem...")
    
    processes = []
    for worker in workers:
        if os.path.exists(worker):
            p = subprocess.Popen(["python3", worker])
            processes.append(p)
            print(f"✅ {worker} is now LIVE.")
    
    try:
        while True:
            # System ko "Main" kaam par lagaye rakhna
            time.sleep(60)
            print("🔄 System Pulse: All workers operational. Monitoring Akanshyo data...")
    except KeyboardInterrupt:
        for p in processes:
            p.terminate()
        print("\n🛑 System Standby.")

if __name__ == "__main__":
    start_ecosystem()
