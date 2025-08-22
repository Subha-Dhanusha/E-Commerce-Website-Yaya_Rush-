#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
# -*- coding: utf-8 -*-

import cgitb
import sys
import io
cgitb.enable()

# Force UTF-8 output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Content-Type: text/html; charset=utf-8\r\n\r\n")

import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="toystores",
        charset="utf8mb4"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, price, added_on FROM cart_items")
    rows = cursor.fetchall()

    print("""
    <html>
    <head>
        <title>View Cart</title>
        <meta charset="UTF-8">
        <style>
            body {
                margin: 0;
                padding: 0;
                background: linear-gradient(pink, lightblue);
                font-family: 'Times New Roman', Times, serif;
            }
            h2 {
                text-align: center;
                color: #6f42c1;
                margin-top: 30px;
            }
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
            th {
                background-color: #ffb6c1;
                color: #4b007d;
                font-weight: bold;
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
                text-decoration: none;
                display: inline-block;
                margin: 10px;
            }
            .btn:hover {
                background-color: skyblue;
            }
            .center {
                text-align: center;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
    <h2>Your Shopping Cart</h2>
    <table>
    <tr>
        <th>ID</th>
        <th>Title</th>
        <th>Price (&#8377;)</th>
        <th>Added On</th>
    </tr>
    """)

    if rows:
        for row in rows:
            print(f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>&#8377;{row[2]}</td><td>{row[3]}</td></tr>")
    else:
        print("<tr><td colspan='4'>No items in your cart.</td></tr>")

    print("""
    </table>
    <div class="center">
        <a href="toys.py" class="btn">Continue Shopping</a>
        <a href="checkout.py" class="btn">Proceed to Buy</a>
    </div>
    </body>
    </html>
    """)

except Exception as e:
    print(f"<p style='color:red;text-align:center;'>Error: {e}</p>")

finally:
    try:
        cursor.close()
        conn.close()
    except:
        pass
