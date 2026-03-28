from core.UserInput import get_user_input
from core.RequestBuilder import build_request
from core.ConnectionPart import connect_send_receive_data


def main():
    url = None
    cookie = None
    url, parsed_url, port = get_user_input(url)
    request = build_request(parsed_url, cookie)
    response = connect_send_receive_data(parsed_url, request, port)

    print(response)


if __name__ == "__main__":
    main()
