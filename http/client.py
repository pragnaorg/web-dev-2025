import socket

def fetch_page(host, path="/"):
    port = 80
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
        s.sendall(request.encode())

        response = b""
        while True:
            data = s.recv(4096)
            if not data:
                break
            response += data

    # Separate headers and body
    header_data, _, body = response.partition(b"\r\n\r\n")
    print("=== HEADERS ===")
    print(header_data.decode(errors="ignore"))
    print("\n=== BODY ===")
    print(body.decode(errors="ignore"))

# Example usage
fetch_page("example.com")
