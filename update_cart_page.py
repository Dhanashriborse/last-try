import os

filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\cart.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

parts = content.split('<hr size="70" color="white">')
if len(parts) >= 2:
    cart_html = '''
    <div style="max-width: 800px; margin: 40px auto; font-family: 'Times New Roman', serif; padding: 20px;">
        <h2 style="text-align: center; color: #ff1493; margin-bottom: 30px; font-size: 32px;">Your Shopping Cart</h2>
        
        <div id="cart-container">
            {% if request.session.cart %}
                <table style="width: 100%; border-collapse: collapse;">
                    <tr style="border-bottom: 2px solid #ff1493; text-align: left;">
                        <th style="padding: 10px;">Product</th>
                        <th style="padding: 10px;">Price</th>
                        <th style="padding: 10px;">Quantity</th>
                        <th style="padding: 10px;">Total</th>
                        <th style="padding: 10px;">Action</th>
                    </tr>
                    {% for item in request.session.cart %}
                    <tr style="border-bottom: 1px solid #ccc;">
                        <td style="padding: 15px 10px; display: flex; align-items: center; gap: 15px;">
                            <img src="{{ item.img }}" alt="{{ item.name }}" style="width: 60px; height: 60px; object-fit: cover; border-radius: 8px;">
                            <span style="font-size: 18px;">{{ item.name }}</span>
                        </td>
                        <td style="padding: 15px 10px; font-size: 18px;">Rs. {{ item.price }}</td>
                        <td style="padding: 15px 10px;">
                            <div style="display: flex; align-items: center; gap: 10px;">
                                <button onclick="updateCart('{{ item.name }}', 'decrease')" style="padding: 5px 10px; cursor: pointer; background: #eee; border: 1px solid #ccc; border-radius: 4px;">-</button>
                                <span style="font-size: 18px;">{{ item.quantity }}</span>
                                <button onclick="updateCart('{{ item.name }}', 'increase')" style="padding: 5px 10px; cursor: pointer; background: #eee; border: 1px solid #ccc; border-radius: 4px;">+</button>
                            </div>
                        </td>
                        <td style="padding: 15px 10px; font-size: 18px; font-weight: bold;">Rs. <span class="item-total" data-price="{{ item.price }}" data-qty="{{ item.quantity }}"></span></td>
                        <td style="padding: 15px 10px;">
                            <button onclick="updateCart('{{ item.name }}', 'remove')" style="padding: 8px 15px; cursor: pointer; background: #ff4da6; color: white; border: none; border-radius: 4px;">Remove</button>
                        </td>
                    </tr>
                    {% endfor %}
                </table>
                
                <div style="margin-top: 30px; text-align: right;">
                    <h3 style="font-size: 24px;">Grand Total: Rs. <span id="grand-total">0</span></h3>
                    <button style="margin-top: 15px; padding: 12px 30px; font-size: 18px; background: #ff1493; color: white; border: none; border-radius: 6px; cursor: pointer;">Proceed to Checkout</button>
                </div>
            {% else %}
                <div style="text-align: center; padding: 40px; background: #f9f9f9; border-radius: 8px;">
                    <i class="fa-solid fa-cart-shopping" style="font-size: 60px; color: #ccc; margin-bottom: 20px;"></i>
                    <h3 style="color: #555;">Your cart is currently empty.</h3>
                    <a href="{% url 'index' %}" style="display: inline-block; margin-top: 20px; padding: 10px 20px; background: #ff1493; color: white; text-decoration: none; border-radius: 4px;">Continue Shopping</a>
                </div>
            {% endif %}
        </div>
    </div>
    
    <script>
        function calculateTotals() {
            let grandTotal = 0;
            document.querySelectorAll('.item-total').forEach(el => {
                let p = parseFloat(el.getAttribute('data-price'));
                let q = parseInt(el.getAttribute('data-qty'));
                let tot = p * q;
                el.innerText = tot;
                grandTotal += tot;
            });
            let gtEl = document.getElementById('grand-total');
            if(gtEl) gtEl.innerText = grandTotal;
        }
        calculateTotals();
        
        function updateCart(name, action) {
            fetch('/update_cart/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({name: name, action: action})
            })
            .then(res => res.json())
            .then(data => {
                if(data.success) {
                    window.location.reload();
                } else {
                    alert('Error updating cart');
                }
            });
        }
    </script>
    '''

    new_content = parts[0] + '<hr size="70" color="white">\n' + cart_html + '\n' + parts[1]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print('Cart page updated')
