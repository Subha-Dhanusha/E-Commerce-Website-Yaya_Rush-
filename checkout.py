#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import sys
import io
import random
import string
import pymysql

# Enable error reporting
cgitb.enable()

# Force UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
print("Content-Type: text/html; charset=utf-8\r\n\r\n")

# Generate tracking ID
def generate_tracking_id():
    return "TRK" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

form = cgi.FieldStorage()

# Connect to database
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="toystores",
    charset="utf8mb4"
)
cursor = conn.cursor()

# If form submitted
if "name" in form and "address" in form and "payment" in form:
    name = form.getvalue("name")
    address = form.getvalue("address")
    payment = form.getvalue("payment")
    tracking_id = generate_tracking_id()

    # Save order (simple example)
    cursor.execute("INSERT INTO orders (name, address, payment_method, tracking_id) VALUES (%s, %s, %s, %s)",
                   (name, address, payment, tracking_id))
    conn.commit()

    # Clear cart (optional)
    cursor.execute("DELETE FROM cart_items")
    conn.commit()

    print(f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Order Confirmation</title>
        <style>
            body {{
                background: linear-gradient(pink, lightblue);
                font-family: 'Times New Roman', Times, serif;
                text-align: center;
                padding: 30px;
            }}
            .card {{
                background: white;
                padding: 20px;
                border-radius: 15px;
                display: inline-block;
                box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
            }}
            h2 {{ color: #6f42c1; }}
            .tracking {{
                font-size: 20px;
                font-weight: bold;
                color: darkgreen;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Thank you for your order, {name}!</h2>
            <p>Your order has been placed successfully.</p>
            <p class="tracking">Tracking ID: {tracking_id}</p>
            <p>We will deliver your order to:</p>
            <p>{address}</p>
            <a href="toys.py" style="margin-right:10px;">Continue Shopping</a>
            <a href="track_order.py?tracking_id={tracking_id}" style="background-color: lightcoral; color: white; padding: 10px 20px; text-decoration: none; border-radius: 8px; font-weight: bold;">Track My Order</a>
        </div>
    </body>
    </html>
    """)

else:
    # Fetch cart items
    cursor.execute("SELECT title, price FROM cart_items")
    rows = cursor.fetchall()

    total_price = sum(row[1] for row in rows)

    print("""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Checkout</title>
        <style>
            body {
                background: linear-gradient(pink, lightblue);
                font-family: 'Times New Roman', Times, serif;
                padding: 20px;
            }
            h2 { text-align: center; color: #6f42c1; }
            table {
                border-collapse: collapse;
                width: 80%;
                margin: 20px auto;
                background: white;
                border-radius: 15px;
                overflow: hidden;
                box-shadow: 0 0 20px rgba(255, 105, 180, 0.2);
            }
            th, td {
                border: 1px solid #ffc8dd;
                padding: 12px;
                text-align: center;
            }
            th { background-color: #ffb6c1; color: #4b007d; }
            form {
                width: 50%;
                margin: 0 auto;
                background: white;
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
            }
            input, textarea, select {
                width: 100%;
                padding: 10px;
                margin: 10px 0;
                border: 1px solid #ccc;
                border-radius: 5px;
            }
            .btn {
                background-color: lightcoral;
                color: white;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 16px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                transition: background-color 0.3s ease;
            }
            .btn:hover {
                background-color: skyblue;
            }
        </style>
    </head>
    <body>
        <h2>Checkout</h2>
        <table>
            <tr>
                <th>Item</th>
                <th>Price (&#8377;)</th>
            </tr>
    """)

    if rows:
        for title, price in rows:
            print(f"<tr><td>{title}</td><td>&#8377;{price}</td></tr>")
        print(f"<tr><td><b>Total</b></td><td><b>&#8377;{total_price}</b></td></tr>")
    else:
        print("<tr><td colspan='2'>Your cart is empty</td></tr>")

    print("""
        </table>
        <form method="post">
            <label>Full Name</label>
            <input type="text" name="name" required>

            <label>Address</label>
            <textarea name="address" rows="3" required></textarea>

            <label>Payment Method</label>
            <select name="payment" required>
                <option value="Credit Card">Credit Card</option>
                <option value="Debit Card">Debit Card</option>
                <option value="UPI">UPI</option>
                <option value="Cash on Delivery">Cash on Delivery</option>
            </select>

            <button type="submit" class="btn">Place Order</button>
        </form>
    </body>
    </html>
    """)

cursor.close()
conn.close()
