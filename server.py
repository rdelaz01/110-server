from flask import Flask, jsonify, request 
import uuid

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


#------ Path parameters
@app.route("/greet/<string:name>", methods=["GET"])
def say_hi (name):
    return jsonify({"message": f"Hello {name}"}), 200 # status code OK


@app.route("/api/user/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    return jsonify({"this is the user id": user_id}), 200  #using interger as a parameter 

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

# GET http://127.0.0.1:5000//api/products/2 
@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):
    for product in products:
        if product["_id"] == product_id:
            return jsonify({
                "success": True,
                "message": "Product retrieved successfully",
                "data": product

            }), 200 #ok

    return jsonify({
        "success": False,
        "message": "Product not found",

    }), 404 # not found 

# POST http://127.0.0.1:5000//api/products
@app.route("/api/products", methods=["POST"])
def create_product():
    print(f"new product: {request.get_json()}") # to get the data sent in the request body as json
    new_product = request.get_json()
    #new_product["_id"] = len(products) + 1 # to assign a new id to the new product
    new_product["_id"] = uuid.uuid4()
    products.append(new_product)
    return jsonify({
        "success": True,
        "message": "Product created successfully",
        "data": new_product
    }), 201 # created 

# PUT http://127.0.0.1:5000/api/products/2
@app.route("/api/products/<int:product_id>", methods=["PUT"])
def update_product_by_id(product_id):
    updated_product = request.get_json()
    print(updated_product)
    for product in products:
        if product["_id"] == product_id:
            product["title"] = updated_product["title"]
            product["price"] = updated_product["price"]
            product["category"] = updated_product["category"]
            product["image"] = updated_product["image"]
            return jsonify({
                "success": True,
                "message": f"Product {product_id} updated successfully",
                "data": product
            }), 200 # OK
    return jsonify({
        "success": False,  
        "message": "Product not found",
    }), 404 # not found

#DELETE http://127.0.0.1:5000/api/products/2
@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def delete_product_by_id(product_id):
    for product in products:
        if products["_id"] == product_id:
            products.remove(product) #remove product
            return jsonify({
                "success": True,
                "message": f"Product {product_id} deleted succeessfully",
                "data": product
            }), 200 #OK
        
    return jsonify({
        "success": False,
        "message": "Product not found",
        
        }), 404 # not found
    


#______ Coupons ______
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10}, 
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
    ]


# GET http://127.0.0.1:5000//api/coupons
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return {"data": coupons} 


# GET http://127.0.0.1:5000//api/coupons/count
@app.route("/api/coupons/count", methods=["GET"])
def get_coupons_count():
    return {"count": len(coupons)}

#POST  http://127.0.0.1:5000//api/coupons
@app.route("/api/coupons", methods=["POST"])
def create_coupon():
    print(f"new coupon: {request.get_json()}") # to get the data sent in the request body as json
    new_coupon = request.get_json()
    new_coupon["_id"] = uuid.uuid4() 
    coupons.append(new_coupon)
    return jsonify({
        "success": True,
        "message": "Coupon created successfully",
        "data": new_coupon
    }), 201 # created



# GET id http://127.0.0.1:5000//api/coupons/2 
@app.route("/api/coupons/<int:coupon_id>", methods=["GET"])
def get_coupon_by_id(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            return jsonify({
                "success": True,
                "message": "Coupon retrieved successfully",
                "data": coupon

            }), 200 #ok
        
    return jsonify({
        "success": False,
        "message": "Coupon not found",

    }), 404 # not found 
        

# PUT  http://127.0.0.1:5000//api/coupons/2 
@app.route("/api/coupons/<int:coupon_id>", methods=["PUT"])
def update_coupon_by_id(coupon_id):
    updated_coupon = request.get_json()
    print(updated_coupon)
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupon["code"] = updated_coupon["code"]
            coupon["discount"] = updated_coupon["discount"]
            return jsonify({
                "success": True,
                "message": f"Coupon {coupon_id} updated successfully",
                "data": coupon
            }), 200 # OK
    return jsonify({
        "success": False,  
        "message": "Coupon not found",
    }), 404 # not found


# DELETE  http://127.0.0.1:5000//api/coupons/2
@app.route("/api/coupons/<int:coupon_id>", methods=["DELETE"])
def delete_coupon_by_id(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupons.remove(coupon) #remove coupon
            return jsonify({
                "success": True,
                "message": f"Coupon {coupon_id} deleted succeessfully",
                "data": coupon
            }), 200 #OK
        
    return jsonify({
        "success": False,
        "message": "Coupon not found",
        
        }), 404 # not found

if __name__ == "__main__":
    app.run(debug=True) 
#When this file is run directly: __name__ == "__main__"
# When this files is imported as module: __name__ == "server.py"
# app. run debug automatically restarts the server 

