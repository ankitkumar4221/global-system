import os
import subprocess
import time

def run():
    print("⚡ GLOBAL SYSTEM: POWERING UP...")
    # Port 5000 ko free karna (Purana dashboard band karne ke liye)
    os.system("fuser -k 5000/tcp")
    
    # Dashboard (app.py) ko background mein start karna
    print("🖥️ Starting Live Dashboard on Port 5000...")
    subprocess.Popen(["python3", "app.py"])
    
    while True:
        print("\n" + "="*40)
        print("🔄 Syncing live_eco_system files...")
        os.system("python3 eco_monitor.py")
        
        print("🧠 Analyzing Earning Potential...")
        os.system("python3 analyzer.py")
        
        print("🎬 Generating Viral Scripts...")
        os.system("python3 content_engine.py")
        
        print("✅ Cycle Complete. Next Sync in 5 minutes.")
        print("="*40)
        time.sleep(300) # 5 minute ka gap

if __name__ == "__main__":
    run()
