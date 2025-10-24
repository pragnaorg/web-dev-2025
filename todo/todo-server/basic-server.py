import socket
import json
import os

TODO_FILE = 'todos.json'

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, 'r') as f:
        return json.load(f)

def save_todos(todos):
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f)

def handle_request(method, path, body):
    todos = load_todos()

    if method == 'GET':
        return '200 OK', json.dumps(todos)

    elif method == 'POST':
        new_todo = json.loads(body)
        todos.append(new_todo)
        save_todos(todos)
        return '201 Created', json.dumps(new_todo)

    elif method == 'PUT':
        updated_todo = json.loads(body)
        for i, todo in enumerate(todos):
            if todo['id'] == updated_todo['id']:
                todos[i] = updated_todo
                save_todos(todos)
                return '200 OK', json.dumps(updated_todo)
        return '404 Not Found', 'Todo not found'

    elif method == 'DELETE':
        todo_id = json.loads(body)['id']
        todos = [todo for todo in todos if todo['id'] != todo_id]
        save_todos(todos)
        return '200 OK', 'Deleted'

    return '400 Bad Request', 'Unsupported method'

def start_server():
    host, port = 'localhost', 8080
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen(5)
        print(f"Server running on http://{host}:{port}")
        while True:
            conn, addr = s.accept()
            with conn:
                request = conn.recv(1024).decode()
                if not request:
                    continue
                lines = request.split('\r\n')
                method, path, _ = lines[0].split()
                body = lines[-1] if lines[-1] else ''
                status, response = handle_request(method, path, body)
                http_response = f"HTTP/1.1 {status}\r\nContent-Type: application/json\r\n\r\n{response}"
                conn.sendall(http_response.encode())

if __name__ == '__main__':
    start_server()
