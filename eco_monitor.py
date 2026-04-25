import os
from datetime import datetime

def monitor_live_eco():
    path = "./live_eco_system"
    output = "data/workflows/registry.txt"
    
    if not os.path.exists(path):
        print(f"⚠️ Folder {path} nahi mila. Pehle folder banao!")
        return

    print(f"🚀 Monitoring {path}...")
    
    with open(output, "w") as f:
        f.write(f"--- LIVE ECO SYSTEM MAP ({datetime.now().strftime('%H:%M:%S')}) ---\n")
        
        for root, dirs, files in os.walk(path):
            level = root.replace(path, '').count(os.sep)
            indent = ' ' * 4 * (level)
            f.write(f"{indent}📂 {os.path.basename(root)}/\n")
            
            sub_indent = ' ' * 4 * (level + 1)
            for file in files:
                size = os.path.getsize(os.path.join(root, file))
                f.write(f"{sub_indent}📄 {file} ({size} bytes)\n")

    print("✅ Live Eco System Data Captured.")

if __name__ == "__main__":
    monitor_live_eco()
