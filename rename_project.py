import os

root_dir = r"c:\Users\VaishnavSChandran\Desktop\GTM WEB"

# 1. Content Replacements
replacements = [
    ("https://www.linkedin.com/in/othmane-khadri/", "https://www.linkedin.com/in/vaishnav-s-chandran/"),
    ("https://www.linkedin.com/in/othmane-khadri", "https://www.linkedin.com/in/vaishnav-s-chandran/"),
    ("https://linkedin.com/in/othmane-khadri", "https://www.linkedin.com/in/vaishnav-s-chandran/"),
    ("othmanekhadri.substack.com", "vaishnavschandran.substack.com"),
    ("Othmane Khadri", "Vaishnav S Chandran"),
    ("othmane-khadri", "vaishnav-s-chandran"),
    ("Othmane-Khadri", "Vaishnav-S-Chandran"),
    ("YALC", "VELIKO"),
    ("Yalc", "Veliko"),
    ("yalc", "veliko"),
]

text_extensions = {".html", ".css", ".js", ".json", ".py", ".md", ".txt", ".xml"}

print("Starting file content replacements...")
modified_files_count = 0

for dirpath, dirnames, filenames in os.walk(root_dir):
    # Skip hidden directories like .git or .gemini or .system_generated
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    
    for filename in filenames:
        # Skip this script
        if filename == "rename_project.py":
            continue
            
        ext = os.path.splitext(filename)[1].lower()
        if ext in text_extensions:
            filepath = os.path.join(dirpath, filename)
            try:
                with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
                
                new_content = content
                for old, new in replacements:
                    new_content = new_content.replace(old, new)
                
                if new_content != content:
                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(new_content)
                    print(f"Modified content: {filepath}")
                    modified_files_count += 1
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

print(f"Completed content replacements. Total files modified: {modified_files_count}")

# 2. File Name Renaming
# Collect files containing "yalc" (case-insensitive) in their name
files_to_rename = []
for dirpath, dirnames, filenames in os.walk(root_dir):
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    for filename in filenames:
        if filename != "rename_project.py" and "yalc" in filename.lower():
            full_path = os.path.join(dirpath, filename)
            files_to_rename.append(full_path)

print(f"Found {len(files_to_rename)} files to rename.")
for old_path in files_to_rename:
    parent, old_name = os.path.split(old_path)
    new_name = old_name.replace("YALC", "VELIKO").replace("Yalc", "Veliko").replace("yalc", "veliko")
    new_path = os.path.join(parent, new_name)
    try:
        os.rename(old_path, new_path)
        print(f"Renamed file: {old_path} -> {new_path}")
    except Exception as e:
        print(f"Error renaming file {old_path} to {new_path}: {e}")

# 3. Directory Renaming
# Collect all directories containing "yalc" (case-insensitive) in their name
dirs_to_rename = []
for dirpath, dirnames, filenames in os.walk(root_dir):
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    for dirname in dirnames:
        if "yalc" in dirname.lower():
            full_path = os.path.join(dirpath, dirname)
            dirs_to_rename.append(full_path)

# Sort directories by length descending to rename child directories before parent directories
dirs_to_rename.sort(key=len, reverse=True)

print(f"Found {len(dirs_to_rename)} directories to rename.")
renamed_dirs_count = 0
for old_path in dirs_to_rename:
    parent, old_name = os.path.split(old_path)
    new_name = old_name.replace("YALC", "VELIKO").replace("Yalc", "Veliko").replace("yalc", "veliko")
    new_path = os.path.join(parent, new_name)
    try:
        os.rename(old_path, new_path)
        print(f"Renamed directory: {old_path} -> {new_path}")
        renamed_dirs_count += 1
    except Exception as e:
        print(f"Error renaming directory {old_path} to {new_path}: {e}")

print(f"Completed directory renaming. Total directories renamed: {renamed_dirs_count}")
