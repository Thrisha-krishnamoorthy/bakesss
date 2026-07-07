# MySQL to SQLite Migration Guide

This guide explains how to migrate your bakes_db from MySQL to SQLite.

## What Changed

### Database
- **Before**: MySQL database server required
- **After**: SQLite database file (`bakes_db.sqlite`) - no server needed

### Files Modified
1. `admin/db_config.py` - Updated to use SQLite connection
2. `admin/app.py` - Converted all MySQL queries to SQLite syntax
3. `user_project/app.py` - Converted all MySQL queries to SQLite syntax

### Backups Created
- `admin/app_mysql_backup.py` - Original admin Flask app
- `user_project/app_mysql_backup.py` - Original user Flask app

## Migration Steps

### Step 1: Initialize SQLite Database
```bash
python init_sqlite.py
```

This creates `bakes_db.sqlite` with all necessary tables:
- admins
- users
- products
- contact_messages
- orders
- order_items

### Step 2: Migrate Data (Optional)
If you want to transfer existing data from MySQL:

```bash
python migrate_mysql_to_sqlite.py
```

This reads the MySQL dump files from `Dump20260513/` and imports the data into SQLite.

**Note**: Binary image data in products table may need manual handling.

### Step 3: Test the Applications

#### Test Admin App:
```bash
cd admin
python app.py
```
Admin app runs on: http://localhost:5001

#### Test User App:
```bash
cd user_project
python app.py
```
User app runs on: http://localhost:5000

## Key Differences: MySQL vs SQLite

### Query Syntax Changes
| Feature | MySQL | SQLite |
|---------|-------|--------|
| Placeholders | `%s` | `?` |
| Auto Increment | `AUTO_INCREMENT` | `AUTOINCREMENT` |
| ENUM types | `ENUM('a','b')` | `CHECK(col IN ('a','b'))` |
| Dictionary cursor | `cursor(dictionary=True)` | `row_factory = dict_factory` |

### Connection Changes
**MySQL:**
```python
import mysql.connector
connection = mysql.connector.connect(**db_config)
```

**SQLite:**
```python
import sqlite3
connection = sqlite3.connect('bakes_db.sqlite')
connection.row_factory = sqlite3.Row
```

## Functionality Preserved

All application features remain unchanged:
- ✅ User registration and login
- ✅ Admin authentication
- ✅ Product management (CRUD operations)
- ✅ Order placement and tracking
- ✅ Image storage (BLOB)
- ✅ Order status updates
- ✅ Payment status tracking
- ✅ Inventory management

## Database Location

The SQLite database file `bakes_db.sqlite` is created in the project root directory.

## Advantages of SQLite

1. **No Server Required**: No need to run MySQL server
2. **Portable**: Single file database
3. **Zero Configuration**: No setup needed
4. **Lightweight**: Smaller footprint
5. **Fast**: Excellent for small to medium applications

## Rollback to MySQL

If you need to revert to MySQL:

1. Restore backup files:
```bash
Copy-Item admin/app_mysql_backup.py admin/app.py
Copy-Item user_project/app_mysql_backup.py user_project/app.py
```

2. Update `admin/db_config.py` back to MySQL configuration

3. Ensure MySQL server is running with the original database

## Troubleshooting

### Database locked error
- Close all connections to the database
- Only one write operation at a time in SQLite

### Image data not displaying
- Check that BLOB data was properly migrated
- Verify base64 encoding/decoding in the application

### Foreign key constraints
- SQLite foreign keys are disabled by default
- Enable with: `PRAGMA foreign_keys = ON;`

## Dependencies

Make sure you have the required Python packages:

```bash
pip install flask flask-cors bcrypt
```

**Note**: `sqlite3` is included in Python standard library, no installation needed.

## Support

For issues or questions about the migration, check:
1. Application logs for error messages
2. SQLite database integrity: `sqlite3 bakes_db.sqlite "PRAGMA integrity_check;"`
3. Table structure: `sqlite3 bakes_db.sqlite ".schema"`
