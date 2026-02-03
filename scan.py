import os

# تحديد المجلد المستهدف (نفس المجلد الذي يراقبه الكود الأول)
target_dir = "my_secure_files"

# التأكد من وجود المجلد
if not os.path.exists(target_dir):
    os.makedirs(target_dir)

def create_test_files():
    print(f"[*] Generating test files in '{target_dir}'...")
    
    # إنشاء 3 أنواع مختلفة من الملفات
    files_to_create = {
        "notes.txt": "This is a simple text file for testing.",
        "config.py": "# Configuration file\nDEBUG = True",
        "index.html": "<html><body><h1>Test Page</h1></body></html>"
    }

    for name, content in files_to_create.items():
        file_path = os.path.join(target_dir, name)
        with open(file_path, "w") as f:
            f.write(content)
        print(f"[+] Created: {name}")

if __name__ == "__main__":
    create_test_files()