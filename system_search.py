import os
import subprocess

def deep_scan():
    print("🔍 Searching for 'live_eco_system' and all project files...")
    
    # Poore home directory mein live_eco_system dhoondna
    search_cmd = "find ~ -name 'live_eco_system' -type d 2>/dev/null"
    path = subprocess.getoutput(search_cmd).split('\n')[0]
    
    if not path:
        path = os.getcwd() # Agar nahi mila toh current folder hi use karo
        
    print(f"📍 Target Path Found: {path}")
    
    # Registry file banana dashboard ke liye
    with open("data/workflows/registry.txt", "w") as f:
        f.write(f"--- GLOBAL ECO-SYSTEM MAP ---\n")
        f.write(f"BASE PATH: {path}\n\n")
        
        for root, dirs, files in os.walk(path):
            level = root.replace(path, '').count(os.sep)
            indent = ' ' * 4 * level
            f.write(f"{indent}📂 {os.path.basename(root)}/\n")
            for file in files:
                f.write(f"{indent}    📄 {file}\n")
    
    print("✅ System Map updated in registry.txt")

if __name__ == "__main__":
    deep_scan()
