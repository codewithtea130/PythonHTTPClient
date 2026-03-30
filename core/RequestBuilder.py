def build_request(parsed_url, cookie):
    path = parsed_url.path if parsed_url.path else "/"
    if parsed_url.query:
        request = f"GET {path}?{parsed_url.query} HTTP/1.1\r\n"
    else:
        request = f"GET {path} HTTP/1.1\r\n"
    request += f"Host: {parsed_url.netloc}\r\n"
    request += "User-Agent: Mozilla/5.0\r\n"
    request += "Accept: text/html\r\n"

    if cookie:
        request += f"Cookie: {cookie}\r\n"
    request += "Connection: close\r\n"
    request += "\r\n"
    return request.encode()
