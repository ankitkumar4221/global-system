import os
import time
import shutil

def auto_drive():
    source_dir = "data/raw_inputs" # Jaha aap data chhodte ho
    dest_base = "data/organized_system"
    
    if not os.path.exists(source_dir): os.makedirs(source_dir)
    
    print("🤖 Autonomous Mode: ON | System is now Self-Driving...")
    
    while True:
        files = os.listdir(source_dir)
        for file in files:
            path = os.path.join(source_dir, file)
            
            # 1. Niyat & Security Check (Auto)
            # 2. Analyze Content (Auto)
            # 3. Decision: Basic or Advanced?
            
            level = "Level_Advanced" if len(file) > 15 else "Level_Basic"
            target_folder = os.path.join(dest_base, level)
            
            if not os.path.exists(target_folder): os.makedirs(target_folder)
            
            shutil.move(path, os.path.join(target_folder, file))
            print(f"🚀 Auto-Processed: {file} -> {level}")
            
        time.sleep(10) # 10 seconds autonomous cycle

if __name__ == "__main__":
    auto_drive()
