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
  <title>Seller Registration</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
  <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
  <style>
    body {
      height: 100%;
      margin: 0;
      background: linear-gradient(pink, lightblue);
      font-family: 'Times New Roman', Times, serif;
    }
.form-container {
  max-width: 700px;
  margin: 60px auto;
  background-color:white;
  padding: 30px 40px;
  border-radius: 15px;
  box-shadow: 0 0 20px rgba(255, 105, 180, 0.3);
  font-size: 1.1rem;
  border: 1px solid #ffc8dd;
}

h3 {
  text-align: center;
  color: #6f42c1;
  font-weight: bold;
  margin-bottom: 30px;
}

.form-group label {
  font-weight: 600;
  color: #4b007d;
}

.form-control, .form-control-file {
  border-radius: 8px;
  padding: 10px;
  border: 1px solid #ccc;
  transition: all 0.2s ease-in-out;
}

.form-control:focus {
  border-color: #f672a7;
  box-shadow: 0 0 5px rgba(246, 114, 167, 0.5);
}

.btn-dark {
  background-color: #6f42c1;
  border: none;
  padding: 12px 25px;
  font-weight: 600;
  font-size: 16px;
  color: white;
  border-radius: 8px;
  transition: background-color 0.3s ease-in-out;
}

.btn-dark:hover {
  background-color: #512b93;
}

.form-check-label {
  margin-right: 15px;
  color: #4b007d;
}

  </style>
</head>
<body>

  <div class="form-container">
    <form action="seller_reg.py" method="post" enctype="multipart/form-data">
      <h3>Seller Registration</h3>

      <div class="form-group">
        <label for="business_name">Business Name</label>
        <input type="text" id="business_name" name="business_name" class="form-control" placeholder="Business Name" required>
      </div>

      <div class="form-group">
        <label for="seller_name">Seller Full Name</label>
        <input type="text" id="seller_name" name="seller_name" class="form-control" placeholder="Full Name" required>
      </div>

      <div class="form-group">
        <label for="email">Email-ID</label>
        <input type="email" id="email" name="email" class="form-control" placeholder="Email" required>
      </div>

      <div class="form-group">
        <label for="phone">Phone</label>
        <input type="tel" id="phone" name="phone" class="form-control" placeholder="Phone Number" required>
      </div>

      <div class="form-group">
        <label for="aadhaar">Aadhaar Number</label>
        <input type="text" id="aadhaar" name="aadhaar" class="form-control" placeholder="Aadhaar Number" pattern="\d{12}" required>
      </div>

      <div class="form-group">
        <label for="address">Seller Address</label>
        <input type="text" id="address" name="address" class="form-control" placeholder="Address" required>
      </div>

      <div class="form-group">
        <label for="shop_name">Shop Name</label>
        <input type="text" id="shop_name" name="shop_name" class="form-control" placeholder="Shop Name" required>
      </div>

      <div class="form-group">
        <label for="business_address">Business Address</label>
        <input type="text" id="business_address" name="business_address" class="form-control" placeholder="Business Address" required>
      </div>

      <div class="form-group">
        <label for="shop_image">Shop Image</label>
        <input type="file" id="shop_image" name="shop_image" class="form-control-file" accept="image/*" required>
      </div>

      <div class="form-group">
        <label for="license_proof">Shop License Proof</label>
        <input type="file" id="license_proof" name="license_proof" class="form-control-file" accept=".pdf,image/*" required>
      </div>

      <div class="form-group">
        <label for="password">Password</label>
        <input type="password" id="password" name="password" class="form-control" placeholder="Password" required>
      </div>
      <div class="text-center mt-4">
        <button type="submit" class="btn btn-dark">Register</button>
      </div>
    </form>
  </div>

</body>
</html>
""")
form = cgi.FieldStorage()
business_name = form.getvalue("business_name")
seller_name = form.getvalue("seller_name")
email = form.getvalue("email")
phone = form.getvalue("phone")
aadhaar = form.getvalue("aadhaar")
address = form.getvalue("address")
shop_name = form.getvalue("shop_name")
business_address = form.getvalue("business_address")
password = form.getvalue("password")

if "shop_image" in form and "license_proof" in form:
    shop_img_file = form["shop_image"]
    license_file = form["license_proof"]

    shop_img_name = os.path.basename(shop_img_file.filename)
    license_file_name = os.path.basename(license_file.filename)

    open("images/" + shop_img_name, "wb").write(shop_img_file.file.read())
    open("images/" + license_file_name, "wb").write(license_file.file.read())

    q = """INSERT INTO seller_form 
        (business_name, seller_name, email, phone, aadhaar, address, shop_name, business_address, shop_image,
         license_proof, status, password) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    val = (business_name, seller_name, email, phone, aadhaar, address, shop_name, business_address, shop_img_name,
           license_file_name, 'Pending', password)
    
    cur.execute(q, val)
    con.commit()

    print("""
    <script>
        alert("Seller Registered Successfully!");
        windows.location.href="u_login.py"
    </script>
    """)

