import os
import mimetypes
import json

# Returns the correct MIME type for a file
def get_content_type(file_path):
    mime_type, _ = mimetypes.guess_type(file_path)
    return mime_type or "application/octet-stream"

# Reads file content safely
def read_file(file_path):
    if not os.path.isfile(file_path):
        return None
    with open(file_path, "rb") as f:
        return f.read()


def handle_api_request(path):
    if path == "/api/data":
        return build_response(
            200,
            '{"message": "Hello from API!", "status": "success"}',
            "application/json"
        )
    return build_response(
        404,
        '{"error": "API endpoint not found"}',
        "application/json"
    )

def handle_static_file(path, root):
    if path == '/':
        path = '/index.html'
    file_path = os.path.join(root, path.lstrip('/'))

    if not os.path.exists(file_path):
        return build_response(404, '<h1>404 Not Found</h1>')

    try:
        mode = 'rb' if 'image' in get_content_type(file_path) else 'r'
        with open(file_path, mode) as f:
            content = f.read()
        return build_response(200, content, get_content_type(file_path))
    except Exception as e:
        return build_response(500, '<h1>500 Internal Server Error</h1>')



def handle_request(request, root):
    try:
        lines = request.split('\r\n')
        method, path, _ = lines[0].split()
        print(f"Received {method} request for {path}")
        if method != 'GET':
            return build_response(405, '<h1>405 Method Not Allowed</h1>')
        if path.startswith('/api/'):
            return handle_api_request(path)
        else:
            return handle_static_file(path, root)
    except Exception as e:
        return build_response(500, '<h1>500 Server Error</h1>')


# Build HTTP response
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



def handle_api_request(path):
    if path == "/api/data":
        return build_response(
            200,
            '{"message": "This is test API data"}',
            "application/json"
        )
    return build_response(
        404,
        '{"error": "API endpoint not found"}',
        "application/json"
    )

def handle_post_api(path, body):
    if path == "/api/echo":
        try:
            data = json.loads(body)
            response = json.dumps({"received": data})
            return build_response(200, response, "application/json")
        except json.JSONDecodeError:
            return build_response(400, '{"error": "Invalid JSON"}', "application/json")

    elif path == "/api/save":
        try:
            data = json.loads(body)
            with open("data_store.json", "a") as f:
                json.dump(data, f)
                f.write("\n")
            return build_response(200, '{"status": "Data saved"}', "application/json")
        except json.JSONDecodeError:
            return build_response(400, '{"error": "Invalid JSON"}', "application/json")
        except Exception as e:
            return build_response(500, f'{{"error": "Failed to save: {str(e)}"}}', "application/json")

    return build_response(404, '{"error": "API endpoint not found"}', "application/json")

def handle_post_request(request, client_socket):
    try:
        headers, _, body = request.partition('\r\n\r\n')
        lines = headers.split('\r\n')
        method, path, _ = lines[0].split()

        content_length = 0
        for line in lines:
            if line.lower().startswith('content-length:'):
                content_length = int(line.split(':')[1].strip())

        if method == 'POST' and content_length > len(body):
            remaining = content_length - len(body)
            body += client_socket.recv(remaining).decode()

        print(f"Received {method} request for {path}")

        if method == 'GET':
            if path.startswith('/api/'):
                return handle_api_request(path)
            else:
                return handle_static_file(path)
        elif method == 'POST':
            if path.startswith('/api/'):
                return handle_post_api(path, body)
            else:
                return build_response(404, '<h1>404 Not Found</h1>')
        else:
            return build_response(405, '<h1>405 Method Not Allowed</h1>')

    except Exception as e:
        return build_response(500, f'<h1>500 Server Error</h1><p>{str(e)}</p>')
