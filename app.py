from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    product = {
        "title": "Essential Oversized Hoodie",
        "brand": "VELORA",
        "price": 59.99,
        "original_price": 89.99,
        "discount": "33% OFF",
        "rating": 4.8,
        "reviews": 128,
        "description": "Premium heavyweight cotton hoodie with an oversized fit for ultimate comfort and modern style.",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "main_image": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?auto=format&fit=crop&w=800&q=80",
        "recommended": [
            {"title": "Minimal Hoodie", "price": 54.99, "img": "https://images.unsplash.com/photo-1509967419530-da38b4704bc6?auto=format&fit=crop&w=400&q=80"},
            {"title": "Classic Sweatshirt", "price": 49.99, "img": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?auto=format&fit=crop&w=400&q=80"},
            {"title": "Zip Up Hoodie", "price": 64.99, "img": "https://images.unsplash.com/photo-1578587018452-892bacefd3f2?auto=format&fit=crop&w=400&q=80"}
        ]
    }
    return render_template('index.html', product=product)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
