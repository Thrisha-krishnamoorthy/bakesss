"""
Add sample products to SQLite database
Since binary image data from MySQL dumps is complex to parse, 
this script adds sample products without images
"""

import sqlite3

DB_PATH = 'bakes_db.sqlite'

def add_sample_products():
    """Add sample products to the database"""
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Sample products data (without images for now)
    products = [
        ('Pillaiyar', 'Beautiful Tanjore painting of Lord Ganesha', 4999.00, 'Tanjore Paintings', 10.00, 'in_stock'),
        ('Ashta Lakshmi', 'Tanjore painting featuring the Ashta Lakshmi, the eight manifestations of Goddess Lakshmi', 5999.00, 'Tanjore Paintings', 5.00, 'in_stock'),
        ('Balaji', 'Exquisite Tanjore painting of Lord Balaji', 8999.00, 'Tanjore Paintings', 3.00, 'in_stock'),
        ('Gaja Lakshmi', 'Gaja Lakshmi seated gracefully on a lotus throne flanked by elephants', 6999.00, 'Tanjore Paintings', 4.00, 'in_stock'),
        ('Ganesha', 'Lord Ganesha, the beloved remover of obstacles', 4999.00, 'Tanjore Paintings', 8.00, 'in_stock'),
        ('Shivan Parvathi', 'Lord Shiva and Goddess Parvati seated on Nandi', 7999.00, 'Tanjore Paintings', 2.00, 'in_stock'),
        ('Shivan Family', 'Divine family of Lord Shiva, Goddess Parvati, Ganesha and Kartikeya', 9999.00, 'Tanjore Paintings', 1.00, 'in_stock'),
        ('Kalpavriksha', 'The wish-fulfilling tree with vibrant blossoms', 5499.00, 'Tanjore Paintings', 6.00, 'in_stock'),
        ('Murugar', 'Tanjore painting of Lord Murugan', 6499.00, 'Tanjore Paintings', 4.00, 'in_stock'),
        ('Hanuman', 'Powerful depiction of Lord Hanuman', 5999.00, 'Tanjore Paintings', 5.00, 'in_stock'),
    ]
    
    # Clear existing products
    cursor.execute("DELETE FROM products")
    
    # Insert sample products
    query = """
    INSERT INTO products (name, description, price, category, quantity, status)
    VALUES (?, ?, ?, ?, ?, ?)
    """
    
    for product in products:
        cursor.execute(query, product)
    
    conn.commit()
    
    # Display results
    cursor.execute("SELECT product_id, name, price, quantity, status FROM products")
    products = cursor.fetchall()
    
    print("Sample Products Added:")
    print("="*80)
    print(f"{'ID':<5} {'Name':<20} {'Price':<10} {'Quantity':<10} {'Status':<15}")
    print("="*80)
    
    for product in products:
        print(f"{product[0]:<5} {product[1]:<20} ₹{product[2]:<9.2f} {product[3]:<10} {product[4]:<15}")
    
    print("="*80)
    print(f"Total products: {len(products)}")
    
    conn.close()

if __name__ == '__main__':
    add_sample_products()
