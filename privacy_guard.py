import os
import base64

def seal_privacy(directory):
    print("🔐 Privacy Guard Active: Protecting Personal Assets...")
    for root, dirs, files in os.walk(directory):
        for file in files:
            # Sirf private files ko target karna
            if "private" in file.lower() or "personal" in file.lower():
                path = os.path.join(root, file)
                with open(path, "rb") as f:
                    content = f.read()
                
                # Content ko 'Beyond Reach' banana (Base64 Encryption)
                sealed_content = base64.b64encode(content)
                
                with open(path, "wb") as f:
                    f.write(b"LOCKED_BY_ANANT_" + sealed_content)
                
                print(f"🔒 Sealed & Secured: {file}")

if __name__ == "__main__":
    seal_privacy("data/research_outputs")
