import socket
import os
import mimetypes

HOST = '127.0.0.1'
PORT = 8080
WEB_ROOT = '.'  # Serve files from current directory

def response_header(status_code, body, content_type='text/html'):
    reason = {
        200: 'OK',
        404: 'Not Found',
        500: 'Internal Server Error'
    }.get(status_code, 'OK')

    header = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\nContent-Length: {len(body)}\r\n\r\n"
    return header.encode(), body
    
def serve_file(path):
    filepath = os.path.join(WEB_ROOT, path.lstrip('/'))

    if os.path.isdir(filepath):
        filepath = os.path.join(filepath, 'index.html')

    if not os.path.exists(filepath):
        return response_header(404) + b"<h1>404 Not Found</h1>"

    try:
        with open(filepath, 'r') as f:
            content = f.read()
        mime_type, _ = mimetypes.guess_type(filepath)
        return response_header(200, content, mime_type or 'application/octet-stream')
    except Exception as e:
        return response_header(500) + f"<h1>500 Internal Server Error</h1><p>{e}</p>".encode()

# Create and run the server
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"Serving files on http://{HOST}:{PORT}/ ...")

    while True:
        client_conn, client_addr = server_socket.accept()
        with client_conn:
            request = client_conn.recv(1024).decode('utf-8')
            print(f"Request from {client_addr}:\n{request}")

            try:
                first_line = request.splitlines()[0]
                method, path, _ = first_line.split()
                if method != 'GET':
                    response = response_header(405) + b"<h1>405 Method Not Allowed</h1>"
                else:
                    response = serve_file(path)
            except Exception as e:
                response = response_header(500) + f"<h1>500 Internal Server Error</h1><p>{e}</p>".encode()

            client_conn.sendall(response)
