#!C:/Users/subhi/AppData/Local/Programs/Python/Python311/python.exe
import pymysql
import cgi
import cgitb
import os

print("Content-type:text/html\r\n\r\n")
cgitb.enable()

form = cgi.FieldStorage()
title = form.getvalue("title")
price = form.getvalue("price")

if title and price:
    con = pymysql.connect(host="localhost", user="root", password="", database="toystores")
    cur = con.cursor()
    query = "INSERT INTO cart_items (title, price) VALUES (%s, %s)"
    cur.execute(query, (title, price))
    con.commit()
    con.close()
    print("Item added successfully.")
    exit()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Toys Store</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body {
      margin: 0;
      padding: 0;
      background: linear-gradient(pink, lightblue);
      font-family: 'Times New Roman', Times, serif;
    }
    .container {
      max-width: 1200px;
      margin: auto;
      padding: 30px 15px;
    }
    .section-title {
      text-align: center;
      font-size: 28px;
      font-weight: bold;
      color: #6f42c1;
      margin: 40px 0 5px;
    }
    .section-subtitle {
      text-align: center;
      font-size: 16px;
      color: #444;
      margin-bottom: 25px;
      font-style: italic;
    }
    .card-container {
      display: flex;
      flex-wrap: wrap;
      gap: 20px;
      justify-content: center;
      margin-bottom: 50px;
    }
    .card {
      background-color: white;
      border-radius: 15px;
      box-shadow: 0 0 20px rgba(255, 105, 180, 0.2);
      border: 1px solid #ffc8dd;
      width: 250px;
      overflow: hidden;
      transition: 0.3s;
    }
    .card:hover {
      transform: scale(1.03);
    }
    .card img {
      width: 100%;
      height: 200px;
      object-fit: cover;
    }
    .card-content {
      padding: 15px;
      text-align: center;
    }
    .card-title {
      color: #4b007d;
      font-size: 18px;
      font-weight: bold;
      margin-bottom: 8px;
    }
    .price {
      color: #d63384;
      font-weight: bold;
      margin-bottom: 12px;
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
    .text-center {
      text-align: center;
    }
  </style>

  <script>
    function addToCart(title, price) {
      fetch("", {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded"
        },
        body: `title=${encodeURIComponent(title)}&price=${encodeURIComponent(price)}`
      })
      .then(response => response.text())
      .then(data => {
        alert("Added to cart: " + title);
      })
      .catch(error => {
        alert("Error adding to cart.");
        console.error(error);
      });
    }
  </script>
</head>
</head>
<body>

<div class="container">

  <div class="section">
    <h3 class="section-title">Soft Toys</h3>
    <p class="section-subtitle">Cuddly and cute companions for all ages.</p>
    <div class="card-container">
      <div class="card">
        <img src="images/stuffed.jpg" alt="Teddy Bear">
        <div class="card-content">
          <div class="card-title">Teddy Bear</div>
          <div class="price">&#8377;499</div>
          <button class="btn" onclick="addToCart('Teddy Bear', 499)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/bunny.jpg" alt="Bunny">
        <div class="card-content">
          <div class="card-title">Bunny Plush</div>
          <div class="price">&#8377;399</div>
          <button class="btn" onclick="addToCart('Bunny Plush', 399)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/elephant.jpg" alt="Elephant">
        <div class="card-content">
          <div class="card-title">Elephant Soft Toy</div>
          <div class="price">&#8377;599</div>
          <button class="btn" onclick="addToCart('Elephant Soft Toy', 599)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/monkey.jpg" alt="Monkey">
        <div class="card-content">
          <div class="card-title">Monkey Plush</div>
          <div class="price">&#8377;349</div>
          <button class="btn" onclick="addToCart('Monkey Plush', 349)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>


  <div class="section">
    <h3 class="section-title">Remote Control</h3>
    <p class="section-subtitle">Fun gadgets that move with the power of a remote!</p>
    <div class="card-container">
      <div class="card">
        <img src="images/car.jpeg" alt="RC Car">
        <div class="card-content">
          <div class="card-title">RC Car</div>
          <div class="price">&#8377;799</div>
          <button class="btn" onclick="addToCart('RC Car', 799)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/chopper.jpeg" alt="RC Helicopter">
        <div class="card-content">
          <div class="card-title">RC Helicopter</div>
          <div class="price">&#8377;1299</div>
          <button class="btn" onclick="addToCart('RC Helicopter', 1299)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/boat.jpeg" alt="RC Boat">
        <div class="card-content">
          <div class="card-title">RC Boat</div>
          <div class="price">&#8377;999</div>
          <button class="btn" onclick="addToCart('RC Boat', 999)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/drone.jpeg" alt="RC Drone">
        <div class="card-content">
          <div class="card-title">RC Drone</div>
          <div class="price">&#8377;1499</div>
          <button class="btn" onclick="addToCart('RC Drone', 1499)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>
<div class="section">
    <h3 class="section-title">Building Sets</h3>
    <p class="section-subtitle">Boost creativity and engineering skills.</p>
    <div class="card-container">
      <div class="card">
        <img src="images/blocks.jpeg" alt="Blocks">
        <div class="card-content">
          <div class="card-title">Colorful Blocks</div>
          <div class="price">&#8377;299</div>
          <button class="btn" onclick="addToCart('Colorful Blocks', 299)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/lego.jpeg" alt="Lego">
        <div class="card-content">
          <div class="card-title">Lego City</div>
          <div class="price">&#8377;899</div>
          <button class="btn" onclick="addToCart('Lego City', 899)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/magnet.jpeg" alt="Magnets">
        <div class="card-content">
          <div class="card-title">Magnet Tiles</div>
          <div class="price">&#8377;1099</div>
          <button class="btn" onclick="addToCart('Magnet Tiles', 1099)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/wooden.jpeg" alt="Wooden Set">
        <div class="card-content">
          <div class="card-title">Wooden Set</div>
          <div class="price">&#8377;599</div>
          <button class="btn" onclick="addToCart('Wooden Set', 599)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>

  <div class="section">
    <h3 class="section-title">Educational Toys</h3>
    <p class="section-subtitle">Play and learn with these smart toys.</p>
    <div class="card-container">
      <div class="card">
        <img src="images/puzzle.jpg" alt="Puzzle">
        <div class="card-content">
          <div class="card-title">Shape Puzzle</div>
          <div class="price">&#8377;249</div>
          <button class="btn" onclick="addToCart('Shape Puzzle', 249)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/alpha.jpeg" alt="Alphabet Set">
        <div class="card-content">
          <div class="card-title">Alphabet Set</div>
          <div class="price">&#8377;349</div>
          <button class="btn" onclick="addToCart('Alphabet Set', 349)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/math.jpeg" alt="Math Toy">
        <div class="card-content">
          <div class="card-title">Math Toy</div>
          <div class="price">&#8377;299</div>
          <button class="btn" onclick="addToCart('Math Toy', 299)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/flashcard.jpeg" alt="Flashcards">
        <div class="card-content">
          <div class="card-title">Flashcards</div>
          <div class="price">&#8377;199</div>
          <button class="btn" onclick="addToCart('Flashcards', 199)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>

  <div class="section">
    <h3 class="section-title">Dolls</h3>
    <p class="section-subtitle">Classic favorites for endless imagination.</p>
    <div class="card-container">
      <div class="card">
        <img src="images/barbie.jpeg" alt="Barbie">
        <div class="card-content">
          <div class="card-title">Barbie</div>
          <div class="price">&#8377;499</div>
          <button class="btn" onclick="addToCart('Barbie', 499)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/baby.jpeg" alt="Baby Alive">
        <div class="card-content">
          <div class="card-title">Baby Alive</div>
          <div class="price">&#8377;599</div>
          <button class="btn" onclick="addToCart('Baby Alive', 599)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/frozen.jpeg" alt="Frozen Doll">
        <div class="card-content">
          <div class="card-title">Frozen Doll</div>
          <div class="price">&#8377;699</div>
          <button class="btn" onclick="addToCart('Frozen Doll', 699)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/princess.jpeg" alt="Princess Doll">
        <div class="card-content">
          <div class="card-title">Princess Doll</div>
          <div class="price">&#8377;399</div>
          <button class="btn" onclick="addToCart('Princess Doll', 399)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>

  <div class="section">
    <h3 class="section-title">Outdoor Toys</h3>
    <p class="section-subtitle">Perfect for playtime in the garden or park.</p>
    <div class="card-container">
      <div class="card">
        <img src="images/football.jpg" alt="Football">
        <div class="card-content">
          <div class="card-title">Kids Football</div>
          <div class="price">&#8377;299</div>
          <button class="btn" onclick="addToCart('Football', 299)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/bat.jpeg" alt="Cricket Bat">
        <div class="card-content">
          <div class="card-title">Cricket Bat</div>
          <div class="price">&#8377;399</div>
          <button class="btn" onclick="addToCart('Cricket Bat', 399)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/frisbee.jpg" alt="Frisbee">
        <div class="card-content">
          <div class="card-title">Frisbee</div>
          <div class="price">&#8377;149</div>
          <button class="btn" onclick="addToCart('Frisbee', 149)">Add to Cart</button>
        </div>
      </div>
      <div class="card">
        <img src="images/skipping.jpeg" alt="Skipping Rope">
        <div class="card-content">
          <div class="card-title">Skipping Rope</div>
          <div class="price">&#8377;99</div>
          <button class="btn" onclick="addToCart('Skipping Rope', 99)">Add to Cart</button>
        </div>
      </div>
    </div>
  </div>

  <div class="text-center" style="margin-top: 30px;">
   <a href="viewcart.py" class="btn btn-primary">Go to Cart</a>
  </div>
</div>
</body>
</html>
""")
