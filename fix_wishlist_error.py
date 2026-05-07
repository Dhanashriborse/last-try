import glob

filepaths = glob.glob(r'c:\Users\borse\OneDrive\Desktop\sem8th_2_2\store\templates\store\*.html')

search_str = '''        let container = document.getElementById("wishlistContainer");

        wishlist.forEach(item => {
            container.innerHTML += `
            <div class="card">
                <img src="${item.img}" width="120">
                <h3>${item.name}</h3>
                <p>Rs. ${item.price}</p>
            </div>
            `;
        });'''

replace_str = '''        let container = document.getElementById("wishlistContainer");
        if(container) {
            wishlist.forEach(item => {
                container.innerHTML += `
                <div class="card">
                    <img src="${item.img}" width="120">
                    <h3>${item.name}</h3>
                    <p>Rs. ${item.price}</p>
                </div>
                `;
            });
        }'''

for path in filepaths:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if search_str in content:
        content = content.replace(search_str, replace_str)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

print("Wishlist JS error fixed in all files.")
