#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe

import pymysql
import cgi
import cgitb
import os
import html

cgitb.enable()
print("Content-type:text/html\r\n\r\n")

# Connect to the database
con = pymysql.connect(host="localhost", user="root", password="", database="yaya_rush")
cur = con.cursor()

# Get user ID from URL parameter
form = cgi.FieldStorage()
User_id = form.getvalue("user_id")

# Fetch user data
q = "SELECT * FROM user_reg WHERE user_id=%s" % (User_id)
cur.execute(q)
res = cur.fetchall()

for i in res:
    Name = i[1]
    Email = i[2]
    Mobile = i[3]
    Profile = i[12]

    print("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>User Dashboard | Yaya Rush</title>
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
      <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
      <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
      <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
      <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
      <style>
        body {
          margin: 0;
          background: linear-gradient(pink, lightblue);
          font-family: 'Times New Roman', Times, serif;
        }
        .sidebar {
          background-color: lightpink;
          padding: 30px 20px;
          border-top-right-radius: 20px;
          border-bottom-right-radius: 20px;
          font-size: large;
          height: 100vh;
        }
        .sidebar h3 {
          font-weight: bold;
          text-align: center;
          margin-bottom: 30px;
        }
        .nav-link {
          color: black;
          font-weight: 600;
          font-size: 16px;
          cursor: pointer;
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
          box-shadow: 0 4px 10px skyblue;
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
        .profile-card {
          background-color: pink;
          padding: 20px;
          text-align: center;
          border-radius: 10px;
          box-shadow: 0 0 10px rgba(0,0,0,0.1);
          width: 500px;
          margin: 0 auto 30px;
          font-weight:bold
          color: black;
        }
        .profile-pic {
          width: 100px;
          height: 100px;
          border-radius: 50%;
          object-fit: cover;
          margin-bottom: 10px;
        }
        input[type="text"] {
          width: 80%;
          padding: 6px;
          margin: 6px 0;
          border-radius: 5px;
          border: none;
          color: black;
        }
        input[type="submit"] {
          padding: 6px 12px;
          border: none;
          border-radius: 4px;
          background-color: lightcoral;
          color: black;
          font-weight: bold;
          cursor: pointer;
        }
        input[type="submit"]:hover {
          background-color: lightpink;
        }
      </style>
      <script>
        function logout() {
          alert("You have been logged out.");
          window.location.href = "login.html";
        }
      </script>
    </head>""")
    print("""
    <body>
      <div class="container-fluid">
        <div class="row no-gutters">
          <div class="col-md-2 sidebar">
            <h3>User Panel</h3>
            <ul class="nav flex-column text-center mt-4">
              <li class="nav-item mb-3">
                <summary class="nav-link">View Products</summary>
              </li>
              <li class="nav-item mb-3">
                <details>
                  <summary class="nav-link">My Orders</summary>
                  <div class="ml-3 mt-2 text-left">
                    <a href="#" class="para">All Orders</a><br>
                    <a href="#" class="para">Completed Orders</a>
                  </div>
                </details>
              </li>
              <li class="nav-item">
                <a href="home.py"><button class="btn btn-danger" onclick="logout()">Logout</button></a>
              </li>
            </ul>
          </div>

          <div class="col-md-10">
            <div class="content">
              <h3>Welcome Back,%s</h3>
              <p class="lead">Track your orders, manage your profile and more.</p>

              <div class="profile-card">
                <img src="/sample/images/%s" class="profile-pic" alt="Profile Picture">
               <form method="post">
                <input type="hidden" name="user_id" value="%s">
                  <table align="center">
                    <tr>
                      <td><label>Name:</label></td>
                      <td><input type="text" name="name" value="%s"></td>
                    </tr>
                    <tr>
                      <td><label>Phone:</label></td>
                      <td><input type="text" name="phone" value="%s"></td>
                    </tr>
                    <tr>
                      <td><label>Email:</label></td>
                      <td><input type="text" name="email" value="%s"></td>
                    </tr>
                    <tr>
                      <td colspan="2" style="text-align:center; padding-top: 10px;">
                        <input type="submit" name="submit" value="update">
                      </td>
                    </tr>
                  </table>
                </form>
              </div>
            </div>
          </div>
        </div>
      </div>
    </body>
    </html>
  """ % (Name, Profile, User_id, Name, Mobile, Email))



Name_update = form.getvalue("name")
Phone_update = form.getvalue("phone")
Email_update = form.getvalue("email")
Submit = form.getvalue("submit")

if Submit:
    update_query = """
        UPDATE user_reg
        SET name=%s, phone=%s, email=%s
        WHERE user_id=%s
    """
    cur.execute(update_query, (Name_update, Phone_update, Email_update, User_id))
    con.commit()
    print("""
        <script>
            alert("Profile updated successfully!");
            window.location.href = "u_dash.py?user_id=%s";
        </script>
    """ % User_id)
