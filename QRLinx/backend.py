from flask import Flask, render_template

app = Flask(__name__)

#---------------------Routy-------------------------#

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/barcode")
def barcode():
    return render_template("barcode.html")

@app.route("/mailwise")
def mailwise():
    return render_template("mailwise.html")

@app.route("/qr-web")
def qrweb():
    return render_template("qr-web.html")

@app.route("/qr-txt")
def qrtxt():
    return render_template("qr-txt.html")

@app.route("/about-us")
def aboutus():
    return render_template("about.html")

#---------------------smyčka-------------------------#

app.run(debug=True, host="0.0.0.0", port=5000)