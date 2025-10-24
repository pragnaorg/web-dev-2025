import socket
import threading

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024)
            if not msg:
                break
            print("\n" + msg.decode())
        except:
            break
def start_client():
    host = 'localhost'
    port = 12345
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

    print("Connected to chat. Type messages and press Enter. Type 'exit' to quit.")
    while True:
        msg = input()
        if msg.lower() == 'exit':
            break
        client.sendall(msg.encode())

    client.close()

if __name__ == "__main__":
    start_client()
