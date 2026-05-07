import os

index_filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\index.html'
view_filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\view.html'

with open(index_filepath, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract header (everything up to <hr size="1" color="white"> after navbar)
parts = index_content.split('<hr size="1" color="white">')
if len(parts) >= 2:
    header = parts[0] + '<hr size="1" color="white">' + parts[1] + '<hr size="1" color="white">'
else:
    header = "<html><body>"

# Extract footer (everything from <footer class="footer"> onwards)
footer_split = index_content.split('<footer class="footer">')
if len(footer_split) >= 2:
    footer = '<footer class="footer">' + footer_split[1]
else:
    footer = "</body></html>"

view_html = '''
    <div style="max-width: 1000px; margin: 50px auto; padding: 20px; font-family: 'Times New Roman', serif;">
        <h2 style="text-align: center; color: #ff1493; margin-bottom: 40px; font-size: 36px;">Product Details</h2>
        
        <div style="display: flex; gap: 50px; flex-wrap: wrap; background: #fff; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
            <div style="flex: 1; min-width: 300px;">
                <img id="product-img" src="" alt="Product Image" style="width: 100%; border-radius: 8px; object-fit: cover; box-shadow: 0 4px 10px rgba(0,0,0,0.1);">
            </div>
            
            <div style="flex: 1; min-width: 300px; display: flex; flex-direction: column; justify-content: center;">
                <h1 id="product-name" style="font-size: 42px; margin-bottom: 15px;"></h1>
                
                <div class="rating" style="color: #ff1493; font-size: 24px; margin-bottom: 20px;">
                    ★ ★ ★ ★ ☆ <span style="color: #777; font-size: 16px;">(4.8 / 5 | 124 Reviews)</span>
                </div>
                
                <div style="margin-bottom: 25px;">
                    <span id="product-price" style="font-size: 32px; font-weight: bold; color: #ff1493;"></span>
                    <span style="font-size: 20px; text-decoration: line-through; color: #999; margin-left: 15px;">Rs. 999</span>
                    <span style="background: pink; padding: 5px 10px; font-size: 14px; border-radius: 4px; margin-left: 15px; color: #d80073; font-weight: bold;">SPECIAL OFFER</span>
                </div>
                
                <p style="color: #555; font-size: 18px; line-height: 1.6; margin-bottom: 20px;">
                    Experience salon-quality nails at home with this stunning premium set. Handcrafted, lightweight, and incredibly durable. 
                    Includes everything you need for a flawless application that lasts up to 2 weeks. Stain-free, reusable, and cruelty-free.
                </p>
                
                <ul style="color: #555; font-size: 16px; margin-bottom: 30px; padding-left: 20px; line-height: 1.8;">
                    <li>✨ Premium Gel Finish</li>
                    <li>💅 Non-Damaging & Easy Removal</li>
                    <li>🎨 Trendy, Hand-painted Design</li>
                    <li>📦 Includes: 24 Nails, Glue, Filer, and Cuticle Stick</li>
                </ul>

                <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 30px;">
                    <label style="font-size: 18px; font-weight: bold;">Quantity:</label>
                    <div style="display: flex; align-items: center; border: 1px solid #ccc; border-radius: 6px; overflow: hidden;">
                        <button onclick="changeQty(-1)" style="padding: 10px 15px; background: #f9f9f9; border: none; cursor: pointer; font-size: 18px;">-</button>
                        <input type="number" id="product-qty" value="1" min="1" style="width: 50px; text-align: center; border: none; font-size: 18px; outline: none; -moz-appearance: textfield;">
                        <button onclick="changeQty(1)" style="padding: 10px 15px; background: #f9f9f9; border: none; cursor: pointer; font-size: 18px;">+</button>
                    </div>
                </div>
                
                <div style="display: flex; gap: 20px;">
                    <button onclick="addThisToCart()" style="flex: 1; padding: 15px; font-size: 20px; background: #ff1493; color: white; border: none; border-radius: 6px; cursor: pointer; transition: 0.3s; font-weight: bold; box-shadow: 0 4px 10px rgba(255,20,147,0.3);">
                        Add to Cart
                    </button>
                    <button onclick="addThisToWishlist()" style="padding: 15px 25px; font-size: 20px; background: white; color: #ff1493; border: 2px solid #ff1493; border-radius: 6px; cursor: pointer; transition: 0.3s;">
                        <i class="fa-regular fa-heart"></i>
                    </button>
                </div>
                
                <div style="margin-top: 40px; border-top: 1px solid #eee; padding-top: 20px;">
                    <p style="margin-bottom: 10px;"><i class="fa-solid fa-truck" style="color: #ff1493; width: 25px;"></i> Free shipping on orders over Rs. 499</p>
                    <p style="margin-bottom: 10px;"><i class="fa-solid fa-rotate-left" style="color: #ff1493; width: 25px;"></i> 7 Days Return Policy</p>
                    <p><i class="fa-solid fa-shield-halved" style="color: #ff1493; width: 25px;"></i> 100% Secure Checkout</p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        // Parse URL params
        const urlParams = new URLSearchParams(window.location.search);
        let pName = urlParams.get('name') || 'Glamoure Nail Set';
        let pPrice = urlParams.get('price') || '799';
        let pImg = urlParams.get('img') || '/static/store/imagess/nail3..png';
        
        // Ensure static path for placeholder
        if (!pImg.startsWith('/static/')) {
            pImg = '/static/store/' + pImg;
        }

        // Set elements
        document.getElementById('product-name').innerText = pName;
        document.getElementById('product-price').innerText = 'Rs. ' + pPrice;
        document.getElementById('product-img').src = pImg;
        
        function changeQty(change) {
            let input = document.getElementById('product-qty');
            let current = parseInt(input.value);
            let newVal = current + change;
            if(newVal >= 1) {
                input.value = newVal;
            }
        }

        function addThisToCart() {
            let qty = parseInt(document.getElementById('product-qty').value) || 1;
            fetch('/add_to_cart/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name: pName, price: pPrice, img: pImg, quantity: qty })
            })
            .then(res => res.json())
            .then(data => {
                if(data.success) {
                    alert(qty + "x " + pName + " added to cart! (Total items: " + data.cart_count + ")");
                } else {
                    alert('Failed to add to cart.');
                }
            });
        }
        
        function addThisToWishlist() {
            let wishlist = JSON.parse(localStorage.getItem("wishlist")) || [];
            let exists = wishlist.some(item => item.name === pName);
            if (!exists) {
                wishlist.push({name: pName, price: pPrice, img: pImg});
                localStorage.setItem("wishlist", JSON.stringify(wishlist));
                alert("Added to Wishlist ❤️");
            } else {
                alert("Already in wishlist");
            }
        }
    </script>
'''

full_content = header + view_html + footer

with open(view_filepath, 'w', encoding='utf-8') as f:
    f.write(full_content)
    
print("view.html fully rebuilt with details page.")
