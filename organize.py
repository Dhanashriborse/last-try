import os
import shutil
import glob

base_dir = r"c:\Users\borse\OneDrive\Desktop\sem8th_2_2"
templates_dir = os.path.join(base_dir, "store", "templates", "store")
static_dir = os.path.join(base_dir, "store", "static", "store")

os.makedirs(templates_dir, exist_ok=True)
os.makedirs(static_dir, exist_ok=True)

# Move HTML files
for html_file in glob.glob(os.path.join(base_dir, "*.html")):
    file_name = os.path.basename(html_file)
    shutil.move(html_file, os.path.join(templates_dir, file_name))

# Move script.js
script_path = os.path.join(base_dir, "script.js")
if os.path.exists(script_path):
    shutil.move(script_path, os.path.join(static_dir, "script.js"))

# Move imagess folder
images_path = os.path.join(base_dir, "imagess")
if os.path.exists(images_path):
    # Move the contents or the folder itself
    shutil.move(images_path, os.path.join(static_dir, "imagess"))

print("Files organized successfully.")
