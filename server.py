from flask import Flask

app = Flask (__name__) # Instance of Flask (__name__) is dunder method 

# GET http://127.0.0.1:5000/home
@app.route("/home", methods=["GET"])
def home():
    return {"message": "Welcome to Flask cohort#65"}


# GET http://127.0.0.1:5000/cohort-65
@app.route("/cohort-65", methods=["GET"]) 
def get_students_65():
    students_list = ["john", "leo", "charles", "aymen", "Freysey", "Trishon", "Sergio"]
    return students_list


#  ------ Products

products = [
{
    "_id": 1, 
    "title": "Nintendo Switch", 
    "price": 499.99, 
    "category": "Electronics", 
    "image": "https://picsum.photos/seed/1/300/300"
},

{
    "_id": 2, 
    "title": "Smart Refrigerator", 
    "price": 999.99, 
    "category": "Kitchen", 
    "image": "https://picsum.photos/seed/2/300/300"
},

{
    "_id": 3, 
    "title": "Bluetooth Speaker", 
    "price": 79.99, 
    "category": "Electronics", 
    "image": "https://picsum.photos/seed/3/300/300"
},
]

# GET http://127.0.0.1:5000//api/products
@app.route("/api/products", methods=["GET"])
def get_products():
    return {"data": products}

#______ Coupons ______
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10}, 
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET http://127.0.0.1:5000//api/coupons/count
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return {"count": coupons} 



if __name__ == "__main__":
    app.run() 
#When this file is run directly: __name__ == "__main__"
# When this files is imported as module: __name__ == "server.py"

