import os
import hashlib

def hash_file(path):
    h = hashlib.md5()
    try:
        with open(path, 'rb') as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return None

def find_duplicates(root_dir):
    hashes = {}
    duplicates = []
    
    for dirpath, _, filenames in os.walk(root_dir):
        if 'node_modules' in dirpath or 'venv' in dirpath or '.git' in dirpath or '__pycache__' in dirpath:
            continue
            
        for f in filenames:
            full_path = os.path.join(dirpath, f)
            file_hash = hash_file(full_path)
            if file_hash:
                if file_hash in hashes:
                    duplicates.append((full_path, hashes[file_hash]))
                else:
                    hashes[file_hash] = full_path
                    
    return duplicates

dupes = find_duplicates(r"e:\MCA NOTES\AI PROJECT - Copy")
for d in dupes:
    print(f"Duplicate: {d[0]}  <==>  {d[1]}")
