import os
import shutil

# 1. Source aur Destination folders set karein
# '.' ka matlab hai ke ye script usi folder mein kaam karega jahan ye save hai
source_dir = "./" 
dest_dir = "./MyPictures"

# Agar MyPictures folder nahi bana hua toh ye line usay bana degi
if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)
    print(f"Folder '{dest_dir}' bana diya gaya hai.")

print("Files scan ho rahi hain...")

# 2. Files ko move karne ka logic
count = 0
for filename in os.listdir(source_dir):
    # .jpg, .png aur .webp files ko check karna
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        source_path = os.path.join(source_dir, filename)
        dest_path = os.path.join(dest_dir, filename)
        
        # File ko move karna (Automation)
        try:
            shutil.move(source_path, dest_path)
            print(f"Moved: {filename}")
            count += 1
        except Exception as e:
            print(f"Galti: {filename} move nahi ho saki. {e}")

# 3. Final Result dikhana
if count > 0:
    print(f"\nSuccess! Total {count} images move ho chuki hain.")
    print(f"Saari images ab '{dest_dir}' folder ke andar hain.")
else:
    print("\nIs folder mein koi (.jpg, .png, .webp) images nahi mili.")