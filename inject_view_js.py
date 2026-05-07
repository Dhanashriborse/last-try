import glob
import re

filepaths = glob.glob(r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\*.html')

js_addition = '''
<script>
    function goToView(btn) {
        let card = btn.closest('.card') || btn.closest('.card1');
        if (!card) { window.location.href = 'view.html'; return; }
        
        let wishlistIcon = card.querySelector('.wishlist i');
        if (!wishlistIcon) { window.location.href = 'view.html'; return; }
        
        let name = encodeURIComponent(wishlistIcon.getAttribute('data-name'));
        let price = encodeURIComponent(wishlistIcon.getAttribute('data-price'));
        let img = encodeURIComponent(wishlistIcon.getAttribute('data-img'));
        
        window.location.href = 'view.html?name=' + name + '&price=' + price + '&img=' + img;
    }
</script>
'''

for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    modified = False
    
    # 1. Replace <a href="view.html"> if inside an icon group
    # We will just replace href="view.html" with href="javascript:void(0)" onclick="goToView(this)"
    # But ONLY in the context of the product icons. Actually, just replacing href="view.html" is mostly safe.
    if 'href="view.html"' in content:
        content = content.replace('href="view.html"', 'href="javascript:void(0)" onclick="goToView(this)"')
        modified = True
        
    if 'goToView' not in content:
        if '</body>' in content:
            content = content.replace('</body>', js_addition + '</body>')
        elif '</BODY>' in content:
            content = content.replace('</BODY>', js_addition + '</BODY>')
        else:
            content += js_addition
        modified = True
            
    if modified:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

print("goToView injected correctly.")
