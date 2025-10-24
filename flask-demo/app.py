# app.py file
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template("index.html")

@app.route('/greet', methods=["POST"])
def greet():
    name = request.form.get('name')
    address = request.form.get('address')
    return render_template("greet.html", name=name, address=address)


if __name__ == '__main__':
    app.run(debug=True)