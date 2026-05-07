import glob
import re

filepaths = glob.glob(r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\*.html')

for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    modified = False
    
    # We want to add onclick="goToView(this)" to <img ... class="main-img"> and <img ... class="hover-img">
    # If it doesn't already have onclick
    
    def replacer(match):
        img_tag = match.group(0)
        if 'onclick' not in img_tag:
            return img_tag.replace('class=', 'onclick="goToView(this)" style="cursor:pointer;" class=')
        return img_tag
        
    new_content = re.sub(r'<img[^>]+class="main-img"[^>]*>', replacer, content)
    new_content = re.sub(r'<img[^>]+class="hover-img"[^>]*>', replacer, new_content)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)

print("Product images made clickable to open view.html")
