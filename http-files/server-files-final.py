import socket
import os
import mimetypes

HOST = '127.0.0.1'
PORT = 8080
WEB_ROOT = 'www'

# Returns the correct MIME type for a file
def get_content_type(file_path):
    mime_type, _ = mimetypes.guess_type(file_path)
    return mime_type or "application/octet-stream"

# Reads file content safely
def read_file(file_path):
    if not os.path.isfile(file_path):
        return None
    with open(file_path, "rb") as f:
        return f.read()

# Build HTTP response
def build_response(status_code, content, content_type="text/html"):
    reason = {
        200: "OK",
        404: "Not Found",
        403: "Forbiden",
        500: "Internal Server Error"
    }.get(status_code, "OK")
    
    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        f"Content-Type: {content_type}",
        f"Content-Length: {len(content)}",
        "Connection: close",
        "",
        ""
    ]
    header_bytes = "\r\n".join(headers).encode()
    return header_bytes + content


def handle_request(client_socket):
    try:
        request = client_socket.recv(1024).decode()
        if not request:
            return
        request_line = request.splitlines()[0]
        method, path, _ = request_line.split()
        
        if method != 'GET':
            client_socket.sendall(build_response(405, b'Method Not Allowed'))
            return

        if path == '/':
            path = '/index.html'

        file_path = os.path.join(WEB_ROOT, path.lstrip('/'))
        content = read_file(file_path)

        if content is None:
            content = b"<h1>404 Not Found</h1>"
            response = build_response(404, content)
        else:
            content_type = get_content_type(file_path)
            response = build_response(200, content, content_type)

        client_socket.sendall(response)

    except Exception as e:
        print(f"Error: {e}")
        error_response = build_response(500, b"<h1>500 Internal Server Error</h1>")
        client_socket.sendall(error_response)
    finally:
        client_socket.close()

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        print(f"Serving HTTP on {HOST}:{PORT} ...")
        
        while True:
            client_conn, _ = server_socket.accept()
            handle_request(client_conn)

if __name__ == "__main__":
    start_server()
