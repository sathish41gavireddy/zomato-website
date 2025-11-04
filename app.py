from flask import Flask, render_template

app = Flask(__name__)

# Restaurant data
restaurants = [
    {
        "id": 1,
        "name": "Pizza Planet",
        "image": "https://production-partner-cdn.s3.amazonaws.com/general-files/f8e614fd-894e-4796-b576-5dc9511a090b.jpg",
        "menu": [
            {"name": "Margherita", "price": "$8"},
            {"name": "Pepperoni", "price": "$10"},
            {"name": "Veggie Delight", "price": "$9"}
        ]
    },
    {
        "id": 2,
        "name": "Curry House",
        "image": "https://kitchenofdebjani.com/wp-content/uploads/2023/04/easy-indian-chicken-curry-Recipe-for-beginners-Debjanir-rannaghar.jpg",
        "menu": [
            {"name": "Butter Chicken", "price": "$12"},
            {"name": "Paneer Tikka", "price": "$10"},
            {"name": "Naan", "price": "$3"}
        ]
    }
]

# Background image
background_image = "https://www.istockphoto.com/photo/modern-cafe-restaurant-interior-with-yellow-chair-against-window-with-city-view-gm1365312463-436214830?utm_source=unsplash&utm_medium=affiliate&utm_campaign=srp_photos_top&utm_content=https%3A%2F%2Funsplash.com%2Fs%2Fphotos%2Frestaurant-background&utm_term=restaurant+background%3A%3Alayout-below-fold-units-2%3Acontrol"

@app.route('/')
def home():
    return render_template("index.html", restaurants=restaurants, bg=background_image)

@app.route('/restaurant/<int:id>')
def restaurant(id):
    rest = next((r for r in restaurants if r["id"] == id), None)
    return render_template("restaurant.html", restaurant=rest, bg=background_image)

if __name__ == '__main__':
    app.run(debug=True)
