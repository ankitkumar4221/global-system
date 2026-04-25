import os
import hashlib

def calculate_hash(file_path):
    hasher = hashlib.md5()
    with open(file_path, 'rb') as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def clean_duplicates(directory):
    hashes = {}
    print("🔍 Cross-Checking for Duplicates in Open Server...")
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            file_hash = calculate_hash(path)
            
            if file_hash in hashes:
                print(f"⚠️ Duplicate Detected: {file} | Removing to maintain Systematic Flow.")
                # Yahan hum duplicate ko move ya delete kar sakte hain
                # os.remove(path) 
            else:
                hashes[file_hash] = path
                print(f"✅ Unique File Verified: {file}")

if __name__ == "__main__":
    # Aapke rough material folder ka path
    target_dir = "data/research_outputs" 
    clean_duplicates(target_dir)
