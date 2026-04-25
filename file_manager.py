import os

def scan_ecosystem():
    print("📂 Scanning System Directories...")
    workspace_path = os.getcwd()
    output_file = "data/workflows/registry.txt"
    
    # Folder create karna agar nahi hai
    os.makedirs("data/workflows", exist_ok=True)
    
    with open(output_file, "w") as f:
        f.write("--- SYSTEM FILE MAP ---\n")
        # Pure system ka structure walk karna
        for root, dirs, files in os.walk(workspace_path):
            # Hidden folders (.git, etc.) ko ignore karna
            if '.git' in dirs:
                dirs.remove('.git')
            
            level = root.replace(workspace_path, '').count(os.sep)
            indent = ' ' * 4 * (level)
            f.write(f"{indent}[FOLDER] {os.path.basename(root)}\n")
            
            sub_indent = ' ' * 4 * (level + 1)
            for file in files:
                f.write(f"{sub_indent}[FILE] {file}\n")
    
    print(f"✅ System Map Ready: {output_file}")

if __name__ == "__main__":
    scan_ecosystem()
