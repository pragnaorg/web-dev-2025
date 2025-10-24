import socket

def start_client():
    host = 'localhost'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        print("Connected to server. Type messages and press Enter.")
        while True:
            msg = input("You: ")
            if msg.lower() == 'exit':
                break
            s.sendall(msg.encode())
            data = s.recv(1024)
            print("Server:", data.decode())

if __name__ == '__main__':
    start_client()