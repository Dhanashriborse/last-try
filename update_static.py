import os
import glob
import re

templates_dir = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store'
for filepath in glob.glob(os.path.join(templates_dir, '*.html')):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    modified = False
    if '{% load static %}' not in content:
        content = '{% load static %}\n' + content
        modified = True
        
    # Replace imagess/ paths with static template tags
    def replace_image(match):
        path = match.group(1)
        return f'src="{{% static \'store/{path}\' %}}"'
        
    new_content, count = re.subn(r'src=["\'](imagess/[^"\']+)["\']', replace_image, content)
    if count > 0:
        content = new_content
        modified = True

    # Same for script.js
    if 'src="script.js"' in content:
        content = content.replace('src="script.js"', 'src="{% static \'store/script.js\' %}"')
        modified = True
        
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
print('Done modifying HTML files for static assets.')
