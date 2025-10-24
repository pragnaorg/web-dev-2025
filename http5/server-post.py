import socket
import os
import mimetypes
import json

HOST = '127.0.0.1'
PORT = 8080
BASE_DIR = './static'

def get_content_type(file_path):
    content_type, _ = mimetypes.guess_type(file_path)
    return content_type or 'application/octet-stream'

def build_http_response(status_code, content, content_type):
    reason = {
        200: 'OK',
        400: 'Bad Request',
        404: 'Not Found',
        405: 'Method Not Allowed',
        500: 'Internal Server Error'
    }.get(status_code, 'OK')

    if isinstance(content, str):
        content = content.encode()

    response_line = f"HTTP/1.1 {status_code} {reason}\r\n"
    headers = f"Content-Type: {content_type}\r\n"
    headers += f"Content-Length: {len(content)}\r\n"
    headers += "Connection: close\r\n\r\n"

    return response_line.encode() + headers.encode() + content

def handle_static_file(path):
    if path == '/':
        path = '/index.html'
    file_path = os.path.join(BASE_DIR, path.lstrip('/'))

    if not os.path.exists(file_path):
        return build_http_response(404, '<h1>404 Not Found</h1>', 'text/html')

    try:
        mode = 'rb' if 'image' in get_content_type(file_path) else 'r'
        with open(file_path, mode) as f:
            content = f.read()
        return build_http_response(200, content, get_content_type(file_path))
    except Exception:
        return build_http_response(500, '<h1>500 Internal Server Error</h1>', 'text/html')

def handle_api_request(path):
    if path == "/api/data":
        return build_http_response(
            200,
            '{"message": "This is test API data"}',
            "application/json"
        )
    return build_http_response(
        404,
        '{"error": "API endpoint not found"}',
        "application/json"
    )

def handle_post_api(path, body):
    if path == "/api/echo":
        try:
            data = json.loads(body)
            response = json.dumps({"received": data})
            return build_http_response(200, response, "application/json")
        except json.JSONDecodeError:
            return build_http_response(400, '{"error": "Invalid JSON"}', "application/json")

    elif path == "/api/save":
        try:
            data = json.loads(body)
            with open("data_store.json", "a") as f:
                json.dump(data, f)
                f.write("\n")
            return build_http_response(200, '{"status": "Data saved"}', "application/json")
        except json.JSONDecodeError:
            return build_http_response(400, '{"error": "Invalid JSON"}', "application/json")
        except Exception as e:
            return build_http_response(500, f'{{"error": "Failed to save: {str(e)}"}}', "application/json")

    return build_http_response(404, '{"error": "API endpoint not found"}', "application/json")

def handle_request(request, client_socket):
    try:
        headers, _, body = request.partition('\r\n\r\n')
        lines = headers.split('\r\n')
        method, path, _ = lines[0].split()

        content_length = 0
        for line in lines:
            if line.lower().startswith('content-length:'):
                content_length = int(line.split(':')[1].strip())

        if method == 'POST' and content_length > len(body):
            remaining = content_length - len(body)
            body += client_socket.recv(remaining).decode()

        print(f"Received {method} request for {path}")

        if method == 'GET':
            if path.startswith('/api/'):
                return handle_api_request(path)
            else:
                return handle_static_file(path)

        elif method == 'POST':
            if path.startswith('/api/'):
                return handle_post_api(path, body)
            else:
                return build_http_response(404, '<h1>404 Not Found</h1>', 'text/html')

        else:
            return build_http_response(405, '<h1>405 Method Not Allowed</h1>', 'text/html')

    except Exception as e:
        return build_http_response(500, f'<h1>500 Server Error</h1><p>{str(e)}</p>', 'text/html')

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Server running at http://{HOST}:{PORT}")
        while True:
            client_socket, addr = server.accept()
            with client_socket:
                request = client_socket.recv(4096).decode()
                if request:
                    response = handle_request(request, client_socket)
                    client_socket.sendall(response)

if __name__ == '__main__':
    run_server()


"""
curl -X POST http://localhost:8080/api/save \
     -H "Content-Type: application/json" \
     -d '{"user": "ravi", "score": 99}'
"""