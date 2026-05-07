import glob, re

filepaths = glob.glob(r'store\templates\store\*.html')

# The improved goToView + addToCartServer functions
new_js = '''
<script>
function getProductData(el) {
    let card = el.closest('.card') || el.closest('.card1') || el.closest('.card2');
    if (!card) return null;
    let dataEl = card.querySelector('[data-name]');
    let name  = dataEl ? dataEl.getAttribute('data-name')  : (card.querySelector('h3') ? card.querySelector('h3').innerText.trim() : '');
    let price = dataEl ? dataEl.getAttribute('data-price') : '';
    let img   = dataEl ? dataEl.getAttribute('data-img')   : '';
    if (!price) {
        let p = card.querySelector('.new');
        if (p) price = p.innerText.replace(/[^0-9.]/g,'');
    }
    if (!img) {
        let i = card.querySelector('img.main-img') || card.querySelector('img');
        if (i) img = i.getAttribute('src');
    }
    return {name, price, img};
}

function addToCartServer(btn) {
    let d = getProductData(btn);
    if (!d || !d.name) { alert('Could not find product data'); return; }
    let img = d.img || '';
    if (img && !img.startsWith('/static/') && !img.startsWith('http')) {
        img = '/static/store/' + img;
    }
    fetch('/add_to_cart/', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({name:d.name, price:d.price, img:img, quantity:1})
    })
    .then(r=>r.json())
    .then(data=>{
        if(data.success) {
            alert(d.name + ' added to cart! 🛒 (Total: ' + data.cart_count + ' items)');
        } else {
            alert('Failed to add: ' + (data.error||'Unknown error'));
        }
    })
    .catch(()=>alert('Network error. Please try again.'));
}

function goToView(btn) {
    let d = getProductData(btn);
    if (!d || !d.name) { window.location.href = 'view.html'; return; }
    let img = d.img || '';
    if (img && !img.startsWith('/static/') && !img.startsWith('http')) {
        img = '/static/store/' + img;
    }
    window.location.href = 'view.html?name=' + encodeURIComponent(d.name)
        + '&price=' + encodeURIComponent(d.price)
        + '&img='   + encodeURIComponent(img);
}
</script>
'''

replaced = 0
for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove ALL old script blocks that define these functions
    # Strategy: remove the injected script blocks we added previously, then add one clean one
    # We'll strip any <script> containing addToCartServer OR goToView definitions
    def remove_script(text, marker):
        result = []
        i = 0
        while i < len(text):
            start = text.find('<script>', i)
            if start == -1:
                result.append(text[i:])
                break
            end = text.find('</script>', start)
            if end == -1:
                result.append(text[i:])
                break
            block = text[start:end+9]
            if marker in block:
                # skip this block
                result.append(text[i:start])
                i = end + 9
            else:
                result.append(text[i:end+9])
                i = end + 9
        return ''.join(result)

    content = remove_script(content, 'function addToCartServer')
    content = remove_script(content, 'function goToView')

    # Also remove any stray orphaned JS (broken comment trick)
    content = re.sub(r'<!-- old script removed -->.*?</script>', '', content, flags=re.DOTALL)

    # Inject once before </body>
    if '</body>' in content.lower():
        content = re.sub(r'</body>', new_js + '\n</body>', content, count=1, flags=re.IGNORECASE)
    else:
        content += new_js

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    replaced += 1

print(f"Done. Cleaned and re-injected JS in {replaced} files.")
