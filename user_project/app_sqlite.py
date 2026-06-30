from flask import Flask, request, jsonify
import sqlite3
import bcrypt
from flask_cors import CORS
import os
import base64
from datetime import datetime
from decimal import Decimal

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Database configuration
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'bakes_db.sqlite')

# Function to establish a database connection
def get_db_connection():
    try:
        connection = sqlite3.connect(DB_PATH)
        connection.row_factory = sqlite3.Row
        print("Connected to SQLite database")
        return connection
    except sqlite3.Error as e:
        print(f"Error connecting to SQLite: {e}")
        return None

def dict_factory(cursor, row):
    """Convert sqlite3 row to dictionary"""
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

# Route to register a new user
@app.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()

    # Validate required fields
    required_fields = ['name', 'email', 'phone', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    address = data.get('address', '')  # Optional field
    role = data.get('role', 'user')  # Default role is 'user'
    password = data.get('password')

    # Validate role
    if role not in ['user', 'admin']:
        return jsonify({"error": "Invalid role"}), 400

    # Hash the password
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

    # Check if the email or phone already exists
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    connection.row_factory = dict_factory
    cursor = connection.cursor()
    cursor.execute("SELECT email, phone FROM users WHERE email = ? OR phone = ?", (email, phone))
    existing_user = cursor.fetchone()

    if existing_user:
        cursor.close()
        connection.close()
        if existing_user.get('email') == email:
            return jsonify({"error": f"User with email {email} already exists"}), 400
        elif existing_user.get('phone') == phone:
            return jsonify({"error": f"User with phone {phone} already exists"}), 400

    # Insert the new user
    query = """
    INSERT INTO users (name, email, phone, address, role, password_hash)
    VALUES (?, ?, ?, ?, ?, ?)
    """
    values = (name, email, phone, address, role, hashed_password.decode('utf-8'))  # Store the hashed password

    try:
        cursor.execute(query, values)
        connection.commit()
        return jsonify({"message": "User registered successfully"}), 201
    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/products', methods=['GET'])
def get_products():
    print("Received GET request for products")  # Debug log
    connection = get_db_connection()
    if not connection:
        print("Database connection failed")  # Debug log
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()
        query = "SELECT product_id, name, description, price, image_data, category, quantity, status FROM products"
        cursor.execute(query)
        products = cursor.fetchall()
        
        # Process each product to handle different data types
        for product in products:
            for key, value in product.items():
                if value is None:
                    continue
                if key == 'image_data' and value:
                    # Convert binary image data to base64
                    product[key] = base64.b64encode(value).decode('utf-8')
                elif isinstance(value, (int, float, Decimal)):
                    product[key] = float(value)
                elif isinstance(value, datetime):
                    product[key] = value.isoformat()
                elif isinstance(value, str):
                    product[key] = value
        
        print(f"Found {len(products)} products")  # Debug log
        cursor.close()
        connection.close()
        return jsonify(products)
    except sqlite3.Error as e:
        print(f"Database error: {str(e)}")  # Debug log
        return jsonify({"error": str(e)}), 500


@app.route('/login', methods=['POST'])
def login_user():
    data = request.get_json()
    print("Received data:", data)  # Debug: Print received data

    # Validate required fields
    required_fields = ['email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    email = data.get('email')
    password = data.get('password')

    # Fetch the user from the database
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    connection.row_factory = dict_factory
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()

    if not user:
        cursor.close()
        connection.close()
        return jsonify({"error": "User not found"}), 404

    # Verify the password
    stored_hashed_password = user['password_hash'].encode('utf-8')
    if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password):
        cursor.close()
        connection.close()
        return jsonify({"message": "User login successful"}), 200
    else:
        cursor.close()
        connection.close()
        return jsonify({"error": "Invalid password"}), 401


@app.route('/update-product-quantity', methods=['POST'])
def update_product_quantity():
    data = request.get_json()
    print("Received data:", data)  # Debugging

    required_fields = ['product_id', 'quantity']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    product_id = data['product_id']
    quantity = data['quantity']

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = connection.cursor()
    
    try:
        query = """UPDATE products 
                   SET quantity = ?, 
                       status = CASE WHEN ? = 0 THEN 'out_of_stock' ELSE 'in_stock' END 
                   WHERE product_id = ?"""
        values = (quantity, quantity, product_id)
        cursor.execute(query, values)
        connection.commit()
        
        return jsonify({"message": "Product quantity updated successfully"}), 200
    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders', methods=['POST'])
def place_order():
    data = request.get_json()
    
    # Validate input data
    if not data or 'email' not in data or 'items' not in data:
        return jsonify({"error": "Missing required fields (email, items)"}), 400

    email = data['email']
    items = data['items']
    delivery_type = data.get('delivery_type', 'delivery')
    delivery_address = data.get('delivery_address', '')
    map_link = data.get('map_link', '')  # Get map_link from request
    payment_method = data.get('payment_method', 'cod')
    advance_payment = data.get('advance_payment', 0)

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()

        # Get user_id from email
        cursor.execute("SELECT user_id FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        if not user:
            return jsonify({"error": "User not found"}), 404

        user_id = user['user_id']

        # Validate product stock before processing
        for item in items:
            product_id, quantity, size = item['product_id'], item['quantity'], item.get('size', '')
            if not size:
                return jsonify({"error": f"Size is required for product ID {product_id}"}), 400

            cursor.execute("SELECT quantity FROM products WHERE product_id = ?", (product_id,))
            product = cursor.fetchone()

            if not product:
                return jsonify({"error": f"Product with ID {product_id} does not exist"}), 400

            if product['quantity'] < quantity:
                return jsonify({"error": f"Insufficient stock for product ID {product_id}"}), 400

        # Calculate total price
        total_price = sum(item['price'] * item['quantity'] for item in items)

        # Collect sizes for the order
        sizes_list = [item.get('size', '') for item in items]
        sizes_str = ','.join(sizes_list) if sizes_list else ''

        # Insert order into database
        cursor.execute(
            """INSERT INTO orders (
                user_id, total_price, delivery_type, delivery_address, map_link,
                payment_method, advance_payment, order_status, payment_status, sizes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                user_id, total_price, delivery_type, delivery_address, map_link,
                payment_method, advance_payment, 
                'pending', 'not paid', sizes_str  # Always set as 'not paid' initially
            )
        )
        order_id = cursor.lastrowid

        # Insert order items and update stock manually
        for item in items:
            product_id, quantity, price, size = item['product_id'], item['quantity'], item['price'], item.get('size', '')

            cursor.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, price, sizes) VALUES (?, ?, ?, ?, ?)",
                (order_id, product_id, quantity, price, size)
            )

            # Reduce product quantity **without triggers**
            cursor.execute(
                "UPDATE products SET quantity = quantity - ? WHERE product_id = ?",
                (quantity, product_id)
            )

            # Check if product is out of stock after update
            cursor.execute("SELECT quantity FROM products WHERE product_id = ?", (product_id,))
            updated_product = cursor.fetchone()
            if updated_product['quantity'] == 0:
                cursor.execute("UPDATE products SET status = 'out_of_stock' WHERE product_id = ?", (product_id,))

        connection.commit()
        return jsonify({"message": "Order placed successfully", "order_id": order_id}), 201

    except sqlite3.Error as e:
        connection.rollback()  # Rollback if any error occurs
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        connection.close()

@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    required_fields = ['name', 'description', 'price', 'category', 'quantity']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    name = data.get('name')
    description = data.get('description')
    price = float(data.get('price'))
    image_data = data.get('image_data')  # This should be base64 encoded string
    category = data.get('category')
    quantity = float(data.get('quantity'))

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO products 
            (name, description, price, image_data, category, quantity, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        
        # Convert base64 string to binary if image_data is provided
        binary_image = None
        if image_data:
            try:
                binary_image = base64.b64decode(image_data)
            except Exception as e:
                return jsonify({"error": f"Invalid image data: {str(e)}"}), 400
        
        values = (
            name, 
            description, 
            price, 
            binary_image,
            category, 
            quantity, 
            'in_stock' if quantity > 0 else 'out_of_stock'
        )
        
        cursor.execute(query, values)
        connection.commit()
        cursor.close()
        connection.close()
        return jsonify({"message": "Product added successfully"}), 201
    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500
    
@app.route('/orders/user/email/<string:email>', methods=['GET'])
def fetch_orders_by_email(email):
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()
        
        # First get the user_id from email
        user_query = "SELECT user_id FROM users WHERE email = ?"
        cursor.execute(user_query, (email,))
        user_result = cursor.fetchone()
        
        if not user_result:
            return jsonify({"error": "User not found"}), 404
            
        user_id = user_result['user_id']
        
        # Then get the orders using the user_id with more product details
        query = """
        SELECT o.order_id, o.order_status, o.total_price, o.payment_status, 
               o.delivery_type, o.delivery_address, o.map_link, o.sizes,
               oi.product_id, p.name AS product_name, p.status AS product_status,
               p.image_data, oi.quantity, oi.price as item_price, oi.sizes,
               o.created_at as date
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products p ON oi.product_id = p.product_id
        WHERE o.user_id = ?
        ORDER BY o.created_at DESC
        """
        cursor.execute(query, (user_id,))
        order_details = cursor.fetchall()
        
        if not order_details:
            return jsonify([]), 200
            
        # Process the results to group by order_id
        orders = {}
        for item in order_details:
            order_id = item['order_id']
            if order_id not in orders:
                orders[order_id] = {
                    'order_id': order_id,
                    'order_status': item['order_status'],
                    'total_price': float(item['total_price']),
                    'payment_status': item['payment_status'],
                    'delivery_type': item['delivery_type'],
                    'delivery_address': item['delivery_address'],
                    'map_link': item['map_link'],
                    'sizes': item.get('sizes', ''),
                    'date': item['date'] if item['date'] else None,
                    'products': []
                }
            
            # Handle product image if it's binary
            image_data = item['image_data']
            if isinstance(image_data, bytes):
                image_data = base64.b64encode(image_data).decode('utf-8')
            
            orders[order_id]['products'].append({
                'product_id': item['product_id'],
                'product_name': item['product_name'],
                'product_status': item['product_status'],
                'image_data': image_data,
                'quantity': int(item['quantity']),
                'price': float(item['item_price']),
                'sizes': item.get('sizes', '')
            })
        
        return jsonify(list(orders.values())), 200
        
    except Exception as e:
        print(f"Error fetching orders: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

# Route to get order details by ID
@app.route('/orders/details/<int:order_id>', methods=['GET'])
def fetch_order_details(order_id):
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()
        
        # First check if the order exists
        check_query = "SELECT * FROM orders WHERE order_id = ?"
        cursor.execute(check_query, (order_id,))
        order = cursor.fetchone()
        
        if not order:
            return jsonify({"error": "Order not found"}), 404
        
        # Get order details with product information
        query = """
        SELECT o.order_id, o.order_status, o.total_price, o.payment_status, o.created_at as date,
               o.delivery_type, o.delivery_address, o.map_link, o.sizes,
               oi.product_id, p.name AS product_name, p.status AS product_status, p.image_data,
               oi.quantity, oi.price as item_price, oi.sizes
        FROM orders o
        LEFT JOIN order_items oi ON o.order_id = oi.order_id
        LEFT JOIN products p ON oi.product_id = p.product_id
        WHERE o.order_id = ?
        """
        cursor.execute(query, (order_id,))
        order_details = cursor.fetchall()

        if not order_details:
            # If no products found, return basic order info
            return jsonify({
                "order_id": order["order_id"],
                "order_status": order["order_status"],
                "total_price": float(order["total_price"]),
                "payment_status": order["payment_status"],
                "date": order["created_at"],
                "delivery_type": order["delivery_type"],
                "delivery_address": order["delivery_address"],
                "map_link": order["map_link"],
                "products": []
            }), 200

        # Format the order with all product details
        order_info = {
            "order_id": order_details[0]["order_id"],
            "order_status": order_details[0]["order_status"],
            "total_price": float(order_details[0]["total_price"]),
            "payment_status": order_details[0]["payment_status"],
            "date": order_details[0]["date"],
            "delivery_type": order_details[0]["delivery_type"],
            "delivery_address": order_details[0]["delivery_address"],
            "map_link": order_details[0]["map_link"],
            "sizes": order_details[0].get("sizes", ''),
            "products": []
        }

        for row in order_details:
            if row['product_id'] is not None:  # Check if product exists
                # Handle binary image data
                image_data = row['image_data']
                if isinstance(image_data, bytes):
                    image_data = base64.b64encode(image_data).decode('utf-8')
                
                order_info["products"].append({
                    "product_id": row['product_id'],
                    "product_name": row['product_name'],
                    "product_status": row['product_status'],
                    "image_data": image_data,
                    "quantity": row['quantity'],
                    "price": float(row['item_price']),
                    "sizes": row.get('sizes', '')
                })

        return jsonify(order_info), 200

    except Exception as e:
        print(f"Error fetching order details: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()



if __name__ == '__main__':
    print("Starting Flask server on port 5000...")
    # For development, we'll use HTTP to avoid certificate issues
    app.run(debug=True, host='0.0.0.0', port=5000)
    
    # Uncomment this to use HTTPS once you have proper certificates
    # cert_path = 'flask_certs/cert.pem'
    # key_path = 'flask_certs/key.pem'
    # 
    # if os.path.exists(cert_path) and os.path.exists(key_path):
    #     print("Using SSL certificates for HTTPS")
    #     app.run(
    #         debug=True, 
    #         host='0.0.0.0', 
    #         port=5000,
    #         ssl_context=(cert_path, key_path)
    #     )
    # else:
    #     print("SSL certificates not found. Running in HTTP mode.")
    #     print("To enable HTTPS, run 'python generate_flask_cert.py' to create certificates.")
    #     app.run(debug=True, host='0.0.0.0', port=5000)
