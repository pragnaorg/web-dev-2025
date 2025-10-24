import os
import mimetypes


get_weather():
    city = path.split('/')[1]
    if city == 'Hyderabad':
        content = "98 F"
    elif city == 'cheanni':
        content = '90 F'


# Returns mime type based on file extesnion. In case we don't understadn file extesnion it is set to application/octet-stream
def get_content_type(file_pth):
    mime_type = mimetypes.guess_type(file_pth)
    return mime_type or 'application/octet-stream'

# Opens the given file, reads its contents and retunr the content
def read_file(file_path):
    if not os.path.isfile(file_path):
        return None
    with open(file_path, 'rb') as file:
        return file.read()

def build_response(status_code, content, content_type = 'text/html'):
    error_dict = {
        200: "OK",
        404: "Not Found",
        405: "Method not found",
        500: "Internal Server Error"
    }
    reason = error_dict.get(status_code)

    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        f"Content-Type: {content_type}",
        f"Content-Lentch: {len(content)}",
        f"Connextion: close",
        "",
        ""
    ]
    encoded_header = "\r\n".join(headers).encode()
    return encoded_header + content

def handle_request(client, root):
    try:
        request = client.recv(1024).decode()
        if not request:
            return
        request_lines = request.splitlines()
        first_line = request_lines[0]
        method, path, _ = first_line.split()

        if method != 'GET':
            client.sendall(build_response(405, "Method not allowed yet"))
            return
        
        if path == '/':
            path = '/index.html'
        elif path.startswith('weather'):
        
        full_path = os.path.join(root, path.lstrip('/'))
        content = read_file(full_path)
        
        if content is None:
            content = b"<h1>404 Not Found</h1>"
            response = build_response(404, content)
        else:
            content_type = get_content_type(full_path)
            response = build_response(200, content, content_type)

        client.sendall(response)
    except Exception as e:
        print (f"Error :{e}")
        client.sendall(build_response(500, f"500 Internal Server Error"))
    finally:
        client.close()
