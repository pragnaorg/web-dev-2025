import socket


HOST = "127.0.0.1"
PORT = 8000
HOME_DIR = "."

def build_response(status_code, content, content_type="text/html"):
    reason = {
        200: "OK",
        404: "Not Found",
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



myServer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
myServer.bind((HOST, PORT))

myServer.listen(5)
print(f"LISTENING on {HOST}:{PORT}")

while True:
    myClient, address = myServer.accept()
    print(f"Accepted conenction from {address}")

    request_data = myClient.recv(1024).decode('utf-8')
    print(f"Received Request:\n{request_data.strip()}\n")

    request_lines = request_data.splitlines()
    first_line = request_lines[0]
    first_line_items = first_line.split()
    method = first_line_items[0]
    path = first_line_items[1]

    if method == "GET":
        if path == '/':
            file = open("index.html")            
        else:
            try :
                full_path = "./" + path.lstrip('/')
                file = open(full_path, 'rb')
            except:
                file = None
                response = "HTTP/1.1 404 File Not Found\n\n"
            pass

        if file:
            content = file.read()
            file.close()
            response = f"HTTP/1.1 200 OK\n\n {content}" 
    else:
        response = "HTTP/1.1 405 Method is not allowed. Only know how to answer GET\n\n"

    
    myClient.sendall(response.encode())
    myClient.close()