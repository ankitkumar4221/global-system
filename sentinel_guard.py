import os
import time

def check_file_niyat(file_path):
    # Dangerous keywords jo 'fasne wali files' mein hote hain
    khatra_keywords = [b"eval(", b"exec(", b"os.system(", b"rm -rf", b"subprocess.call"]
    
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
            for keyword in khatra_keywords:
                if keyword in content:
                    return False, f"Sandigdh Logic: {keyword.decode()}"
        return True, "Niyat Saaf Hai"
    except Exception as e:
        return False, f"Error Reading: {str(e)}"

def start_guard():
    print("🛡️ Sentinel Guard Active: Monitoring for 'Fasne wali files'...")
    watch_dir = "data/research_outputs"
    
    while True:
        for root, dirs, files in os.walk(watch_dir):
            for file in files:
                path = os.path.join(root, file)
                safe, msg = check_file_niyat(path)
                
                if not safe:
                    print(f"🚨 KHATRA! {file} | Reason: {msg}")
                    # Aisi file ko turant quarantine mein daalna
                    os.rename(path, f"data/quarantine/{file}.locked")
        time.sleep(15)

if __name__ == "__main__":
    if not os.path.exists("data/quarantine"): os.makedirs("data/quarantine")
    start_guard()
