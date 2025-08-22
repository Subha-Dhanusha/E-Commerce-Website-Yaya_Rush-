#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
import pymysql
import cgi
import cgitb
import os
print("content-type:text/html \r\n\r\n")

cgitb.enable()

con = pymysql.connect(host="localhost", user="root", password="", database="seller_reg")
cur = con.cursor()
print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Seller Dashboard | Yaya Rush💜</title>

  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css" />
  <link rel="stylesheet" href="dashboard.css">

  <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
  
  <script>
    function logout() {
      alert("You have been logged out.");
      window.location.href = "login.html";
    }
  </script>
  <style>
     body {
      height: 100%;
      margin: 0;
      background: linear-gradient(pink, lightblue);
      font-family: 'Times New Roman', Times, serif;
    }
    .sidebar {
      background-color: lightpink;
      height: 100%;
      padding: 30px 20px;
      border-top-right-radius: 20px;
      border-bottom-right-radius: 20px;
      height: auto;
      font-size: x-large;
    }

    .sidebar h3 {
      color:black;
      font-weight: bold;
      font-size: larger;
      margin-bottom: 30px;
      text-align: center;
    }

    .nav-link {
      color:black;
      font-weight: 600;
      padding: 8px 0;
      font-size: larger;
      cursor: pointer;
      font-size: 16px;
    }

    .nav-link:hover {
      color: blue;
    }

    .para {
      font-size: 14px;
      color: black;
      margin: 4px 0;
      display: block;
    }

    .btn-danger {
      background-color: lightcoral;
      border: none;
      padding: 12px 20px;
      color: black;
      font-weight: bold;
      border-radius: 8px;
      box-shadow: 0 40x 10px skyblue;
      width: 200px;
      margin-top: 30px;
    }

    .content {
      background-color: whitesmoke;
      padding: 40px;
      margin: 20px;
      border-radius: 12px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
      height: calc(100vh - 40px);
      overflow-y: auto;
    }

    .content h3 {
      color: #6f42c1;
      font-weight: 700;
    }
    </style>
</head>

<body>
  <div class="container-fluid">
    <div class="row full-height no-gutters">
      
      <div class="col-md-2 sidebar">
        <h3 class="text-center">Seller Panel</h3>
        <ul class="nav flex-column text-center mt-4">
          <li class="nav-item mb-3">
            <details>
              <summary class="nav-link">Products</summary>
              <div class="ml-3 mt-2 text-left">
                <a href="#" class="para">Add Products</a><br>
                <a href="#" class="para">Manage Products</a>
              </div>
            </details>
          </li>
          <li class="nav-item mb-3">
            <details>
              <summary class="nav-link">View Orders</summary>
              <div class="ml-3 mt-2 text-left">
                <a href="#" class="para">All Orders</a><br>
                <a href="#" class="para">Shipped Orders</a><br>
                <a href="#" class="para">Completed Orders</a>
              </div>
            </details>
          </li>
          <li class="nav-item">
            <button class="btn btn-danger mt-3" onclick="logout()">Logout</button>
          </li>
        </ul>
      </div>
      <div class="col-md-10">
        <div class="content">
          <h3>Welcome Seller 👋</h3>
          <p class="lead">Use the panel on the left to manage your products and orders efficiently.</p>
        </div>
      </div>

    </div>
  </div>
</body>
</html>
""")
form = cgi.FieldStorage()
Seller_id = form.getvalue("id")
ProductName = form.getvalue("product_name")
Price = form.getvalue("price")
Stock = form.getvalue("stock")
Submit = form.getvalue("submit")

# Update logic
if Submit != None:
    q = """UPDATE product_table SET product_name=%s, price=%s, stock=%s WHERE seller_id=%s"""
    cur.execute(q, (ProductName, Price, Stock, Seller_id))
    con.commit()
    print(f"""
        <script>
          alert("Product Updated Successfully!");
          location.href = "s_dash.py?id={Seller_id}";
        </script>
    """)