import os
import glob

filepaths = glob.glob(r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\*.html')

js_code = '''
<script>
    function addToCartServer(btn) {
        // Find nearest card
        let card = btn.closest('.card') || btn.closest('.card1');
        if (!card) { alert('Could not find product data'); return; }
        
        let wishlistIcon = card.querySelector('.wishlist i');
        if (!wishlistIcon) { alert('Could not find product details'); return; }
        
        let name = wishlistIcon.getAttribute('data-name');
        let price = wishlistIcon.getAttribute('data-price');
        let img = wishlistIcon.getAttribute('data-img');
        
        // Handle Django static path resolution for images
        let staticPathPrefix = "/static/store/";
        if (!img.startsWith('/static/')) {
            img = staticPathPrefix + img;
        }

        fetch('/add_to_cart/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                name: name,
                price: price,
                img: img
            })
        })
        .then(res => res.json())
        .then(data => {
            if(data.success) {
                alert(name + " added to cart! (Total items: " + data.cart_count + ")");
            } else {
                alert('Failed to add to cart: ' + (data.error || 'Unknown error'));
            }
        })
        .catch(err => {
            console.error(err);
            alert('An error occurred.');
        });
    }
</script>
</body>
'''

target_search = '''<a href="cart.html">
                        <span><i class="fa-solid fa-cart-shopping"></i></span>
                    </a>'''

target_replace = '''<span onclick="addToCartServer(this)"><i class="fa-solid fa-cart-shopping" style="cursor:pointer; color:#ff1493;"></i></span>'''

target_search2 = '''<a href="cart.html">
                            <span><i class="fa-solid fa-cart-shopping"></i></span>
                        </a>'''
target_replace2 = '''<span onclick="addToCartServer(this)"><i class="fa-solid fa-cart-shopping" style="cursor:pointer; color:#ff1493;"></i></span>'''


for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    modified = False
    
    # Replace cart links in product cards
    if target_search in content:
        content = content.replace(target_search, target_replace)
        modified = True
        
    if target_search2 in content:
        content = content.replace(target_search2, target_replace2)
        modified = True
        
    # Append JS script before </body>
    if 'addToCartServer' not in content and modified:
        content = content.replace('</body>', js_code)
        
    if modified:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
            
print("All HTML files updated with Add to Cart functionality.")
