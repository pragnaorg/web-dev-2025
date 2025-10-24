import socket
# import time

# Define the host and port
SERVER_HOST = '0.0.0.0'
SERVER_PORT = 8080

# ---------- CREATE SOCKET ----------
# socket.socket() -> initializes a new socket.
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Next, we need to connect, or more specifically bind 
# our socket to our computer to tell it where our server should listen 
# for incoming network requests. 
server_socket.bind((SERVER_HOST, SERVER_PORT))

# The final step in socket creation is making socket listen to 
# the incoming connection requests using server_socket.listen().
server_socket.listen(5)

print(f'Listening on port {SERVER_PORT} ...') # if all goes well, we will print that we have started listening on a specific port

while True: # so that we continuously keep listening to new client connections
    # try:
    print('ran') # <----- add print statement to explain the blocking
    client_socket, client_address = server_socket.accept()
    print('ran2')  # <----- add print statement to explain the blocking
    # except BlockingIOError:
    #     time.sleep(1)
    #     continue

    # Next, we need to get the data or in our case, the http request from the client so that we can give
    # an appropriate response. 
    request = client_socket.recv(1500).decode()
    print(request)

    # This request is composed of a request line, headers, and 
    # an optional message body.
    
    # Returns HTTP response
    headers = request.split('\n')
    first_header_components = headers[0].split()

    http_method = first_header_components[0]
    path = first_header_components[1]

    if http_method == 'GET':
        if path == '/':
            fin = open('index.html')
        elif path == '/books':
            fin = open('books.json')
        elif path == '/pragna':
            fin = open('pragna.png', 'rb')
        elif path == '/favicon.ico':
            fin = open('pragna.png', 'rb')
        else:
            fin = None
            response = 'HTTP/1.1 404 File Not Found\n\n' + content
            pass
        if fin:
            content = fin.read()
            fin.close()
            response = 'HTTP/1.1 200 OK\n\n' + content
    else:
        response = 'HTTP/1.1 405 Method Not Allowed\n\nAllow: GET'

    # You have the response created, you only want to send it back to
    # the client. 
    client_socket.sendall(response.encode())

    # Close connection - show what happens if the client socket
    # is not closed.
    client_socket.close()

# Close socket
server_socket.close()