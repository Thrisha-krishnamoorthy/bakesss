import sqlite3
import os

# Database file path
DB_PATH = 'bakes_db.sqlite'

def init_database():
    """Initialize SQLite database with all tables"""
    
    # Remove existing database if it exists
    if os.path.exists(DB_PATH):
        print(f"Removing existing database: {DB_PATH}")
        os.remove(DB_PATH)
    
    # Create new database connection
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("Creating tables...")
    
    # Create admins table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS admins (
        admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL UNIQUE,
        password_hash VARCHAR(255) NOT NULL
    )
    ''')
    
    # Create users table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL UNIQUE,
        phone VARCHAR(15) NOT NULL UNIQUE,
        address TEXT,
        role VARCHAR(10) NOT NULL DEFAULT 'user' CHECK(role IN ('user', 'admin')),
        password_hash VARCHAR(255) NOT NULL
    )
    ''')
    
    # Create products table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(255) NOT NULL,
        description TEXT,
        price DECIMAL(10,2) NOT NULL,
        image_data BLOB,
        category VARCHAR(255),
        quantity DECIMAL(10,2) NOT NULL DEFAULT 0.00,
        status VARCHAR(20) NOT NULL DEFAULT 'in_stock' CHECK(status IN ('in_stock', 'out_of_stock'))
    )
    ''')
    
    # Create contact_messages table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS contact_messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL,
        subject VARCHAR(255) NOT NULL,
        message TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Create orders table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        order_status VARCHAR(50) NOT NULL DEFAULT 'pending' CHECK(order_status IN ('pending', 'order confirmation', 'baked', 'shipped', 'delivered')),
        total_price DECIMAL(10,2) NOT NULL,
        delivery_type VARCHAR(20) NOT NULL CHECK(delivery_type IN ('pickup', 'delivery')),
        delivery_address TEXT,
        payment_status VARCHAR(20) NOT NULL DEFAULT 'not paid' CHECK(payment_status IN ('not paid', 'advance paid', 'full paid')),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        payment_method VARCHAR(20) NOT NULL DEFAULT 'cod' CHECK(payment_method IN ('cod', 'advance')),
        advance_payment DECIMAL(10,2) DEFAULT 0.00,
        map_link VARCHAR(255),
        sizes VARCHAR(20),
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    )
    ''')
    
    # Create order_items table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        sizes VARCHAR(20),
        FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
        FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE CASCADE
    )
    ''')
    
    conn.commit()
    print("All tables created successfully!")
    
    # Display table information
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"\nCreated tables: {[table[0] for table in tables]}")
    
    conn.close()
    print(f"\nDatabase initialized at: {os.path.abspath(DB_PATH)}")

if __name__ == '__main__':
    init_database()
