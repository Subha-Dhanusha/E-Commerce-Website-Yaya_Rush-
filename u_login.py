#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
import pymysql
import cgi
import cgitb
import os
print("content-type:text/html \r\n\r\n")

cgitb.enable()

con = pymysql.connect(host="localhost", user="root", password="", database="yaya_rush")
cur = con.cursor()
print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Login | Yaya Rush</title>

  <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css" />
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css" />
  <style>
    body {
      font-family: 'Segoe UI', sans-serif;
      background: linear-gradient(to right, pink, lightblue);
      color: black;
    }

    .header {
      background: linear-gradient(to right, #ffccdd, #cceeff);
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
      color: black;
    }

    .header h1,
    .header p {
      color: black;
    }

    .navbar {
      background-color: #f8a5c2;
    }

    .navbar-brand {
      font-size: 1.6rem;
      font-weight: bold;
      color: black !important;
    }

    .nav-link {
      font-weight: 500;
      color: black !important;
      transition: color 0.3s;
    }

    .nav-link:hover {
      color: #d63384 !important;
    }

    .login-container {
      max-width: 400px;
      margin: 60px auto;
      padding: 30px 40px;
      background-color: white;
      border-radius: 20px;
      box-shadow: 0 0 25px rgba(255, 182, 193, 0.5);
    }

    .login-container h2 {
      text-align: center;
      font-weight: bold;
      color: #d63384;
      margin-bottom: 25px;
    }

    .form-control {
      border-radius: 6px;
      padding: 12px;
    }

    .btn-login {
      width: 100%;
      border-radius: 6px;
      padding: 10px;
      font-weight: 600;
      background: #ff85a2;
      color: white;
      border: none;
      transition: background 0.3s ease;
    }

    .btn-login:hover {
      background: #f6c1d1;
    }

    .footer {
      background: linear-gradient(to right, #ffccdd, #cceeff);
      padding-top: 30px;
      color: black;
    }

    .footer h5,
    .footer h6 {
      font-weight: 600;
      color: #d63384;
    }

    .footer a {
      color: #333;
      text-decoration: none;
    }

    .footer a:hover {
      text-decoration: underline;
      color: #d63384;
    }

    .social-icons i {
      color: #ff69b4;
      font-size: 1.4rem;
      transition: transform 0.2s, color 0.3s;
    }

    .social-icons i:hover {
      transform: scale(1.6);
      color: #ff1493;
    }
  </style>
</head>
<body>

  <header class="header text-center py-4">
    <div>
      <h1 class="display-4">Yaya Rush</h1>
      <p class="lead">Explore. Shop. Smile.</p>
    </div>
  </header>

  <nav class="navbar navbar-expand-lg sticky-top">
    <a class="navbar-brand" href="#">YayaRush</a>
    <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ml-auto">
        <li class="nav-item"><a class="nav-link" href="home.py">Home</a></li>
        <li class="nav-item"><a class="nav-link" href="toys.py">Products</a></li>
        <li class="nav-item"><a class="nav-link" href="#">Deals</a></li>
        <li class="nav-item"><a class="nav-link" href="#">Support</a></li>
      </ul>
    </div>
  </nav>

  <div class="login-container shadow">
    <h2>Login to Yaya Rush</h2>
    <form method="post" enctype="multipart/form-data">
      <div class="form-group">
        <label for="email"><i class="fas fa-envelope mr-2"></i>Email address</label>
        <input type="email" class="form-control" name="email" required />
      </div>
      <div class="form-group">
        <label for="password"><i class="fas fa-lock mr-2"></i>Password</label>
        <input type="password" class="form-control" name="password" required />
      </div>
      <button type="submit" class="btn btn-login">Login</button>
      <p class="text-center mt-3">Don't have an account? <a href="user_reg.py">Register</a></p>
      <p class="text-center mt-3"><a href="u_pass.py">Forget Password ?</a></p>
    </form>
  </div>

  <footer class="footer mt-5">
    <div class="container text-md-left">
      <div class="row">
        <div class="col-md-3">
          <h5>Yaya Rush</h5>
          <p>Your trusted online shopping destination.</p>
        </div>
        <div class="col-md-3">
          <h6>Categories</h6>
          <ul class="list-unstyled">
            <li><a href="#">Electronics</a></li>
            <li><a href="#">Apparel</a></li>
            <li><a href="#">Home</a></li>
            <li><a href="#">Toys</a></li>
          </ul>
        </div>
        <div class="col-md-3">
          <h6>Help</h6>
          <ul class="list-unstyled">
            <li><a href="#">Track Order</a></li>
            <li><a href="#">Returns</a></li>
            <li><a href="#">Support</a></li>
            <li><a href="#">FAQs</a></li>
          </ul>
        </div>
        <div class="col-md-3">
          <h6>Follow Us</h6>
          <div class="social-icons">
            <a href="#"><i class="fab fa-facebook-f mr-3"></i></a>
            <a href="#"><i class="fab fa-instagram mr-3"></i></a>
            <a href="#"><i class="fab fa-twitter mr-3"></i></a>
            <a href="#"><i class="fab fa-youtube"></i></a>
          </div>
        </div>
      </div>
    </div>
    <hr class="bg-white">
    <div class="text-center">
      <small>&copy; 2025 Yaya Rush. All rights reserved.</small>
    </div>
  </footer>

  <script src="https://code.jquery.com/jquery-3.5.1.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.5.2/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>

""")
form = cgi.FieldStorage()
email = form.getvalue("email")
password = form.getvalue("password")

query = """SELECT * FROM user_reg WHERE email=%s AND password=%s"""
cur.execute(query, (email, password))
result = cur.fetchone()

if result != None:
    User_id=result[0]
    print("""
    <script>
        alert("Login Successful! Welcome to Yaya Rush ");
        window.location.href = "u_dash.py?user_id=%s";
        </script>
""" % (User_id))


