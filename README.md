
# 🏪 Inventory & Stock Management API

A **Django REST Framework (DRF)** project for managing **products, suppliers, stock, and sales** — built for real-world business use.  
This system helps businesses track stock levels, purchases, sales, and suppliers efficiently.

---

## 🚀 Features

✅ JWT Authentication (Register, Login, Profile)  
✅ Product Management (CRUD)  
✅ Supplier Management (CRUD)  
✅ Stock Management (In/Out with auto quantity updates)  
✅ Sales Management (with real-time stock reduction)  
✅ RESTful API (Testable with Postman)  
✅ Modular Apps (accounts, products, suppliers, stock, sales)

---

## 🏗️ Tech Stack

- **Python 3.8+**
- **Django 4+**
- **Django REST Framework**
- **djangorestframework-simplejwt**
- **SQLite / PostgreSQL**

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/inventory-api.git
cd inventory-drf
```

### 2️⃣ Create and Activate Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate   # (Windows)
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser
```bash
python manage.py createsuperuser
```

### 6️⃣ Run the Server
```bash
python manage.py runserver
```

Access Admin Panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🔐 Authentication Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| POST | `/api/accounts/register/` | Register new user |
| POST | `/api/accounts/token/` | Obtain JWT token |
| GET | `/api/accounts/profile/` | Get user profile (Auth required) |

---

## 📦 Product Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| GET | `/api/products/` | List all products |
| POST | `/api/products/` | Create new product |
| GET | `/api/products/{id}/` | Retrieve product |
| PUT | `/api/products/{id}/` | Update product |
| DELETE | `/api/products/{id}/` | Delete product |

Example Request:
```json
{
  "name": "Laptop",
  "sku": "LP001",
  "category": "Electronics",
  "quantity": 10,
  "unit_price": 1200
}
```

---

## 🧾 Supplier Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| GET | `/api/suppliers/` | List all suppliers |
| POST | `/api/suppliers/` | Create new supplier |
| PUT | `/api/suppliers/{id}/` | Update supplier |
| DELETE | `/api/suppliers/{id}/` | Delete supplier |

---

## 📈 Stock Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| GET | `/api/stock/stock/` | List stock transactions |
| POST | `/api/stock/stock/` | Add stock in/out |

Example Request (Stock In):
```json
{
  "product_id": 1,
  "supplier_id": 1,
  "action": "IN",
  "quantity": 50,
  "note": "New stock received"
}
```

Example Request (Stock Out):
```json
{
  "product_id": 1,
  "action": "OUT",
  "quantity": 5,
  "note": "Sold items"
}
```

---

## 💰 Sales Endpoints

| Method | Endpoint | Description |
|--------|-----------|-------------|
| GET | `/api/sales/sales/` | List all sales |
| POST | `/api/sales/sales/` | Create sale record |

Example Request:
```json
{
  "product_id": 1,
  "quantity": 2,
  "customer_name": "John Doe",
  "note": "Online order"
}
```

---

## 🧩 Authorization Header Example

For all secured endpoints:
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

---

## 🧠 Testing in Postman

1️⃣ Register user → `/api/accounts/register/`  
2️⃣ Login → `/api/accounts/token/` (copy access token)  
3️⃣ Add supplier → `/api/suppliers/`  
4️⃣ Add product → `/api/products/`  
5️⃣ Add stock → `/api/stock/stock/`  
6️⃣ Create sale → `/api/sales/sales/`  

---

## 🧑‍💻 Project Structure

```
inventory_project/
│
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── products/
├── suppliers/
├── stock/
├── sales/
│
├── inventory_project/
│   ├── settings.py
│   ├── urls.py
│
└── manage.py
```

---

## 🏁 Author

**Developed by:** Zain Choudry (enigmatix)  
**Email:** your_email@example.com  
**GitHub:** [github.com/enigmatix](https://github.com/enigmatix)

---

## 📜 License

This project is licensed under the **MIT License**.  
You can use it for learning or commercial purposes.