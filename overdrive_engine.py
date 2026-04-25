import os
import time
import concurrent.futures

def process_moti(file_name):
    # Data ko sequence mein lagane ka logic
    print(f"⚡ Processing: {file_name} into the Global System...")
    time.sleep(0.1) # Super fast processing
    return f"Processed {file_name}"

def start_overdrive():
    source_dir = "data/raw_inputs"
    print("🚀 OVERDRIVE ACTIVE: Ingesting Limitless Data Streams...")
    
    while True:
        files = [f for f in os.listdir(source_dir)]
        if files:
            with concurrent.futures.ThreadPoolExecutor() as executor:
                executor.map(process_moti, files)
            # Move to organized vault after processing
            for f in files:
                os.rename(os.path.join(source_dir, f), os.path.join("data/organized_system/Level_Advanced", f))
        time.sleep(2)

if __name__ == "__main__":
    if not os.path.exists("data/organized_system/Level_Advanced"): os.makedirs("data/organized_system/Level_Advanced")
    start_overdrive()
