#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe

import pymysql
import cgi
import cgitb
import os
import smtplib

cgitb.enable()

print("content-type:text/html \r\n\r\n")

con = pymysql.connect(host="localhost", user="root", password="", database="yaya_rush")
cur = con.cursor()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>forgot_pw</title>
<style>
  body {
    height: 100vh;
    margin: 0;
    background: linear-gradient(to bottom, lightpink, skyblue);
    font-family: 'Times New Roman', Times, serif;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .login-container {
    background-color: white;
    padding: 40px 30px;
    border-radius: 12px;
    width: 350px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
  }

  h2 {
    text-align: center;
    margin-bottom: 25px;
    color: black;
    font-weight: bold;
  }

  form {
    display: flex;
    flex-direction: column;
  }

  label {
    font-weight: bold;
    margin: 10px 0 5px;
    color: black;
  }

  input[type="text"],
  input[type="password"] {
    padding: 10px;
    font-size: 14px;
    border: 1px solid #ccc;
    border-radius: 5px;
    box-sizing: border-box;
  }

  input[type="submit"] {
    margin-top: 20px;
    padding: 10px;
    background-color: lightcoral;
    color: black;
    border: none;
    border-radius: 5px;
    font-size: 16px;
    cursor: pointer;
  }

  input[type="submit"]:hover {
    background-color: lightpink;
  }

  .signup-text {
    text-align: center;
    margin-top: 15px;
    font-size: 14px;
  }

  .signup-text a {
    color: navy;
    font-weight: bold;
    text-decoration: none;
  }

  .signup-text a:hover {
    text-decoration: underline;
  }
</style>

</head>
<body>
  <div class="login-container">
    <h2>forgot Password</h2>
    <form method="post">
      <label for="email">Email:</label>
      <input type="text" id="email" name="email" placeholder="Enter your email" required>
      <input type="submit" value="submit" name="submit">
    </form>
  </div>
</body>
</html>
""")

form = cgi.FieldStorage()
Email = form.getvalue("email")
Submit = form.getvalue("submit")

if Submit != None:
    d = """ select * from user_reg where email='%s' """ % (Email)
    cur.execute(d)
    d = cur.fetchall()
    for i in d:
        Name = i[1]
        PASSWORD = i[4]
        fromadd = 'sdsubi0610@gmail.com'
        ppassword = 'xcpr tavt ewqo boko'
        toadd = Email
        Subject = "password from Yaya_Rush"
        body = """ Hello, %s your password id %s""" % (Name, PASSWORD)
        msg = """ Subject: {} \n\n {}""".format(Subject, body)
        server = smtplib.SMTP("smtp.gmail.com:587")
        server.ehlo()
        server.starttls()
        server.login(fromadd, ppassword)
        server.sendmail(fromadd, toadd, msg)
        server.quit()

        print("""
            <script>
            alert("mail sent successfully");
            </script>
        """)
