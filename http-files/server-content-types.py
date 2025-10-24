import socket
from handler import get_content_type,read_file, build_response, handle_request 

HOST = "127.0.0.1"
PORT = 8080
WEB_ROOT = './www'

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as myServer:
        myServer.bind((HOST, PORT))
        myServer.listen(5)
        print(f"LISTENING on {HOST}:{PORT}")

        while True:
            client, address = myServer.accept()
            handle_request(client, WEB_ROOT)

if __name__ == "__main__":
    start_server()


