from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VELORA - Store</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body class="bg-gray-50 text-gray-800 font-sans">
    <header class="bg-white border-b sticky top-0 z-50">
        <div class="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
            <div class="text-2xl font-black tracking-widest">VELORA</div>
            <div class="flex items-center space-x-5">
                <i class="fa-solid fa-magnifying-glass text-lg cursor-pointer"></i>
                <div class="relative cursor-pointer">
                    <i class="fa-solid fa-bag-shopping text-xl"></i>
                    <span id="cart-count" class="absolute -top-2 -right-2 bg-black text-white text-xs w-5 h-5 rounded-full flex items-center justify-center">0</span>
                </div>
            </div>
        </div>
    </header>

    <main class="max-w-6xl mx-auto px-4 py-8">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-10">
            <div>
                <img id="main-img" src="https://images.unsplash.com/photo-1556905055-8f358a7a47b2?auto=format&fit=crop&w=800&q=80" class="w-full rounded-2xl object-cover h-[450px] shadow-sm">
            </div>
            <div class="flex flex-col justify-center">
                <span class="bg-gray-200 text-xs px-3 py-1 rounded-full w-max font-semibold mb-2">New Arrival</span>
                <h1 class="text-3xl font-bold mb-2">Essential Oversized Hoodie</h1>
                <div class="flex items-center space-x-2 text-sm mb-4">
                    <div class="text-yellow-500"><i class="fa-solid fa-star"></i> 4.8</div>
                    <span class="text-gray-400">(128 reviews)</span>
                </div>
                <div class="flex items-baseline space-x-3 mb-4">
                    <span class="text-3xl font-bold">$59.99</span>
                    <span class="text-gray-400 line-through">$89.99</span>
                    <span class="bg-black text-white text-xs font-bold px-2 py-1 rounded">33% OFF</span>
                </div>
                <p class="text-gray-600 text-sm mb-6">Premium heavyweight cotton hoodie with an oversized fit for ultimate comfort and modern style.</p>
                <div class="mb-6">
                    <label class="block font-semibold text-sm mb-2">Select Size:</label>
                    <div class="flex space-x-3">
                        <button onclick="selectSize(this)" class="size-btn border border-gray-300 px-4 py-2 rounded-lg font-medium hover:border-black transition">S</button>
                        <button onclick="selectSize(this)" class="size-btn border border-gray-300 px-4 py-2 rounded-lg font-medium hover:border-black transition">M</button>
                        <button onclick="selectSize(this)" class="size-btn border border-gray-300 px-4 py-2 rounded-lg font-medium hover:border-black transition">L</button>
                        <button onclick="selectSize(this)" class="size-btn border border-gray-300 px-4 py-2 rounded-lg font-medium hover:border-black transition">XL</button>
                    </div>
                </div>
                <button onclick="addToCart()" class="w-full bg-black text-white py-4 rounded-xl font-bold text-lg hover:bg-gray-800 transition flex justify-center items-center space-x-2">
                    <i class="fa-solid fa-bag-shopping"></i>
                    <span>Add To Cart</span>
                </button>
            </div>
        </div>
    </main>

    <script>
        let selectedSize = '';
        let cartCount = 0;
        function selectSize(btn) {
            document.querySelectorAll('.size-btn').forEach(b => b.classList.remove('bg-black', 'text-white', 'border-black'));
            btn.classList.add('bg-black', 'text-white', 'border-black');
            selectedSize = btn.innerText;
        }
        function addToCart() {
            if (!selectedSize) { alert('Please select a size first!'); return; }
            cartCount++;
            document.getElementById('cart-count').innerText = cartCount;
            alert('Added ' + selectedSize + ' size to your cart!');
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run()
    
