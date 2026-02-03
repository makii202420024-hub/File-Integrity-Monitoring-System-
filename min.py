import hashlib
import os
import time


def calculate_hash(file_path):
    sha256_hash = hashlib.sha256()
    try:
        
        with open(file_path, "rb") as f:
            
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        
        print(f"[!] Access Error {file_path}: {e}")
        return None

def monitor_files():
   
    target_directory = "my_secure_files" 
    
    
    if not os.path.exists(target_directory):
        os.makedirs(target_directory)
        print(f"[*] Created folder: {target_directory}. Add some files to it!")

    print(f"[*] Monitoring started on: {os.path.abspath(target_directory)}")
    
    
    file_hashes = {}

    
    for filename in os.listdir(target_directory):
        path = os.path.join(target_directory, filename)
        if os.path.isfile(path):
            file_hashes[path] = calculate_hash(path)

  
    try:
        while True:
            time.sleep(1)  
            
            current_files_in_dir = os.listdir(target_directory)
            current_paths = []

            for filename in current_files_in_dir:
                path = os.path.join(target_directory, filename)
                
                if os.path.isfile(path):
                    current_paths.append(path)
                    current_hash = calculate_hash(path)
                    
                    if current_hash is None: continue

                    
                    if path not in file_hashes:
                        print(f"[+] NEW FILE: {filename}")
                        file_hashes[path] = current_hash
                    
                    
                    elif current_hash != file_hashes[path]:
                        print(f"[!!!] MODIFIED: {filename}")
                        file_hashes[path] = current_hash

           
            for path in list(file_hashes.keys()):
                if path not in current_paths:
                    print(f"[-] DELETED: {os.path.basename(path)}")
                    del file_hashes[path]

    except KeyboardInterrupt:
        print("\n[*] Monitoring stopped.")

if __name__ == "__main__":
    monitor_files()