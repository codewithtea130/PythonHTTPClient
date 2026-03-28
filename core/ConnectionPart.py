import socket
import ssl


def connect_send_receive_data(parsed_url, request, port):
    host = parsed_url.netloc
    print(request, port)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    response = b""

    try:
        sock.connect((host, port))
        if port == 443:
            context = ssl.create_default_context()
            secure_socket = context.wrap_socket(sock, server_hostname=host)
            try:
                secure_socket.sendall(request)
                while True:
                    chunck = secure_socket.recv(4096)
                    if not chunck:
                        break
                    response += chunck
            finally:
                secure_socket.close()
        else:
            try:
                sock.sendall(request)
                while True:
                    chunck = sock.recv(4096)
                    if not chunck:
                        break
                    response += chunck
            finally:
                sock.close()

    except socket.timeout:
        print("Timeout Error")
        return b""
    except Exception as e:
        print(f"Error {e}")
        return b""

    return response
