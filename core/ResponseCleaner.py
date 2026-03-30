def clean_response(response):
    header_part, body = response.split(b"\r\n\r\n", 1)
    first_part, headers = header_part.split(b"\r\n", 1)
    version, status_code, reason = first_part.split(b" ", 2)
    lines = headers.split(b"\r\n")
    headers = {}
    for line in lines:
        if b": " in line:
            name, value = line.split(b": ")
            headers[name.decode().strip()] = value.decode().strip()

    return (
        version.decode(),
        int(status_code.decode()),
        reason.decode(),
        headers,
        body.decode(),
    )
