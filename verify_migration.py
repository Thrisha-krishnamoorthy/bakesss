"""
Verification script to check SQLite database migration
"""

import sqlite3
import os

DB_PATH = 'bakes_db.sqlite'

def verify_database():
    """Verify the SQLite database structure and data"""
    
    if not os.path.exists(DB_PATH):
        print(f"❌ Error: Database file not found at {DB_PATH}")
        return False
    
    print("SQLite Database Verification")
    print("="*80)
    print(f"Database Location: {os.path.abspath(DB_PATH)}")
    print(f"Database Size: {os.path.getsize(DB_PATH) / 1024:.2f} KB")
    print("="*80)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Check tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [row[0] for row in cursor.fetchall() if row[0] != 'sqlite_sequence']
    
    print("\n✅ Tables Found:")
    print("-"*80)
    
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        
        # Get column info
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        col_count = len(columns)
        
        print(f"  {table:<20} - {count:>5} rows, {col_count:>2} columns")
    
    print("\n✅ Table Structures:")
    print("-"*80)
    
    for table in tables:
        print(f"\n{table}:")
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        for col in columns:
            col_id, name, col_type, not_null, default, pk = col
            pk_str = " [PRIMARY KEY]" if pk else ""
            null_str = " NOT NULL" if not_null else ""
            print(f"  - {name:<20} {col_type:<15}{null_str}{pk_str}")
    
    # Check foreign keys
    print("\n✅ Foreign Key Constraints:")
    print("-"*80)
    
    for table in tables:
        cursor.execute(f"PRAGMA foreign_key_list({table})")
        fks = cursor.fetchall()
        if fks:
            print(f"\n{table}:")
            for fk in fks:
                print(f"  - {fk[3]} -> {fk[2]}({fk[4]})")
    
    # Sample data check
    print("\n✅ Sample Data:")
    print("-"*80)
    
    # Check admins
    cursor.execute("SELECT admin_id, name, email FROM admins LIMIT 3")
    admins = cursor.fetchall()
    if admins:
        print("\nAdmins:")
        for admin in admins:
            print(f"  - ID: {admin[0]}, Name: {admin[1]}, Email: {admin[2]}")
    
    # Check users
    cursor.execute("SELECT user_id, name, email FROM users LIMIT 3")
    users = cursor.fetchall()
    if users:
        print("\nUsers:")
        for user in users:
            print(f"  - ID: {user[0]}, Name: {user[1]}, Email: {user[2]}")
    
    # Check products
    cursor.execute("SELECT product_id, name, price, quantity FROM products LIMIT 5")
    products = cursor.fetchall()
    if products:
        print("\nProducts:")
        for product in products:
            print(f"  - ID: {product[0]}, Name: {product[1]}, Price: ₹{product[2]}, Qty: {product[3]}")
    
    # Check orders
    cursor.execute("SELECT order_id, user_id, total_price, order_status FROM orders LIMIT 3")
    orders = cursor.fetchall()
    if orders:
        print("\nOrders:")
        for order in orders:
            print(f"  - Order ID: {order[0]}, User ID: {order[1]}, Total: ₹{order[2]}, Status: {order[3]}")
    
    # Database integrity check
    print("\n✅ Database Integrity Check:")
    print("-"*80)
    cursor.execute("PRAGMA integrity_check")
    result = cursor.fetchone()[0]
    if result == "ok":
        print("  ✓ Database integrity: OK")
    else:
        print(f"  ✗ Database integrity: {result}")
    
    conn.close()
    
    print("\n" + "="*80)
    print("✅ Verification Complete!")
    print("="*80)
    
    return True

if __name__ == '__main__':
    verify_database()
