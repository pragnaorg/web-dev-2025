import http.server
import socketserver
import json
import os
from urllib.parse import urlparse

DATA_FILE = 'todos.json'
PORT = 8000

def ensure_data_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)

def read_todos():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def write_todos(todos):
    with open(DATA_FILE, 'w') as f:
        json.dump(todos, f)

def handle_request(handler):
    method = handler.command
    path = urlparse(handler.path).path

    if method == 'GET' and path == '/todos':
        todos = read_todos()
        handler.send_response(200)
        handler.send_header('Content-type', 'application/json')
        handler.end_headers()
        handler.wfile.write(json.dumps(todos).encode())

    elif method == 'POST' and path == '/todos':
        length = int(handler.headers['Content-Length'])
        data = json.loads(handler.rfile.read(length))
        todos = read_todos()
        todos.append(data)
        write_todos(todos)
        handler.send_response(201)
        handler.end_headers()

    elif method == 'PUT' and path.startswith('/todos/'):
        try:
            todo_id = int(path.split('/')[-1])
            length = int(handler.headers['Content-Length'])
            data = json.loads(handler.rfile.read(length))
            todos = read_todos()
            if 0 <= todo_id < len(todos):
                todos[todo_id] = data
                write_todos(todos)
                handler.send_response(200)
            else:
                handler.send_response(404)
        except:
            handler.send_response(400)
        handler.end_headers()

    elif method == 'DELETE' and path.startswith('/todos/'):
        try:
            todo_id = int(path.split('/')[-1])
            todos = read_todos()
            if 0 <= todo_id < len(todos):
                todos.pop(todo_id)
                write_todos(todos)
                handler.send_response(200)
            else:
                handler.send_response(404)
        except:
            handler.send_response(400)
        handler.end_headers()

    else:
        http.server.SimpleHTTPRequestHandler.do_GET(handler)

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self): handle_request(self)
    def do_POST(self): handle_request(self)
    def do_PUT(self): handle_request(self)
    def do_DELETE(self): handle_request(self)

if __name__ == '__main__':
    ensure_data_file()
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"Serving at port {PORT}")
        httpd.serve_forever()
