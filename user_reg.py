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
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
  <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
  <link rel="stylesheet" href="reg.css">
</head>
<script>
    function validateForm() {
      var name = document.getElementById("name").value.trim();
      var email = document.getElementById("email").value.trim();
      var phone = document.getElementById("phone").value.trim();
      var addr = document.getElementById("addr").value.trim();
      var city = document.getElementById("city").value.trim();
      var state = document.getElementById("state").value.trim();
      var pin = document.getElementById("pincode").value.trim();
      var country = document.getElementById("country").value.trim();
      var password = document.getElementById("password").value;
      var confirmPassword = document.getElementById("confirm_password").value;

      if (!name || !email || !phone || !addr || !city || !state || !pin || !country || !password || !confirmPassword) {
        alert("Please fill in all required fields.");
        return false;
      }

      if (!email.includes("@") || !email.includes(".")) {
        alert("Enter a valid email address.");
        return false;
      }

      if (phone.length !== 10 || isNaN(phone)) {
        alert("Enter a valid 10-digit mobile number.");
        return false;
      }

      if (pin.length !== 6 || isNaN(pin)) {
        alert("Enter a valid 6-digit pincode.");
        return false;
      }

      if (password !== confirmPassword) {
        alert("Passwords do not match.");
        return false;
      }

      return true;
    }
  </script>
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
    <form method="post" enctype="multipart/form-data">
      <h3>Customer Registration</h3>

      <div class="form-group">
        <label for="name">Full Name</label>
        <input type="text" id="name" name="name" class="form-control" placeholder="Full Name" required>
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
        <label for="password">Password</label>
        <input type="password" id="password" name="password" class="form-control" placeholder="Password" required>
      </div>

      <div class="form-group">
        <label for="confirm_password">Confirm Password</label>
        <input type="password" id="confirm_password" name="confirm_password" class="form-control" placeholder="Confirm Password" required>
      </div>

      <div class="form-group">
        <label>Gender</label><br>
        <div class="form-check form-check-inline">
          <input class="form-check-input" type="radio" name="gender" id="male" value="Male" required>
          <label class="form-check-label" for="male">Male</label>
        </div>
        <div class="form-check form-check-inline">
          <input class="form-check-input" type="radio" name="gender" id="female" value="Female">
          <label class="form-check-label" for="female">Female</label>
        </div>
      </div>

      <div class="form-group">
        <label for="addr">Address</label>
        <input type="text" id="addr" name="addr" class="form-control" placeholder="Address" required>
      </div>

      <div class="form-group">
        <label for="city">City</label>
        <input type="text" id="city" name="city" class="form-control" placeholder="City" required>
      </div>

      <div class="form-group">
        <label for="pincode">Pincode</label>
        <input type="text" id="pincode" name="pincode" class="form-control" placeholder="Pincode" pattern="{6}" required>
      </div>

      <div class="form-group">
        <label for="state">State</label>
        <input type="text" id="state" name="state" class="form-control" placeholder="State" required>
      </div>

      <div class="form-group">
        <label for="country">Country</label>
        <input type="text" id="country" name="country" class="form-control" placeholder="Country" required>
      </div>

      <div class="form-group">
        <label for="profile">Profile Pic</label>
        <input type="file" id="profile" name="profile" class="form-control-file" accept="image/*">
      </div>

      <div class="text-center mt-4">
        <a href="login.py"><input type="submit" name="submit" class="btn btn-info"></a>
      </div>
    </form>
  </div>
</body>
</html>
""")

form = cgi.FieldStorage()
Name = form.getvalue("name")
Email = form.getvalue("email")
Phone = form.getvalue("phone")
Password = form.getvalue("password")
Gender = form.getvalue("gender")
Address = form.getvalue("addr")
City = form.getvalue("city")
Pincode = form.getvalue("pincode")
State = form.getvalue("state")
Country = form.getvalue("country")
Submit = form.getvalue("submit")

if Submit != None:
    Profile = form['profile']
    fn = os.path.basename(Profile.filename)
    open("images/" + fn, "wb").write(Profile.file.read())

    q = """INSERT INTO user_reg 
       (name, email, phone, password, gender, address, city, pincode, state, country, profile, status)
       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    val = (Name, Email, Phone, Password, Gender, Address, City, Pincode, State, Country, fn, 'True')

    cur.execute(q, val)
    con.commit()

    print("""
    <script>
        alert("Registered Successfully");
    </script>
    """)
