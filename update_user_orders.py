import os

filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\user.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

target_str = '<p>You are successfully logged in.</p>'
order_history_html = '''<p>You are successfully logged in.</p>
        
        <div style="margin-top: 40px; text-align: left; max-width: 800px; margin-left: auto; margin-right: auto;">
            <h3 style="color: #ff1493; border-bottom: 2px solid #ccc; padding-bottom: 10px;">Your Order History</h3>
            {% if orders %}
                <table style="width: 100%; border-collapse: collapse; margin-top: 15px;">
                    <tr style="background: #f4f4f4;">
                        <th style="padding: 10px; border: 1px solid #ddd;">Order ID</th>
                        <th style="padding: 10px; border: 1px solid #ddd;">Date</th>
                        <th style="padding: 10px; border: 1px solid #ddd;">Total</th>
                        <th style="padding: 10px; border: 1px solid #ddd;">Items</th>
                    </tr>
                    {% for order in orders %}
                    <tr>
                        <td style="padding: 10px; border: 1px solid #ddd; text-align: center;">#{{ order.id }}</td>
                        <td style="padding: 10px; border: 1px solid #ddd; text-align: center;">{{ order.created_at|date:"M d, Y" }}</td>
                        <td style="padding: 10px; border: 1px solid #ddd; text-align: center;">Rs. {{ order.total_amount }}</td>
                        <td style="padding: 10px; border: 1px solid #ddd;">
                            <ul style="margin: 0; padding-left: 20px;">
                                {% for item in order.items.all %}
                                <li>{{ item.quantity }}x {{ item.product_name }}</li>
                                {% endfor %}
                            </ul>
                        </td>
                    </tr>
                    {% endfor %}
                </table>
            {% else %}
                <p style="color: #555; margin-top: 15px;">You have not placed any orders yet.</p>
            {% endif %}
        </div>
'''

if target_str in content:
    content = content.replace(target_str, order_history_html)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Order history added to user profile.')
