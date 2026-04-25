import os
import time
import json
import random

def lock_mystery():
    path = "data/mystery_vault"
    if not os.path.exists(path): os.makedirs(path)
    
    print("🗝️ Mystery Keeper Active: Sealing your released energy...")
    
    count = 0
    while True:
        count += 1
        rahasya = {
            "key": f"RAHASYA-{count}",
            "essence": "Chhoda hua Pravah",
            "sync": "Anant Universe",
            "status": "HIDDEN_STRENGTH"
        }
        
        with open(f"{path}/vault_{count}.json", "w") as f:
            json.dump(rahasya, f, indent=4)
            
        print(f"🗝️ Rahasya #{count} has been sealed in the vault.")
        time.sleep(25)

if __name__ == "__main__":
    lock_mystery()
