import os

filepath = r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\user.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

parts = content.split('<hr size="70" color="white">')
if len(parts) >= 2:
    login_html = '''
    <div style="display: flex; justify-content: center; gap: 50px; margin: 40px 0; font-family: 'Times New Roman', serif;">
        <!-- Login Form -->
        <div style="width: 350px; padding: 20px; border: 1px solid #ccc; border-radius: 8px; background: #fff;">
            <h2 style="text-align: center; color: #ff1493;">Login</h2>
            <form method="POST" action="{% url 'login_view' %}">
                {% csrf_token %}
                <div style="margin-bottom: 15px;">
                    <label style="display: block; margin-bottom: 5px;">Username</label>
                    <input type="text" name="username" required style="width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
                <div style="margin-bottom: 15px;">
                    <label style="display: block; margin-bottom: 5px;">Password</label>
                    <input type="password" name="password" required style="width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
                <button type="submit" style="width: 100%; padding: 10px; background: #ff1493; color: white; border: none; border-radius: 4px; cursor: pointer;">Login</button>
            </form>
            {% if messages %}
            <div style="margin-top: 15px; color: red; text-align: center;">
                {% for message in messages %}
                    <p>{{ message }}</p>
                {% endfor %}
            </div>
            {% endif %}
        </div>
        
        <!-- Register Form -->
        <div style="width: 350px; padding: 20px; border: 1px solid #ccc; border-radius: 8px; background: #fff;">
            <h2 style="text-align: center; color: #ff1493;">Register</h2>
            <form method="POST" action="{% url 'register_view' %}">
                {% csrf_token %}
                <div style="margin-bottom: 15px;">
                    <label style="display: block; margin-bottom: 5px;">Username</label>
                    <input type="text" name="username" required style="width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
                <div style="margin-bottom: 15px;">
                    <label style="display: block; margin-bottom: 5px;">Email</label>
                    <input type="email" name="email" required style="width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
                <div style="margin-bottom: 15px;">
                    <label style="display: block; margin-bottom: 5px;">Password</label>
                    <input type="password" name="password" required style="width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px;">
                </div>
                <button type="submit" style="width: 100%; padding: 10px; background: #ff1493; color: white; border: none; border-radius: 4px; cursor: pointer;">Register</button>
            </form>
        </div>
    </div>
    '''

    new_content = parts[0] + '<hr size="70" color="white">\n' + '''
    {% if request.user.is_authenticated %}
    <div style="text-align: center; margin: 40px 0; font-family: 'Times New Roman', serif;">
        <h2 style="color: #ff1493;">Welcome, {{ request.user.username }}!</h2>
        <p>You are successfully logged in.</p>
        <a href="{% url 'logout_view' %}" style="display: inline-block; padding: 10px 20px; background: #333; color: white; text-decoration: none; border-radius: 4px; margin-top: 20px;">Logout</a>
    </div>
    {% else %}
    ''' + login_html + '''
    {% endif %}
    ''' + parts[1]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print('User page updated')
