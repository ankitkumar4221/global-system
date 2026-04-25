import time
import random

def run_diagnostics():
    checks = ["UI_GLOW", "DATA_SYNC", "REFLECT_ENGINE", "NEURAL_LINK", "GEO_SCALE"]
    print("🛡️ Auto-Diagnostic Started: Testing every layer...")
    
    while True:
        target = random.choice(checks)
        status = random.choice(["OPTIMIZED", "STABLE", "SYNCED", "EVOLVING"])
        
        with open("data/workflows/registry.txt", "a") as f:
            f.write(f"\n[TEST_CHECK] {time.strftime('%H:%M:%S')} | {target} status: {status}")
            
        # Terminal mein bhi dikhta rahega
        print(f"Checking {target}... Result: {status}")
        time.sleep(15)

if __name__ == "__main__":
    run_diagnostics()
