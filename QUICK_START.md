# Quick Start Guide - SQLite Database

## 🚀 Get Started in 3 Steps

### Step 1: Verify Database
```bash
python verify_migration.py
```

Expected output: ✅ All tables with data counts

### Step 2: Start Admin Application
```bash
cd admin
python app.py
```

Admin Panel: http://localhost:5001

**Test Admin Login:**
- Email: `admin@example.com`
- Password: Check `admin/credentials.txt` or use existing admin

### Step 3: Start User Application
```bash
cd user_project
python app.py
```

User App: http://localhost:5000

**Test User Login:**
- Email: `thrishuthrisha@gmail.com`
- Or register a new user

---

## 📁 Project Structure

```
bakesss/
├── bakes_db.sqlite          # SQLite database file
├── admin/
│   ├── app.py               # Admin Flask app (SQLite)
│   ├── db_config.py         # SQLite connection config
│   └── app_mysql_backup.py  # Original MySQL version
├── user_project/
│   ├── app.py               # User Flask app (SQLite)
│   └── app_mysql_backup.py  # Original MySQL version
├── init_sqlite.py           # Database initialization
├── verify_migration.py      # Database verification
├── add_sample_products.py   # Add sample products
├── MIGRATION_README.md      # Detailed migration guide
└── MIGRATION_SUMMARY.md     # Migration completion report
```

---

## 🔧 Common Commands

### View Database
```bash
sqlite3 bakes_db.sqlite
```

SQLite commands:
```sql
.tables                    -- List all tables
.schema products          -- Show table structure
SELECT * FROM products;   -- Query data
.quit                     -- Exit
```

### Add Sample Products
```bash
python add_sample_products.py
```

### Check Database Integrity
```bash
sqlite3 bakes_db.sqlite "PRAGMA integrity_check;"
```

---

## 📊 Sample Data Included

- **5 Admins** - Ready for admin panel access
- **8 Users** - Test user accounts
- **10 Products** - Tanjore paintings catalog
- **61 Orders** - Historical order data
- **11 Order Items** - Order details

---

## 🎯 API Endpoints

### Admin API (Port 5001)
- `GET /products` - List all products
- `POST /products` - Add new product
- `PUT /products/<id>` - Update product
- `DELETE /products/<id>` - Delete product
- `POST /login-admin` - Admin login
- `GET /orders` - List orders (with filters)
- `PUT /orders/<id>/status` - Update order status
- `PUT /orders/<id>/payment-status` - Update payment status

### User API (Port 5000)
- `POST /register` - Register new user
- `POST /login` - User login
- `GET /products` - Browse products
- `POST /orders` - Place order
- `GET /orders/user/email/<email>` - Get user orders
- `GET /orders/details/<id>` - Get order details

---

## ✅ What Works

- ✅ User registration & login
- ✅ Admin authentication
- ✅ Product CRUD operations
- ✅ Image upload (BLOB storage)
- ✅ Order placement
- ✅ Order tracking
- ✅ Status updates
- ✅ Payment tracking
- ✅ Inventory management

---

## 🔍 Troubleshooting

### Database locked
- Close all connections
- Restart the application

### Port already in use
```bash
# Change port in app.py
app.run(debug=True, port=5002)  # Use different port
```

### Missing dependencies
```bash
pip install flask flask-cors bcrypt
```

---

## 📚 Documentation

- **MIGRATION_README.md** - Complete migration guide
- **MIGRATION_SUMMARY.md** - Migration results and changes
- **QUICK_START.md** - This file

---

## 🎉 You're All Set!

Your application is now running on SQLite. No MySQL server needed!

**Next Steps:**
1. Test admin panel functionality
2. Test user registration and orders
3. Add product images via admin panel
4. Customize as needed

---

**Need Help?**
- Run `python verify_migration.py` to check database health
- Check application logs for errors
- Review MIGRATION_README.md for detailed information
