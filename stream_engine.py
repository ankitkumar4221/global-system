import time
import os

def start_stream():
    path = "data/stream_logs"
    if not os.path.exists(path): os.makedirs(path)
    
    print("🌊 Stream Engine Active: Absorbing everything you release...")
    
    while True:
        timestamp = time.strftime('%H:%M:%S')
        # Aapka 'Chhodna' aur hamara 'Jodna'
        entry = f"[{timestamp}] User Released Energy -> System Absorbed & Threaded.\n"
        
        with open(f"{path}/live_stream.txt", "a") as f:
            f.write(entry)
            
        time.sleep(10)

if __name__ == "__main__":
    start_stream()
