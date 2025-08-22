#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
import pymysql
import cgi
import cgitb
import os
print("content-type:text/html \r\n\r\n")

cgitb.enable()
print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Yaya Rush | Home</title>
  <link rel="stylesheet" href="home.css" />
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
.custom-navbar {
  background-color: #f8a5c2;
}

.navbar-brand {
  font-size: 1.6rem;
  font-weight: bold;
  color: black !important;
}

.logo {
  border-radius: 100%;
  height: 150px;
  width: 150px;
}

.nav-link {
  font-weight: 500;
  color: black !important;
  transition: color 0.3s;
}

.nav-link:hover {
  color: #d63384 !important;
}

.section-title {
  font-weight: 700;
  color: #6f42c1;
}

.product-card {
  border: 2px solid #ffb6c1;
  transition: transform 0.3s ease;
  border-radius: 25px;
  background-color: white;
}

.product-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 6px 16px rgba(255, 182, 193, 0.5);
}

.product-card .card-title {
  font-weight: 600;
  color: #d63384;
}

.price-tag {
  font-size: 1.2rem;
  font-weight: bold;
  color: #e91e63;
}

.btn-buy,
.btn-info {
  background: #ff85a2;
  color: white;
  border: none;
  transition: background 0.10s ease;
}

.btn-info:hover {
  background: skyblue;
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
  <header class="header text-white text-center py-4">
    <div>
    <h1 class="display-4">Yaya Rush</h1>
    <p class="lead">Explore. Shop. Smile.</p>
    </div>
  </header>
  <nav class="navbar navbar-expand-lg navbar-dark custom-navbar sticky-top">
    <a class="navbar-brand font-weight-bold" href="#">YayaRush</a>
    <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNav">
  <ul class="navbar-nav ml-auto">
    <li class="nav-item active">
      <a class="nav-link" href="home.py">Home</a>
    </li>
    <li class="nav-item">
      <a class="nav-link" href="toys.py">Products</a>
    </li>
    <li class="nav-item">
      <a class="nav-link" href="viewcart.py">Cart</a>
    </li>
    <li class="nav-item">
      <a class="nav-link" href="#">Support</a>
    </li>
    <li class="nav-item dropdown">
      <a class="nav-link dropdown-toggle" href="#" id="loginDropdown" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
        Login
      </a>
      <div class="dropdown-menu dropdown-menu-right" aria-labelledby="loginDropdown">
        <a class="dropdown-item" href="u_login.py">User Login</a>
        <a class="dropdown-item" href="s_login.py">Seller Login</a>
      </div>
    </li>
    <li class="nav-item dropdown">
      <a class="nav-link dropdown-toggle" href="#" id="registerDropdown" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
        Register
      </a>
      <div class="dropdown-menu dropdown-menu-right" aria-labelledby="registerDropdown">
        <a class="dropdown-item" href="user_reg.py">User Register</a>
        <a class="dropdown-item" href="seller_reg.py">Seller Register</a>
      </div>
    </li>
  </ul>
</div>

  </nav>
  <div id="mainCarousel" class="carousel slide mt-3" data-ride="carousel">
    <ol class="carousel-indicators">
      <li data-target="#mainCarousel" data-slide-to="0" class="active"></li>
      <li data-target="#mainCarousel" data-slide-to="1"></li>
      <li data-target="#mainCarousel" data-slide-to="2"></li>
    </ol>
    <div class="carousel-inner">
      <div class="carousel-item active">
        <img src="images/offer1.png" alt="Cloths offer" class="w-100">
      </div>
      <div class="carousel-item">
        <img src="images/offer2.png" alt="grocery offer" class="w-100">
      </div>
      <div class="carousel-item">
        <img src="images/offer3.png" alt="furniture offer" class="w-100">
      </div>
    </div>
    <a class="carousel-control-prev" href="#mainCarousel" role="button" data-slide="prev">
      <span class="carousel-control-prev-icon"></span>
    </a>
    <a class="carousel-control-next" href="#mainCarousel" role="button" data-slide="next">
      <span class="carousel-control-next-icon"></span>
    </a>
  </div>
  <section class="container mt-5">
    <h2 class="text-center mb-4 section-title">Featured Products</h2>
    <div class="row">
      <div class="col-md-3 mb-4">
        <div class="card product-card">
          <img src="images/puzzle.jpg" class="card-img-top" alt="Product" height="220px" width="100px">
          <div class="card-body text-center">
            <h5 class="card-title">Educational Toys</h5>
            <p class="card-body">Flashcards | Math Toys | Alpha cards</p>
            <p class="price-tag">Starting at &#8377;999</p>
            <a href="toys.py" class="btn btn-info">Start Shopping</a>
          </div>
        </div>
      </div>
      <div class="col-md-3 mb-4">
        <div class="card product-card">
          <img src="images/stuffed.jpg" class="card-img-top" alt="Product" height="200px" width="100px">
          <div class="card-body text-center">
            <h5 class="card-title">Stuffed Toys</h5>
            <p class="card-body">Stuffed Toys | 6 Months warranty | 20% offer for first order</p>
            <p class="price-tag">Starting at &#8377;500</p>
            <a href="toys.py" class="btn btn-info">Start Shopping</a>
          </div>
        </div>
      </div>
      <div class="col-md-3 mb-4">
        <div class="card product-card">
          <img src="images/car.jpeg" class="card-img-top" alt="Product" height="200px" width="100px">
          <div class="card-body text-center">
            <h5 class="card-title">Remote Controls</h5>
            <p class="card-body">All Remote controls | Rechargeble | 1 year warranty</p>
            <p class="price-tag">Starting at &#8377;699</p>
            <a href="toys.py" class="btn btn-info">Start Shopping</a>
          </div>
        </div>
      </div>
      <div class="col-md-3 mb-4">
        <div class="card product-card">
          <img src="images/blocks.jpeg" class="card-img-top" alt="Product" height="223px" width="100px">
          <div class="card-body text-center">
            <h5 class="card-title">Building Sets</h5>
            <p class="card-body">Building Blocks | Puzzles | ECA toys</p>
            <p class="price-tag">Starting at &#8377;199</p>
            <a href="toys.py" class="btn btn-info">Start Shopping</a>
          </div>
        </div>
      </div>
    </div>
  </section>
  <footer class="footer text-white">
    <div class="container text-md-left">
      <div class="row">
        <div class="col-md-3">
          <h5>Yaya Rush</h5>
          <p>Your trusted online shopping destination.</p>
        </div>
        <div class="col-md-3">
          <h6>Categories</h6>
          <ul class="list-unstyled">
            <li><a href="checkout.py">Checkout</a></li>
            <li><a href="viewcart.py">Cart</a></li>
            <li><a href="home.py">Home</a></li>
            <li><a href="toys.py">Toys</a></li>
          </ul>
        </div>
        <div class="col-md-3">
          <h6>Help</h6>
          <ul class="list-unstyled">
            <li><a href="track_order.py">Track Order</a></li>
            <li><a href="#">Returns</a></li>
            <li><a href="#">Support</a></li>
            <li><a href="#">FAQs</a></li>
          </ul>
        </div>
        <div class="col-md-3">
          <h6>Follow Us</h6>
          <div class="social-icons">
            <a href="#"><span><i class="fab fa-facebook-f mr-3"></i></span></a>
            <a href="https://www.instagram.com/"><span><i class="fab fa-instagram mr-3"></i></span></a>
            <a href="#"><span><i class="fab fa-twitter mr-3"></i></span></a>
            <a href="#"><span><i class="fab fa-youtube"></i></span></a>
          </div>
        </div>
      </div>
    </div>
    <hr class="bg-white">
    <div class="text-center">
      <small>&copy; 2025@Yaya rush. All rights reserved.</small>
    </div>
  </footer>

  <script src="https://code.jquery.com/jquery-3.5.1.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.5.2/dist/js/bootstrap.bundle.min.js"></script>
  <script src="script.js"></script>
</body>
</html>

""")