import subprocess
import time
import os

def run_cycle():
    scripts = ["harvester.py", "analyzer.py", "content_engine.py", "orchestrator.py"]
    print("\n" + "="*40)
    print("🚀 GLOBAL SYNC STARTING: Coordinating Agents...")
    print("="*40)
    
    for script in scripts:
        if os.path.exists(script):
            print(f"📡 Executing: {script}...")
            subprocess.run(["python3", script])
            time.sleep(1)
        else:
            print(f"⚠️ Warning: {script} not found. Skipping...")

    print("\n✅ Full System Sync Complete. Next cycle in 10 minutes.")

if __name__ == "__main__":
    while True:
        run_cycle()
        time.sleep(600) # 10 minute ka break
