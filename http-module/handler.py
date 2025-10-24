import os
import mimetypes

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
