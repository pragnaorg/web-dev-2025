from flask import Flask, render_template, request
 
app = Flask(__name__)
 
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    return render_template("success.html")

'''
@app.route("/register", methods=["POST"])
def register():
    # Validate submission
    if not request.form.get("name") or not request.form.get("subject"):
        return render_template("failure.html")

    # Confirm registration
    return render_template("success.html")
'''

if __name__ == '__main__':
    app.run(debug=True)