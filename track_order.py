#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import sys
import io
import pymysql

# Enable error reporting
cgitb.enable()

# Force UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
print("Content-Type: text/html; charset=utf-8\r\n\r\n")

form = cgi.FieldStorage()
tracking_id = form.getvalue("tracking_id")

# Connect to database
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="toystores",
    charset="utf8mb4"
)
cursor = conn.cursor()

print("""
<html>
<head>
    <meta charset="UTF-8">
    <title>Track Your Order</title>
    <style>
        body {
            background: linear-gradient(pink, lightblue);
            font-family: 'Times New Roman', Times, serif;
            text-align: center;
            padding: 30px;
        }
        .card {
            background: white;
            padding: 20px;
            border-radius: 15px;
            display: inline-block;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
            width: 400px;
        }
        input {
            width: 80%;
            padding: 10px;
            border: 1px solid #ccc;
            border-radius: 8px;
            margin-bottom: 10px;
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
        }
        .btn:hover {
            background-color: skyblue;
        }
        table {
            margin-top: 15px;
            width: 100%;
            border-collapse: collapse;
        }
        th, td {
            border: 1px solid #ffc8dd;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #ffb6c1;
            color: #4b007d;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Track Your Order</h2>
        <form method="get">
            <input type="text" name="tracking_id" placeholder="Enter Tracking ID" required>
            <br>
            <button type="submit" class="btn">Track</button>
        </form>
""")

if tracking_id:
    cursor.execute("SELECT name, address, payment_method, order_date FROM orders WHERE tracking_id=%s", (tracking_id,))
    order = cursor.fetchone()

    if order:
        name, address, payment_method, order_date = order
        print(f"""
        <h3>Order Details</h3>
        <table>
            <tr><th>Tracking ID</th><td>{tracking_id}</td></tr>
            <tr><th>Name</th><td>{name}</td></tr>
            <tr><th>Address</th><td>{address}</td></tr>
            <tr><th>Payment Method</th><td>{payment_method}</td></tr>
            <tr><th>Order Date</th><td>{order_date}</td></tr>
            <tr><th>Status</th><td>Processing</td></tr>
        </table>
        """)
    else:
        print("<p style='color:red;'>No order found with that tracking ID.</p>")

print("""
    </div>
</body>
</html>
""")

cursor.close()
conn.close()
