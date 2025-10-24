import socket
import os
import mimetypes

HOST = '127.0.0.1'
PORT = 8080
WEB_ROOT = './static'

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Server running on http://{HOST}:{PORT}")
        while True:
            client_socket, addr = server.accept()
            with client_socket:
                request = client_socket.recv(1024).decode()
                if request:
                    response = handle_request(request, WEB_ROOT)
                    client_socket.sendall(response)


if __name__ == '__main__':
    run_server()