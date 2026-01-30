from flask import Flask

app = Flask(__name__)

@app.route("/")
def anniversary():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Happy Anniversary ❤️</title>

<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #ff4e8a, #ff9ecf);
    text-align: center;
    color: white;
}

.container {
    margin-top: 80px;
}

h1 { font-size: 45px; }
p { font-size: 22px; }

button {
    padding: 15px 25px;
    font-size: 18px;
    border: none;
    border-radius: 12px;
    background: white;
    color: #ff4e8a;
    cursor: pointer;
    margin-top: 20px;
}

#surprise {
    display: none;
    margin-top: 30px;
    font-size: 26px;
    animation: fadeIn 1.5s ease-in;
}

@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>

<script>
function showLove() {
    document.getElementById("surprise").style.display = "block";
}
</script>

</head>

<body>

<div class="container">
<h1>Happy 3rd Anniversary ❤️</h1>
<p>I love you Shambhavi 🐼</p>
<p>My forever Panda 💕</p>

<button onclick="showLove()">Click my heart ❤️</button>

<div id="surprise">
🎂🌹  
You are my happiness, my smile, my world.  
3 years and forever to go. ❤️
</div>
</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
