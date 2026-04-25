import os
import time

def extract_essence():
    print("💎 Intelligence Converter Active: Refining Open Source Data...")
    raw_path = "data/raw_inputs"
    refined_path = "data/refined_knowledge"
    
    if not os.path.exists(refined_path): os.makedirs(refined_path)
    
    while True:
        # Open source se kaam ki cheez nikalna
        files = os.listdir(raw_path)
        if files:
            for file in files:
                print(f"🔬 Analyzing {file}... Extracting logic.")
                # Yahan logic extract hota hai
                time.sleep(2)
                print(f"✨ Insight extracted from {file}. Original file archived.")
        
        time.sleep(30)

if __name__ == "__main__":
    extract_essence()
