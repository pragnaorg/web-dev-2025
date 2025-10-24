import socket
import threading

clients = []

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.sendall(message)
            except:
                clients.remove(client)

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    clients.append(conn)
    try:
        while True:
            msg = conn.recv(1024)
            if not msg:
                break
            print(f"[{addr}] {msg.decode()}")
            broadcast(msg, conn)
    finally:
        print(f"[DISCONNECTED] {addr} disconnected.")
        clients.remove(conn)
        conn.close()

def start_server():
    host = 'localhost'
    port = 12345

    myServer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    myServer.bind((host, port))
    myServer.listen()
    print(f"[LISTENING] Server is listening on {host}:{port}")
    while True:
        conn, addr = myServer.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
