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

for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if 'function addToCartServer' not in content:
        if '</body>' in content:
            content = content.replace('</body>', js_code)
        elif '</BODY>' in content:
            content = content.replace('</BODY>', js_code)
        else:
            content += js_code
            
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

print("JS Function injected correctly.")
