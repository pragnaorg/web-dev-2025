#
# file : app.py
#
# This is the main application logic for the great to app we are building.
# 
# To run this file
# uv run app.py
# once flask server starts go to http://127.0.0.1:5000

from flask import Flask, render_template, request

app = Flask(__name__)

TODOS = []

# Router for home page of todo app
@app.route('/')
def todos():
    '''Return index.html home for base route'''
    try:
        return render_template('index.html')
    except Exception as e:
        return f"An error occured: {e}", 500
    
# Method to create new todo in our database
@app.route('/add', methods=['post'])
def add():
    #Take the body of the post and create new TODO item in the database
    # make sure this is not a duplicate of existing 
    #TODO: Implplement add function
    return "TODO"    


if __name__ == '__main__':
    app.run(debug=True)
