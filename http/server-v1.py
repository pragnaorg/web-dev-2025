import socket

# Define the server host and port
HOST = '127.0.0.1'  # Standard loopback interface address (localhost)
PORT = 8000         # Port to listen on

# 1. Create a TCP socket
#    AF_INET is the address family for IPv4
#    SOCK_STREAM is the socket type for TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# This option allows you to reuse the address immediately after closing the server
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 2. Bind the socket to the host and port
server_socket.bind((HOST, PORT))

# 3. Start listening for incoming client connections
#    The number 1 is the backlog, the number of unaccepted connections
#    that the system will allow before refusing new connections.
server_socket.listen(1)
print(f"Listening on http://{HOST}:{PORT}")

# 4. Loop forever to accept connections
while True:
    # Accept a new connection. This is a blocking call.
    # It waits until a client connects.
    client_socket, client_address = server_socket.accept()
    print(f"Accepted connection from {client_address}")

    # Receive the client's HTTP request (read up to 1024 bytes)
    request_data = client_socket.recv(1024).decode('utf-8')
    print(f"Received Request:\n{request_data.strip()}\n")

    # 5. Prepare the HTTP response
    #    An HTTP response consists of a status line, headers, a blank line,
    #    and the content body.
    response_body = "<html><body><h1>Hello from a Pure Socket Server!</h1><p>This is a minimal web server written in Python.</p></body></html>"
    
    # Construct the HTTP response string
    http_response = f"""HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: {len(response_body)}

{response_body}"""

    # 6. Send the HTTP response back to the client
    #    The response must be encoded into bytes before sending.
    client_socket.sendall(http_response.encode('utf-8'))

    # 7. Close the connection to the client
    client_socket.close()