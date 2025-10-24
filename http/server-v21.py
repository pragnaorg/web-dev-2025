import socket
import os
import mimetypes

HOST = '127.0.0.1'
PORT = 8080
BASE_DIR = './public'  # Directory to serve files from

def get_response(path):
    if path == '/':
        path = '/index.html' # Default to index.html

    full_path = os.path.join(BASE_DIR, path.lstrip('/'))
    if not os.path.exists(full_path):
        return b"HTTP/1.1 404 Not Found\r\n\r\nFile not found", b""

    mime_type, _ = mimetypes.guess_type(full_path)
    mime_type = mime_type or 'application/octet-stream'

    with open(full_path, 'rb') as f:
        body = f.read()

    header = f"HTTP/1.1 200 OK\r\nContent-Type: {mime_type}\r\nContent-Length: {len(body)}\r\n\r\n"
    return header.encode(), body

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"Serving HTTP on {HOST}:{PORT}...")

        while True:
            conn, addr = s.accept()
            with conn:
                request = conn.recv(1024).decode()
                if not request:
                    continue

                request_line = request.splitlines()[0]
                method, path, _ = request_line.split()

                if method != 'GET':
                    response = b"HTTP/1.1 405 Method Not Allowed\r\n\r\n"
                    conn.sendall(response)
                    continue

                header, body = get_response(path)
                conn.sendall(header + body)

if __name__ == "__main__":
    run_server()
