from flask import Flask, request, jsonify, send_from_directory, session
import sqlite3
from db_config import get_db_connection
from flask_cors import CORS
import bcrypt
import base64
from werkzeug.utils import secure_filename
import os
import secrets
from datetime import datetime
from decimal import Decimal

app = Flask(__name__, static_folder='.', static_url_path='')

# Secret key for session management
app.secret_key = secrets.token_hex(32)

# Session configuration
app.config['SESSION_COOKIE_NAME'] = 'admin_session'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

CORS(app, supports_credentials=True, resources={r"/*": {"origins": "*"}})

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def dict_factory(cursor, row):
    """Convert sqlite3 row to dictionary"""
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

# ─────────────────────────────────────────────
# Admin static file routes
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    # Don't intercept API routes
    if filename.startswith('api/'):
        return jsonify({"error": "Not found"}), 404
    try:
        return send_from_directory('.', filename)
    except Exception:
        return jsonify({"error": "File not found"}), 404

# ─────────────────────────────────────────────
# ADMIN AUTH
# ─────────────────────────────────────────────

@app.route('/login-admin', methods=['POST'])
def login_admin():
    data = request.get_json()
    print("Admin login attempt:", data)

    required_fields = ['email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    email = data.get('email')
    password = data.get('password')

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    connection.row_factory = dict_factory
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM admins WHERE email = ?", (email,))
    admin = cursor.fetchone()
    cursor.close()
    connection.close()

    if not admin:
        return jsonify({"error": "Admin not found"}), 404

    stored_hash = admin['password_hash'].encode('utf-8')
    if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
        # Store admin identity in session
        session['admin_id'] = admin['admin_id']
        session['admin_email'] = admin['email']
        session['role'] = 'admin'
        return jsonify({"message": "Admin login successful"}), 200
    else:
        return jsonify({"error": "Invalid password"}), 401

@app.route('/logout-admin', methods=['POST'])
def logout_admin():
    session.pop('admin_id', None)
    session.pop('admin_email', None)
    session.pop('role', None)
    return jsonify({"message": "Admin logged out"}), 200

# ─────────────────────────────────────────────
# USER AUTH
# ─────────────────────────────────────────────

@app.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()

    required_fields = ['name', 'email', 'phone', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    address = data.get('address', '')
    role = data.get('role', 'user')
    password = data.get('password')

    if role not in ['user', 'admin']:
        return jsonify({"error": "Invalid role"}), 400

    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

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

    query = """
    INSERT INTO users (name, email, phone, address, role, password_hash)
    VALUES (?, ?, ?, ?, ?, ?)
    """
    values = (name, email, phone, address, role, hashed_password.decode('utf-8'))

    try:
        cursor.execute(query, values)
        connection.commit()
        return jsonify({"message": "User registered successfully"}), 201
    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/login', methods=['POST'])
def login_user():
    data = request.get_json()
    print("User login attempt:", data)

    required_fields = ['email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    email = data.get('email')
    password = data.get('password')

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    connection.row_factory = dict_factory
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()

    if not user:
        return jsonify({"error": "User not found"}), 404

    stored_hash = user['password_hash'].encode('utf-8')
    if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
        # Store user identity in session under a different key than admin
        session['user_id'] = user['user_id']
        session['user_email'] = user['email']
        session['role'] = 'user'
        return jsonify({"message": "User login successful"}), 200
    else:
        return jsonify({"error": "Invalid password"}), 401

@app.route('/logout-user', methods=['POST'])
def logout_user():
    session.pop('user_id', None)
    session.pop('user_email', None)
    if session.get('role') == 'user':
        session.pop('role', None)
    return jsonify({"message": "User logged out"}), 200

# ─────────────────────────────────────────────
# PRODUCTS (shared by admin & user)
# ─────────────────────────────────────────────

@app.route('/products', methods=['GET'])
def get_products():
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()
        cursor.execute(
            "SELECT product_id, name, description, price, category, quantity, image_data, status FROM products"
        )
        products = cursor.fetchall()

        for product in products:
            if product['image_data']:
                product['image_data'] = base64.b64encode(product['image_data']).decode('utf-8')
            # Ensure numeric types
            product['price'] = float(product['price']) if product['price'] else 0.0
            product['quantity'] = float(product['quantity']) if product['quantity'] else 0.0

        return jsonify(products)
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()
        cursor.execute(
            "SELECT product_id, name, description, price, category, quantity, image_data, status FROM products WHERE product_id = ?",
            (product_id,)
        )
        product = cursor.fetchone()

        if product and product['image_data']:
            product['image_data'] = base64.b64encode(product['image_data']).decode('utf-8')

        return jsonify(product) if product else (jsonify({"error": "Product not found"}), 404)
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/products', methods=['POST'])
def add_product():
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    # Admin upload path: multipart/form-data with image file
    if request.content_type and 'multipart/form-data' in request.content_type:
        if 'image' not in request.files:
            return jsonify({"error": "No image file provided"}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({"error": "No selected file"}), 400

        if not allowed_file(file.filename):
            return jsonify({"error": "Invalid file type"}), 400

        if file.content_length and file.content_length > MAX_FILE_SIZE:
            return jsonify({"error": "File size too large"}), 400

        try:
            image_data = file.read()
            cursor = connection.cursor()
            query = """
            INSERT INTO products (name, description, price, image_data, category, quantity, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """
            quantity = float(request.form.get('quantity', 0))
            values = (
                request.form.get('name'),
                request.form.get('description'),
                float(request.form.get('price')),
                image_data,
                request.form.get('category'),
                quantity,
                'in_stock' if quantity > 0 else 'out_of_stock'
            )
            cursor.execute(query, values)
            connection.commit()
            return jsonify({"message": "Product added successfully", "product_id": cursor.lastrowid}), 201
        except sqlite3.Error as err:
            return jsonify({"error": str(err)}), 500
        finally:
            cursor.close()
            connection.close()

    # User/JSON path: base64 image in JSON body
    else:
        data = request.get_json()
        required_fields = ['name', 'description', 'price', 'category', 'quantity']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Missing required fields"}), 400

        name = data.get('name')
        description = data.get('description')
        price = float(data.get('price'))
        image_data_b64 = data.get('image_data')
        category = data.get('category')
        quantity = float(data.get('quantity'))

        binary_image = None
        if image_data_b64:
            try:
                binary_image = base64.b64decode(image_data_b64)
            except Exception as e:
                return jsonify({"error": f"Invalid image data: {str(e)}"}), 400

        try:
            cursor = connection.cursor()
            query = """
                INSERT INTO products (name, description, price, image_data, category, quantity, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """
            values = (
                name, description, price, binary_image, category, quantity,
                'in_stock' if quantity > 0 else 'out_of_stock'
            )
            cursor.execute(query, values)
            connection.commit()
            return jsonify({"message": "Product added successfully"}), 201
        except sqlite3.Error as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cursor.close()
            connection.close()

@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = connection.cursor()
        update_fields = []
        values = []

        fields = ['name', 'description', 'price', 'category', 'quantity']
        for field in fields:
            if field in request.form:
                update_fields.append(f"{field} = ?")
                value = request.form[field]
                if field in ['price', 'quantity']:
                    value = float(value)
                values.append(value)

        if 'image' in request.files:
            file = request.files['image']
            if file.filename != '' and allowed_file(file.filename):
                update_fields.append("image_data = ?")
                values.append(file.read())

        if not update_fields:
            return jsonify({"error": "No fields to update"}), 400

        query = f"UPDATE products SET {', '.join(update_fields)} WHERE product_id = ?"
        values.append(product_id)

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Product not found"}), 404

        return jsonify({"message": "Product updated successfully"})
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    except ValueError as err:
        return jsonify({"error": f"Invalid value: {str(err)}"}), 400
    finally:
        cursor.close()
        connection.close()

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM products WHERE product_id = ?", (product_id,))
        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Product not found"}), 404

        return jsonify({"message": "Product deleted successfully"})
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/update-product-quantity', methods=['POST'])
def update_product_quantity():
    data = request.get_json()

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
        cursor.execute(query, (quantity, quantity, product_id))
        connection.commit()
        return jsonify({"message": "Product quantity updated successfully"}), 200
    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

# ─────────────────────────────────────────────
# ORDERS (admin read + user place)
# ─────────────────────────────────────────────

@app.route('/orders', methods=['GET'])
def get_orders():
    """Admin: get all orders with optional filters"""
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()

        query = """
            SELECT
                orders.order_id,
                users.name AS customer_name,
                users.email,
                users.phone,
                orders.order_status,
                orders.total_price,
                orders.payment_status,
                orders.advance_payment,
                orders.delivery_type,
                orders.delivery_address,
                orders.map_link,
                products.name AS product_name,
                order_items.quantity,
                order_items.price AS item_price,
                order_items.sizes
            FROM orders
            LEFT JOIN users       ON orders.user_id      = users.user_id
            LEFT JOIN order_items ON orders.order_id     = order_items.order_id
            LEFT JOIN products    ON order_items.product_id = products.product_id
        """

        params = []
        print("Received filter parameters:", request.args)

        if request.args:
            query += " WHERE 1=1"

            if 'delivery_type' in request.args:
                delivery_type = request.args['delivery_type'].lower()
                query += " AND LOWER(COALESCE(orders.delivery_type, '')) = ?"
                params.append(delivery_type)

            if 'order_status' in request.args:
                order_status = request.args['order_status'].lower()
                query += " AND LOWER(COALESCE(orders.order_status, 'pending')) = ?"
                params.append(order_status)

            if 'payment_status' in request.args:
                payment_status = request.args['payment_status'].lower()
                query += " AND LOWER(COALESCE(orders.payment_status, 'not paid')) = ?"
                params.append(payment_status)

        cursor.execute(query, params)
        orders = cursor.fetchall()

        for order in orders:
            order['order_status']   = order['order_status']   or 'pending'
            order['payment_status'] = order['payment_status'] or 'not paid'
            order['delivery_type']  = order['delivery_type']  or ''
            order['total_price']    = float(order['total_price'])    if order['total_price']    else 0.00
            order['advance_payment']= float(order['advance_payment']) if order['advance_payment'] else 0.00
            order['item_price']     = float(order['item_price'])     if order['item_price']     else 0.00
            order['sizes']          = order['sizes'] or ''

        print(f"Found {len(orders)} orders")
        return jsonify(orders)
    except sqlite3.Error as err:
        print(f"Database error: {err}")
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders', methods=['POST'])
def place_order():
    """User: place a new order"""
    data = request.get_json()

    if not data or 'email' not in data or 'items' not in data:
        return jsonify({"error": "Missing required fields (email, items)"}), 400

    email           = data['email']
    items           = data['items']
    delivery_type   = data.get('delivery_type', 'delivery')
    delivery_address= data.get('delivery_address', '')
    map_link        = data.get('map_link', '')
    payment_method  = data.get('payment_method', 'cod')
    advance_payment = data.get('advance_payment', 0)

    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()

        cursor.execute("SELECT user_id FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        if not user:
            return jsonify({"error": "User not found"}), 404

        user_id = user['user_id']

        for item in items:
            product_id = item['product_id']
            quantity   = item['quantity']
            size       = item.get('size', '')
            if not size:
                return jsonify({"error": f"Size is required for product ID {product_id}"}), 400

            cursor.execute("SELECT quantity FROM products WHERE product_id = ?", (product_id,))
            product = cursor.fetchone()
            if not product:
                return jsonify({"error": f"Product with ID {product_id} does not exist"}), 400
            if product['quantity'] < quantity:
                return jsonify({"error": f"Insufficient stock for product ID {product_id}"}), 400

        total_price = sum(item['price'] * item['quantity'] for item in items)
        sizes_str   = ','.join(item.get('size', '') for item in items)

        cursor.execute(
            """INSERT INTO orders (
                user_id, total_price, delivery_type, delivery_address, map_link,
                payment_method, advance_payment, order_status, payment_status, sizes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (user_id, total_price, delivery_type, delivery_address, map_link,
             payment_method, advance_payment, 'pending', 'not paid', sizes_str)
        )
        order_id = cursor.lastrowid

        for item in items:
            product_id = item['product_id']
            quantity   = item['quantity']
            price      = item['price']
            size       = item.get('size', '')

            cursor.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, price, sizes) VALUES (?, ?, ?, ?, ?)",
                (order_id, product_id, quantity, price, size)
            )
            cursor.execute(
                "UPDATE products SET quantity = quantity - ? WHERE product_id = ?",
                (quantity, product_id)
            )
            cursor.execute("SELECT quantity FROM products WHERE product_id = ?", (product_id,))
            updated = cursor.fetchone()
            if updated['quantity'] == 0:
                cursor.execute(
                    "UPDATE products SET status = 'out_of_stock' WHERE product_id = ?",
                    (product_id,)
                )

        connection.commit()
        return jsonify({"message": "Order placed successfully", "order_id": order_id}), 201

    except sqlite3.Error as e:
        connection.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders/user/email/<string:email>', methods=['GET'])
def fetch_orders_by_email(email):
    """User: get own orders by email"""
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()

        cursor.execute("SELECT user_id FROM users WHERE email = ?", (email,))
        user_result = cursor.fetchone()
        if not user_result:
            return jsonify({"error": "User not found"}), 404

        user_id = user_result['user_id']

        query = """
        SELECT o.order_id, o.order_status, o.total_price, o.payment_status,
               o.delivery_type, o.delivery_address, o.map_link, o.sizes,
               oi.product_id, p.name AS product_name, p.status AS product_status,
               p.image_data, oi.quantity, oi.price AS item_price, oi.sizes AS item_sizes,
               o.created_at AS date
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products    p  ON oi.product_id = p.product_id
        WHERE o.user_id = ?
        ORDER BY o.created_at DESC
        """
        cursor.execute(query, (user_id,))
        order_details = cursor.fetchall()

        if not order_details:
            return jsonify([]), 200

        orders = {}
        for item in order_details:
            order_id = item['order_id']
            if order_id not in orders:
                orders[order_id] = {
                    'order_id':        order_id,
                    'order_status':    item['order_status'],
                    'total_price':     float(item['total_price']),
                    'payment_status':  item['payment_status'],
                    'delivery_type':   item['delivery_type'],
                    'delivery_address':item['delivery_address'],
                    'map_link':        item['map_link'],
                    'sizes':           item.get('sizes', ''),
                    'date':            item['date'] if item['date'] else None,
                    'products':        []
                }

            image_data = item['image_data']
            if isinstance(image_data, bytes):
                image_data = base64.b64encode(image_data).decode('utf-8')

            orders[order_id]['products'].append({
                'product_id':    item['product_id'],
                'product_name':  item['product_name'],
                'product_status':item['product_status'],
                'image_data':    image_data,
                'quantity':      int(item['quantity']),
                'price':         float(item['item_price']),
                'sizes':         item.get('item_sizes', '')
            })

        return jsonify(list(orders.values())), 200

    except Exception as e:
        print(f"Error fetching orders: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders/details/<int:order_id>', methods=['GET'])
def fetch_order_details(order_id):
    """User: get a single order's full detail"""
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        connection.row_factory = dict_factory
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,))
        order = cursor.fetchone()
        if not order:
            return jsonify({"error": "Order not found"}), 404

        query = """
        SELECT o.order_id, o.order_status, o.total_price, o.payment_status,
               o.created_at AS date, o.delivery_type, o.delivery_address,
               o.map_link, o.sizes,
               oi.product_id, p.name AS product_name, p.status AS product_status,
               p.image_data, oi.quantity, oi.price AS item_price, oi.sizes AS item_sizes
        FROM orders o
        LEFT JOIN order_items oi ON o.order_id    = oi.order_id
        LEFT JOIN products    p  ON oi.product_id = p.product_id
        WHERE o.order_id = ?
        """
        cursor.execute(query, (order_id,))
        rows = cursor.fetchall()

        if not rows:
            return jsonify({
                "order_id":        order["order_id"],
                "order_status":    order["order_status"],
                "total_price":     float(order["total_price"]),
                "payment_status":  order["payment_status"],
                "date":            order["created_at"],
                "delivery_type":   order["delivery_type"],
                "delivery_address":order["delivery_address"],
                "map_link":        order["map_link"],
                "products":        []
            }), 200

        order_info = {
            "order_id":        rows[0]["order_id"],
            "order_status":    rows[0]["order_status"],
            "total_price":     float(rows[0]["total_price"]),
            "payment_status":  rows[0]["payment_status"],
            "date":            rows[0]["date"],
            "delivery_type":   rows[0]["delivery_type"],
            "delivery_address":rows[0]["delivery_address"],
            "map_link":        rows[0]["map_link"],
            "sizes":           rows[0].get("sizes", ''),
            "products":        []
        }

        for row in rows:
            if row['product_id'] is not None:
                image_data = row['image_data']
                if isinstance(image_data, bytes):
                    image_data = base64.b64encode(image_data).decode('utf-8')

                order_info["products"].append({
                    "product_id":    row['product_id'],
                    "product_name":  row['product_name'],
                    "product_status":row['product_status'],
                    "image_data":    image_data,
                    "quantity":      row['quantity'],
                    "price":         float(row['item_price']),
                    "sizes":         row.get('item_sizes', '')
                })

        return jsonify(order_info), 200

    except Exception as e:
        print(f"Error fetching order details: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()

# ─────────────────────────────────────────────
# ORDER STATUS UPDATES (admin)
# ─────────────────────────────────────────────

@app.route('/update_status', methods=['PUT'])
def update_order_status():
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    data = request.json
    order_id   = data.get("order_id")
    new_status = data.get("new_status")

    allowed_statuses = ["shipped", "delivered"]
    if new_status not in allowed_statuses:
        return jsonify({"error": "Invalid status. Allowed: 'shipped', 'delivered'"}), 400

    try:
        cursor = connection.cursor()
        cursor.execute("UPDATE orders SET order_status = ? WHERE order_id = ?", (new_status, order_id))
        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Order not found"}), 404

        return jsonify({"message": f"Order {order_id} updated to {new_status}"}), 200
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status_endpoint(order_id):
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    data       = request.json
    new_status = data.get('status')

    allowed_statuses = ["pending", "order confirmation", "Painting Ready", "shipped", "delivered"]
    if not new_status or new_status not in allowed_statuses:
        return jsonify({"error": f"Invalid status. Allowed values are: {', '.join(allowed_statuses)}"}), 400

    try:
        cursor = connection.cursor()
        cursor.execute("UPDATE orders SET order_status = ? WHERE order_id = ?", (new_status, order_id))
        connection.commit()

        if cursor.rowcount > 0:
            return jsonify({"success": True, "message": "Order status updated successfully"})
        else:
            return jsonify({"error": "Order not found"}), 404
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

@app.route('/orders/<int:order_id>/payment-status', methods=['PUT'])
def update_payment_status(order_id):
    connection = get_db_connection()
    if connection is None:
        return jsonify({"error": "Database connection failed"}), 500

    data       = request.json
    new_status = data.get('payment_status')

    allowed_statuses = ["not paid", "advance paid", "full paid"]
    if not new_status or new_status not in allowed_statuses:
        return jsonify({"error": f"Invalid status. Allowed values are: {', '.join(allowed_statuses)}"}), 400

    try:
        cursor = connection.cursor()
        cursor.execute("UPDATE orders SET payment_status = ? WHERE order_id = ?", (new_status, order_id))
        connection.commit()

        if cursor.rowcount > 0:
            return jsonify({"success": True, "message": "Payment status updated successfully"})
        else:
            return jsonify({"error": "Order not found"}), 404
    except sqlite3.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()
        connection.close()

# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

if __name__ == '__main__':
    print("Starting combined Flask server on port 5001...")
    app.run(debug=True, host='0.0.0.0', port=5001)
