"""
Migration script to transfer data from MySQL to SQLite
This script reads data from the MySQL dump files and inserts it into SQLite database
"""

import sqlite3
import os
import re

# Database file path
DB_PATH = 'bakes_db.sqlite'

def parse_mysql_insert(sql_content):
    """Parse MySQL INSERT statements and extract values"""
    # Find INSERT INTO statements
    insert_pattern = r"INSERT INTO `(\w+)` VALUES (.+?);"
    matches = re.findall(insert_pattern, sql_content, re.DOTALL)
    
    results = []
    for table_name, values_str in matches:
        # Parse the values - handle multiple rows
        # This regex handles values in parentheses
        row_pattern = r"\(([^)]+)\)"
        rows = re.findall(row_pattern, values_str)
        
        parsed_rows = []
        for row in rows:
            # Split by comma, but respect quotes
            values = []
            current_value = ""
            in_quotes = False
            escape_next = False
            
            for char in row + ',':
                if escape_next:
                    current_value += char
                    escape_next = False
                    continue
                    
                if char == '\\':
                    escape_next = True
                    current_value += char
                    continue
                    
                if char == "'" and not escape_next:
                    in_quotes = not in_quotes
                    current_value += char
                    continue
                    
                if char == ',' and not in_quotes:
                    values.append(current_value.strip())
                    current_value = ""
                else:
                    current_value += char
            
            # Clean up values
            cleaned_values = []
            for val in values:
                val = val.strip()
                if val.startswith("'") and val.endswith("'"):
                    # Remove quotes and unescape
                    val = val[1:-1].replace("\\'", "'").replace("\\\\", "\\")
                    cleaned_values.append(val)
                elif val.upper() == 'NULL':
                    cleaned_values.append(None)
                elif val.startswith('_binary'):
                    # Skip binary data for now - will need special handling
                    cleaned_values.append(None)
                else:
                    # Numeric value
                    try:
                        if '.' in val:
                            cleaned_values.append(float(val))
                        else:
                            cleaned_values.append(int(val))
                    except:
                        cleaned_values.append(val)
            
            parsed_rows.append(cleaned_values)
        
        results.append((table_name, parsed_rows))
    
    return results

def migrate_data():
    """Migrate data from MySQL dump files to SQLite"""
    
    # Check if SQLite database exists
    if not os.path.exists(DB_PATH):
        print(f"Error: SQLite database not found at {DB_PATH}")
        print("Please run init_sqlite.py first to create the database")
        return
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # List of dump files to process
    dump_files = [
        ('Dump20260513/bakes_db_admins.sql', 'admins'),
        ('Dump20260513/bakes_db_users.sql', 'users'),
        ('Dump20260513/bakes_db_contact_messages.sql', 'contact_messages'),
        ('Dump20260513/bakes_db_products.sql', 'products'),
        ('Dump20260513/bakes_db_orders.sql', 'orders'),
        ('Dump20260513/bakes_db_order_items.sql', 'order_items'),
    ]
    
    for dump_file, table_name in dump_files:
        if not os.path.exists(dump_file):
            print(f"Warning: Dump file not found: {dump_file}")
            continue
        
        print(f"\nProcessing {dump_file}...")
        
        try:
            with open(dump_file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Parse INSERT statements
            inserts = parse_mysql_insert(content)
            
            for tbl, rows in inserts:
                if tbl.lower() != table_name.lower():
                    continue
                
                print(f"  Found {len(rows)} rows for table {table_name}")
                
                # Get column count from first row
                if not rows:
                    continue
                
                col_count = len(rows[0])
                placeholders = ','.join(['?' for _ in range(col_count)])
                
                # Insert data
                inserted = 0
                for row in rows:
                    try:
                        # Skip rows with binary data in products table (we'll handle separately)
                        if table_name == 'products' and any(isinstance(v, bytes) for v in row):
                            continue
                        
                        cursor.execute(f"INSERT INTO {table_name} VALUES ({placeholders})", row)
                        inserted += 1
                    except sqlite3.Error as e:
                        print(f"    Error inserting row: {e}")
                        print(f"    Row data: {row[:3]}...")  # Print first 3 values
                        continue
                
                print(f"  Successfully inserted {inserted} rows into {table_name}")
        
        except Exception as e:
            print(f"  Error processing {dump_file}: {e}")
            continue
    
    conn.commit()
    
    # Display summary
    print("\n" + "="*50)
    print("Migration Summary:")
    print("="*50)
    
    tables = ['admins', 'users', 'contact_messages', 'products', 'orders', 'order_items']
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table}: {count} rows")
    
    conn.close()
    print(f"\nMigration completed! Database saved at: {os.path.abspath(DB_PATH)}")

if __name__ == '__main__':
    print("MySQL to SQLite Migration Tool")
    print("="*50)
    migrate_data()
