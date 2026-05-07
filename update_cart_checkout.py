import os

filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\cart.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_btn = '<button style="margin-top: 15px; padding: 12px 30px; font-size: 18px; background: #ff1493; color: white; border: none; border-radius: 6px; cursor: pointer;">Proceed to Checkout</button>'

checkout_form_html = '''
<button onclick="document.getElementById('checkout-form').style.display='block'" style="margin-top: 15px; padding: 12px 30px; font-size: 18px; background: #ff1493; color: white; border: none; border-radius: 6px; cursor: pointer;">Proceed to Checkout</button>

<div id="checkout-form" style="display: none; margin-top: 20px; padding: 20px; border: 1px solid #ccc; border-radius: 8px; text-align: left; background: #fafafa;">
    <h3 style="color: #ff1493; margin-bottom: 15px;">Shipping Details</h3>
    <form id="checkoutForm" onsubmit="submitCheckout(event)">
        <div style="margin-bottom: 10px;">
            <label>Full Name</label><br>
            <input type="text" id="chk_name" required style="width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px;" value="{{ request.user.username|default:'' }}">
        </div>
        <div style="margin-bottom: 10px;">
            <label>Address</label><br>
            <textarea id="chk_address" required style="width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px; resize: none;"></textarea>
        </div>
        <div style="margin-bottom: 15px;">
            <label>Phone Number</label><br>
            <input type="text" id="chk_phone" required style="width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px;">
        </div>
        <button type="submit" style="width: 100%; padding: 10px; background: #333; color: white; border: none; border-radius: 4px; cursor: pointer;">Place Order</button>
    </form>
</div>
'''

js_addition = '''
        function submitCheckout(e) {
            e.preventDefault();
            let name = document.getElementById('chk_name').value;
            let address = document.getElementById('chk_address').value;
            let phone = document.getElementById('chk_phone').value;
            
            const formData = new FormData();
            formData.append('full_name', name);
            formData.append('address', address);
            formData.append('phone', phone);
            
            fetch('/checkout/', {
                method: 'POST',
                body: formData
            })
            .then(res => res.json())
            .then(data => {
                if(data.success) {
                    alert('Order placed successfully! Thank you for shopping with us.');
                    window.location.href = "{% url 'index' %}";
                } else {
                    alert('Error: ' + data.error);
                }
            });
        }
    </script>
'''

if target_btn in content:
    content = content.replace(target_btn, checkout_form_html)
    content = content.replace('</script>', js_addition)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Checkout form added to cart.")
