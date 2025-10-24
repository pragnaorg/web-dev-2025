import socket

def start_server():
    host = 'localhost'
    port = 12345

    myServer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    myServer.bind((host, port))
    myServer.listen(1)
    print(f"[LISTENING] Server is listening on {host}:{port}")
    conn, addr = myServer.accept()

    print(f"Connected by {addr}")
    while True:
        data = conn.recv(1024)
        if not data:
            break
        print("Client:", data.decode())
        conn.sendall(data)

if __name__ == '__main__':
    start_server()
