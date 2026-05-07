html = '''{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Product Details - Glamoure</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;1,400&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Inter', sans-serif; background: #fdf6f8; color: #333; }

        /* ─── TOP BAR ─── */
        .headtitle {
            background: linear-gradient(to right, #f98b9d, #feb8f7);
            color: white; padding: 8px; text-align: center; font-size: 14px; letter-spacing: 1px;
        }

        /* ─── NAVBAR ─── */
        .navbar {
            display: flex; justify-content: space-between; align-items: center;
            padding: 12px 40px;
            background: linear-gradient(to right, #f8d6d6, #e7dada);
            position: sticky; top: 0; z-index: 1000; box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        }
        .nav-logo { font-family: 'Playfair Display', serif; font-size: 22px; font-style: italic;
            background: linear-gradient(90deg, #7a2c6a, #ff1493);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 600; }
        .nav-links { display: flex; gap: 25px; list-style: none; }
        .nav-links a { text-decoration: none; color: #333; font-size: 15px; font-weight: 500; transition: color 0.2s; }
        .nav-links a:hover { color: #ff1493; }
        .nav-icons { display: flex; gap: 18px; font-size: 20px; }
        .nav-icons a { color: #333; transition: color 0.2s; }
        .nav-icons a:hover { color: #ff1493; }

        /* ─── BREADCRUMB ─── */
        .breadcrumb { padding: 15px 40px; font-size: 14px; color: #888; }
        .breadcrumb a { color: #ff1493; text-decoration: none; }

        /* ─── PRODUCT SECTION ─── */
        .product-page { max-width: 1100px; margin: 20px auto 60px; padding: 0 20px; display: flex; gap: 60px; flex-wrap: wrap; }

        /* LEFT - Images */
        .product-gallery { flex: 1; min-width: 320px; }
        .main-image-wrap {
            border-radius: 16px; overflow: hidden; box-shadow: 0 8px 30px rgba(255,20,147,0.12);
            background: #fff; aspect-ratio: 1/1;
        }
        #main-product-img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s; }
        .main-image-wrap:hover #main-product-img { transform: scale(1.04); }
        .thumb-row { display: flex; gap: 10px; margin-top: 14px; }
        .thumb {
            width: 72px; height: 72px; border-radius: 10px; overflow: hidden; cursor: pointer;
            border: 2px solid transparent; transition: border-color 0.2s;
        }
        .thumb.active, .thumb:hover { border-color: #ff1493; }
        .thumb img { width: 100%; height: 100%; object-fit: cover; }

        /* RIGHT - Info */
        .product-info { flex: 1; min-width: 320px; padding-top: 10px; }
        .product-badge { display: inline-block; background: linear-gradient(135deg,#ff1493,#c0006b);
            color: #fff; font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 20px;
            letter-spacing: 1px; margin-bottom: 14px; }
        .product-info h1 { font-family: 'Playfair Display', serif; font-size: 36px; line-height: 1.2; margin-bottom: 12px; }
        .stars { color: #ff1493; font-size: 20px; margin-bottom: 6px; }
        .review-count { font-size: 13px; color: #888; margin-bottom: 20px; }

        .price-row { display: flex; align-items: baseline; gap: 14px; margin-bottom: 22px; }
        .price-now { font-size: 36px; font-weight: 700; color: #ff1493; }
        .price-old { font-size: 20px; color: #bbb; text-decoration: line-through; }
        .price-save { background: #fff0f7; color: #ff1493; font-size: 13px; font-weight: 600; padding: 4px 10px; border-radius: 8px; }

        .product-desc { font-size: 15px; color: #555; line-height: 1.8; margin-bottom: 22px; }

        .features { list-style: none; margin-bottom: 28px; }
        .features li { padding: 7px 0; font-size: 15px; color: #444; border-bottom: 1px solid #f5e8ef; display: flex; gap: 10px; }
        .features li:last-child { border-bottom: none; }

        /* Qty */
        .qty-row { display: flex; align-items: center; gap: 16px; margin-bottom: 26px; }
        .qty-label { font-size: 15px; font-weight: 600; }
        .qty-box { display: flex; align-items: center; border: 1px solid #e0b4cc; border-radius: 10px; overflow: hidden; }
        .qty-btn { padding: 10px 18px; background: #fff0f7; border: none; cursor: pointer; font-size: 20px; color: #ff1493; font-weight: 700; transition: background 0.2s; }
        .qty-btn:hover { background: #ffd6ec; }
        #product-qty { width: 55px; text-align: center; border: none; outline: none; font-size: 18px; font-weight: 600; background: #fff; }

        /* Buttons */
        .action-row { display: flex; gap: 14px; margin-bottom: 30px; }
        .btn-cart {
            flex: 1; padding: 16px; font-size: 17px; font-weight: 700;
            background: linear-gradient(135deg, #ff1493, #c0006b); color: white;
            border: none; border-radius: 12px; cursor: pointer;
            box-shadow: 0 6px 20px rgba(255,20,147,0.35); transition: transform 0.2s, box-shadow 0.2s;
        }
        .btn-cart:hover { transform: translateY(-2px); box-shadow: 0 10px 28px rgba(255,20,147,0.4); }
        .btn-wish {
            padding: 16px 20px; font-size: 22px; background: white; color: #ff1493;
            border: 2px solid #ff1493; border-radius: 12px; cursor: pointer; transition: all 0.2s;
        }
        .btn-wish:hover { background: #fff0f7; }

        /* Trust badges */
        .trust-row { display: flex; flex-wrap: wrap; gap: 14px; }
        .trust-item { display: flex; align-items: center; gap: 8px; font-size: 13px; color: #666; }
        .trust-item i { color: #ff1493; font-size: 17px; }

        /* ─── TABS ─── */
        .tabs-section { max-width: 1100px; margin: 0 auto 60px; padding: 0 20px; }
        .tabs { display: flex; border-bottom: 2px solid #f0d0e0; margin-bottom: 28px; gap: 5px; }
        .tab-btn {
            padding: 12px 28px; background: none; border: none; border-bottom: 3px solid transparent;
            font-size: 15px; font-weight: 600; cursor: pointer; color: #888; margin-bottom: -2px; transition: all 0.2s;
        }
        .tab-btn.active { color: #ff1493; border-bottom-color: #ff1493; }
        .tab-pane { display: none; }
        .tab-pane.active { display: block; }
        .tab-pane p { font-size: 15px; color: #555; line-height: 1.8; margin-bottom: 12px; }

        /* ─── RELATED ─── */
        .related-section { max-width: 1100px; margin: 0 auto 80px; padding: 0 20px; }
        .section-title { font-family: 'Playfair Display', serif; font-size: 32px; text-align: center; margin-bottom: 30px; }
        .related-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 24px; }
        .rel-card { background: white; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 16px rgba(0,0,0,0.07); cursor: pointer; transition: transform 0.2s, box-shadow 0.2s; }
        .rel-card:hover { transform: translateY(-4px); box-shadow: 0 10px 30px rgba(255,20,147,0.15); }
        .rel-card img { width: 100%; aspect-ratio: 1/1; object-fit: cover; }
        .rel-card-body { padding: 14px; }
        .rel-card-body h4 { font-size: 15px; font-weight: 600; margin-bottom: 6px; }
        .rel-price { color: #ff1493; font-weight: 700; font-size: 16px; }

        /* ─── FOOTER ─── */
        footer { background: #f2f2f2; padding: 50px 60px 20px; }
        .footer-grid { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 40px; margin-bottom: 40px; }
        .footer-grid h3, .footer-grid h2 { margin-bottom: 16px; }
        .footer-grid ul { list-style: none; }
        .footer-grid ul li { margin-bottom: 8px; }
        .footer-grid a { text-decoration: none; color: #555; font-size: 14px; transition: color 0.2s; }
        .footer-grid a:hover { color: #ff1493; }
        .footer-logo { font-family: 'Playfair Display', serif; font-size: 24px; font-style: italic;
            background: linear-gradient(90deg,#7a2c6a,#ff1493); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .footer-copy { text-align: center; color: #999; font-size: 13px; padding-top: 20px; border-top: 1px solid #ddd; }
        @media(max-width:700px){ .product-page{flex-direction:column;} .footer-grid{grid-template-columns:1fr 1fr;} }
    </style>
</head>
<body>

<div class="headtitle">✨ Free Shipping on All Orders | 💅 Handcrafted Premium Nails</div>

<nav class="navbar">
    <div class="nav-logo">Glamoure Nail Products &amp; Studio</div>
    <ul class="nav-links">
        <li><a href="home.html">Home</a></li>
        <li><a href="home.html">Shop</a></li>
        <li><a href="NailArtEdits.html">Nail Art Edits</a></li>
        <li><a href="blogs.html">Blogs</a></li>
        <li><a href="contact.html">Contact</a></li>
    </ul>
    <div class="nav-icons">
        <a href="wishlist.html"><i class="fa-regular fa-heart"></i></a>
        <a href="cart.html"><i class="fa-solid fa-cart-shopping"></i></a>
        <a href="user.html"><i class="fa-regular fa-user"></i></a>
    </div>
</nav>

<div class="breadcrumb">
    <a href="home.html">Home</a> &rsaquo; <a href="home.html">Shop</a> &rsaquo; <span id="bc-name">Product</span>
</div>

<!-- ══ PRODUCT MAIN ══ -->
<div class="product-page">

    <!-- Gallery -->
    <div class="product-gallery">
        <div class="main-image-wrap">
            <img id="main-product-img" src="" alt="Product">
        </div>
        <div class="thumb-row" id="thumb-row"></div>
    </div>

    <!-- Info -->
    <div class="product-info">
        <span class="product-badge">✨ BESTSELLER</span>
        <h1 id="product-name"></h1>
        <div class="stars">★★★★☆</div>
        <div class="review-count">4.8 / 5 &nbsp;|&nbsp; 124 Reviews</div>

        <div class="price-row">
            <span class="price-now" id="product-price"></span>
            <span class="price-old">Rs. 999</span>
            <span class="price-save">SAVE 20%</span>
        </div>

        <p class="product-desc">
            Experience salon-quality nails at home. Handcrafted, lightweight, and incredibly durable — each set lasts up to 2 weeks. Stain-free, reusable, and completely cruelty-free.
        </p>

        <ul class="features">
            <li><span>✨</span> Premium Gel Finish — glossy &amp; long-lasting</li>
            <li><span>💅</span> Non-Damaging, Easy Removal</li>
            <li><span>🎨</span> Trendy, Hand-painted Designs</li>
            <li><span>📦</span> Includes: 24 Nails · Glue · Filer · Cuticle Stick</li>
            <li><span>🐰</span> Cruelty-Free &amp; Vegan</li>
        </ul>

        <div class="qty-row">
            <span class="qty-label">Quantity</span>
            <div class="qty-box">
                <button class="qty-btn" onclick="changeQty(-1)">−</button>
                <input type="number" id="product-qty" value="1" min="1" readonly>
                <button class="qty-btn" onclick="changeQty(1)">+</button>
            </div>
        </div>

        <div class="action-row">
            <button class="btn-cart" onclick="addThisToCart()">🛒 &nbsp;Add to Cart</button>
            <button class="btn-wish" onclick="addThisToWishlist()"><i class="fa-regular fa-heart"></i></button>
        </div>

        <div class="trust-row">
            <div class="trust-item"><i class="fa-solid fa-truck"></i> Free shipping above Rs.499</div>
            <div class="trust-item"><i class="fa-solid fa-rotate-left"></i> 7-Day Returns</div>
            <div class="trust-item"><i class="fa-solid fa-shield-halved"></i> Secure Checkout</div>
            <div class="trust-item"><i class="fa-solid fa-award"></i> Authentic &amp; Handcrafted</div>
        </div>
    </div>
</div>

<!-- ══ TABS ══ -->
<div class="tabs-section">
    <div class="tabs">
        <button class="tab-btn active" onclick="switchTab('desc', this)">Description</button>
        <button class="tab-btn" onclick="switchTab('howto', this)">How to Use</button>
        <button class="tab-btn" onclick="switchTab('care', this)">Care &amp; Storage</button>
        <button class="tab-btn" onclick="switchTab('reviews', this)">Reviews</button>
    </div>

    <div id="tab-desc" class="tab-pane active">
        <p>Our premium press-on nail sets are designed for women who love beautiful nails without the hassle. Each set is carefully handcrafted using high-quality gel material that mimics the look and feel of a professional salon manicure.</p>
        <p>Unlike traditional nail polish, our press-ons are completely dry, smudge-proof, and ready to wear in just minutes. Perfect for parties, weddings, office, casual outings, or everyday glam.</p>
        <p><strong>What's in the box:</strong> 24 nails (in 12 sizes), nail glue, nail filer, cuticle stick, and care instructions.</p>
    </div>

    <div id="tab-howto" class="tab-pane">
        <p>1. <strong>Prep:</strong> Clean your natural nails and push back cuticles. Do not apply any oil beforehand.</p>
        <p>2. <strong>Size:</strong> Match each press-on to your nail. Use the filer to adjust size if needed.</p>
        <p>3. <strong>Apply:</strong> Apply a thin layer of glue to your natural nail. Press the nail firmly for 10–15 seconds.</p>
        <p>4. <strong>Finish:</strong> Apply to all fingers and let dry for 2–3 minutes. Avoid water for 1 hour after application.</p>
        <p><em>With proper care, your nails can last up to 2 weeks!</em></p>
    </div>

    <div id="tab-care" class="tab-pane">
        <p>• Avoid prolonged exposure to water — wear gloves while washing dishes.</p>
        <p>• Do not pick or forcefully peel off nails. Use warm water or acetone-free remover.</p>
        <p>• Store unused nails in the original box in a cool, dry place.</p>
        <p>• Nails can be reused 2–3 times if removed carefully and stored properly.</p>
    </div>

    <div id="tab-reviews" class="tab-pane">
        <div style="display:flex;flex-direction:column;gap:18px;">
            <div style="background:#fff;padding:18px;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,0.06);">
                <strong>Priya S.</strong> &nbsp;<span style="color:#ff1493;">★★★★★</span>
                <p style="margin-top:8px;color:#555;">Absolutely love these nails! They lasted over 10 days and I got so many compliments. Will definitely order again.</p>
            </div>
            <div style="background:#fff;padding:18px;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,0.06);">
                <strong>Ananya R.</strong> &nbsp;<span style="color:#ff1493;">★★★★☆</span>
                <p style="margin-top:8px;color:#555;">Beautiful design, very easy to apply. Came off slightly at the edges after day 8 but overall great product!</p>
            </div>
            <div style="background:#fff;padding:18px;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,0.06);">
                <strong>Meera K.</strong> &nbsp;<span style="color:#ff1493;">★★★★★</span>
                <p style="margin-top:8px;color:#555;">Perfect for my sister's wedding. Everyone thought they were real salon nails. Super premium quality!</p>
            </div>
        </div>
    </div>
</div>

<!-- ══ RELATED PRODUCTS ══ -->
<div class="related-section">
    <h2 class="section-title">You May Also Like</h2>
    <div class="related-grid">
        <div class="rel-card" onclick="openRelated('IRL Lilac','799','imagess/nail3..png')">
            <img src="{% static 'store/imagess/nail3..png' %}" alt="IRL Lilac">
            <div class="rel-card-body"><h4>IRL Lilac</h4><span class="rel-price">Rs. 799</span></div>
        </div>
        <div class="rel-card" onclick="openRelated('Ooh La La','799','imagess/nail5.png')">
            <img src="{% static 'store/imagess/nail5.png' %}" alt="Ooh La La">
            <div class="rel-card-body"><h4>Ooh La La</h4><span class="rel-price">Rs. 799</span></div>
        </div>
        <div class="rel-card" onclick="openRelated('La Rouge Babe','799','imagess/nail7.png')">
            <img src="{% static 'store/imagess/nail7.png' %}" alt="La Rouge Babe">
            <div class="rel-card-body"><h4>La Rouge Babe</h4><span class="rel-price">Rs. 799</span></div>
        </div>
        <div class="rel-card" onclick="openRelated('Hey Blue Boo','799','imagess/nail9.png')">
            <img src="{% static 'store/imagess/nail9.png' %}" alt="Hey Blue Boo">
            <div class="rel-card-body"><h4>Hey Blue Boo</h4><span class="rel-price">Rs. 799</span></div>
        </div>
    </div>
</div>

<!-- ══ FOOTER ══ -->
<footer>
    <div class="footer-grid">
        <div>
            <h2 class="footer-logo">Glamoure Nail Products &amp; Studio</h2>
            <p style="font-size:14px;color:#555;line-height:1.8;">Innovative, trend-forward nail designs tailored to your unique style. Every product is carefully handcrafted with exceptional quality and attention to detail.</p>
        </div>
        <div>
            <h3>Collections</h3>
            <ul>
                <li><a href="sale.html">Exclusively Yours Sale</a></li>
                <li><a href="summer.html">Summer Glimmer</a></li>
                <li><a href="glam.html">Glamboyance</a></li>
                <li><a href="shop.html">Shop All</a></li>
            </ul>
        </div>
        <div>
            <h3>Quick Links</h3>
            <ul>
                <li><a href="contact.html">Contact Us</a></li>
                <li><a href="FAQ.html">FAQ's</a></li>
                <li><a href="blogs.html">Blogs</a></li>
                <li><a href="shipping.html">Shipping Policy</a></li>
            </ul>
        </div>
        <div>
            <h3>Newsletter</h3>
            <p style="font-size:14px;color:#555;margin-bottom:10px;">Sign up for new launches &amp; style tips</p>
            <input type="email" placeholder="Your email" style="width:100%;padding:9px;border:1px solid #ccc;border-radius:6px;margin-bottom:8px;">
            <button style="width:100%;padding:9px;background:#ff1493;color:white;border:none;border-radius:6px;cursor:pointer;font-weight:600;">SUBSCRIBE</button>
        </div>
    </div>
    <p class="footer-copy">&copy; 2026 GLAMOURE NAIL PRODUCTS &amp; STUDIO. All rights reserved.</p>
</footer>

<script>
    // ── Read URL params ──
    const p = new URLSearchParams(window.location.search);
    let pName  = p.get('name')  || 'Glamoure Nail Set';
    let pPrice = p.get('price') || '799';
    let pImg   = p.get('img')   || 'imagess/nail3..png';
    let pDesc  = p.get('desc')  || '';

    // normalise image path
    if (!pImg.startsWith('/static/') && !pImg.startsWith('http')) {
        pImg = '/static/store/' + pImg;
    }

    // ── Populate page ──
    document.getElementById('product-name').innerText  = pName;
    document.getElementById('product-price').innerText = 'Rs. ' + pPrice;
    document.getElementById('bc-name').innerText       = pName;
    document.getElementById('main-product-img').src    = pImg;
    if (pDesc) document.querySelector('.product-desc').innerText = pDesc;

    // thumbnails (main image + generic alternate)
    const thumbRow = document.getElementById('thumb-row');
    const thumbs   = [pImg, pImg]; // you can later pass more from URL
    thumbs.forEach((src, i) => {
        const d   = document.createElement('div');
        d.className = 'thumb' + (i === 0 ? ' active' : '');
        d.innerHTML = `<img src="${src}" alt="">`;
        d.onclick   = () => {
            document.getElementById('main-product-img').src = src;
            document.querySelectorAll('.thumb').forEach(t => t.classList.remove('active'));
            d.classList.add('active');
        };
        thumbRow.appendChild(d);
    });

    // ── Quantity ──
    function changeQty(delta) {
        const input = document.getElementById('product-qty');
        const val   = parseInt(input.value) + delta;
        if (val >= 1) input.value = val;
    }

    // ── Add to Cart ──
    function addThisToCart() {
        const qty = parseInt(document.getElementById('product-qty').value) || 1;
        const btn = document.querySelector('.btn-cart');
        btn.disabled = true;
        btn.innerText = 'Adding…';

        fetch('/add_to_cart/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name: pName, price: pPrice, img: pImg, quantity: qty })
        })
        .then(r => r.json())
        .then(data => {
            if (data.success) {
                btn.innerText = '✅ Added!';
                btn.style.background = 'linear-gradient(135deg,#28a745,#1e7e34)';
                setTimeout(() => {
                    btn.innerText = '🛒  Add to Cart';
                    btn.style.background = '';
                    btn.disabled = false;
                }, 2000);
            } else {
                alert('Could not add to cart: ' + (data.error || 'Unknown error'));
                btn.innerText = '🛒  Add to Cart';
                btn.disabled = false;
            }
        })
        .catch(() => { btn.innerText = '🛒  Add to Cart'; btn.disabled = false; });
    }

    // ── Wishlist ──
    function addThisToWishlist() {
        let wl = JSON.parse(localStorage.getItem('wishlist') || '[]');
        if (wl.some(i => i.name === pName)) { alert('Already in wishlist!'); return; }
        wl.push({ name: pName, price: pPrice, img: pImg });
        localStorage.setItem('wishlist', JSON.stringify(wl));
        const btn = document.querySelector('.btn-wish');
        btn.innerHTML = '<i class="fa-solid fa-heart" style="color:#ff1493"></i>';
        alert('Added to Wishlist ❤️');
    }

    // ── Tabs ──
    function switchTab(id, el) {
        document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.getElementById('tab-' + id).classList.add('active');
        el.classList.add('active');
    }

    // ── Related ──
    function openRelated(name, price, img) {
        window.location.href = 'view.html?name=' + encodeURIComponent(name) + '&price=' + encodeURIComponent(price) + '&img=' + encodeURIComponent(img);
    }
</script>

</body>
</html>'''

with open(r'store\templates\store\view.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("view.html rebuilt successfully.")
