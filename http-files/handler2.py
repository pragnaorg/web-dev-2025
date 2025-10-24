import os
import mimetypes
import json

API_PATH = '/api'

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

def build_response(status_code, content, path, content_type = 'text/html'):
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
    if(path.startswith(API_PATH)):
        header_str = "\r\n".join(headers)
        payload = header_str + content
        return payload.encode()
    else :
        encoded_header = "\r\n".join(headers).encode()
        return encoded_header + content

def send_response(client, root):
    client.sendall(handle_request(client, root))
    client.close()

def handle_api_request(path):
    if path == '/api/todo':
     
        return build_response(200, '{"id":"123", "Description": "Write wekly report", "Status": "Open"}', path, "application/json")
    return build_response(404, '{"message":"This API path is not implemented yet"}', path, "application/json")


def handle_static_request(path, root):
    full_path = os.path.join(root, path.lstrip('/'))
    content = read_file(full_path)
    
    if content is None:
        content = b"<h1>404 Not Found</h1>"
        return build_response(404, content, path)
    else:
        content_type = get_content_type(full_path)
        return build_response(200, content, path, content_type)


def handle_post_request(path, body):
    if path == "/api/echo":
        try:
            data = json.loads(body)
            response = json.dumps({"received": data})
            return build_response(200, response, "application/json")
        except json.JSONDecodeError:
            return build_response(400, '{"error": "Invalid JSON"}', "application/json")


def handle_request(client, root):
    try:
        request = client.recv(1024).decode()
        if not request:
            return
        headers, _, body = request.partition("\r\n\r\n")
        request_lines = headers.splitlines()
        first_line = request_lines[0]
        method, path, _ = first_line.split()

        if method == 'GET':
            if path == '/':
                path = '/index.html'
            if path.startswith(API_PATH):
                return handle_api_request(path)
            else:
                return handle_static_request(path, root)
        elif method == 'POST':
            content_length = 0
            for line in request_lines:
                if line.startswith("Content-Length"):
                    content_length = int(line.split(':')[1].strip())
            if content_length > len(body) :
                remaining = content_length - len(body)
                body += client.recv(remaining).decode()

            if path.startswith(API_PATH):
                return handle_post_request(path, body)
        else:
            client.sendall(build_response(405, "Method not allowed yet"), root)
            return
    except Exception as e:
        print (f"Error :{e}")
        return build_response(500, f"500 Internal Server Error", root)
