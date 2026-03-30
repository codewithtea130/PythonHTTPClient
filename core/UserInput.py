import sys
from urllib.parse import urlparse


def get_user_input(url):
    # url = "http://httpbin.org/redirect/1"
    # url = "https://httpbin.org/response-headers?Set-Cookie=session=abc123&Location=/cookies&status=302"
    # url = "https://httpbin.org/cookies/set?session=abc123"
    # url = "https://httpbin.org/redirect/2"
    # url = "https://httpbin.org/redirect-to?url=https://httpbin.org/get"
    # url = "https://httpbin.org/get?name=python&project=http-client"
    if not url:
        url = input("Enter the Url:")

    if not url:
        print("Invalid URL!")
        sys.exit(0)

    parsed_url = urlparse(url)
    if parsed_url.scheme not in ("http", "https"):
        print("Invalid URL!")
        sys.exit(0)

    port = 80 if parsed_url.scheme == "http" else 443

    return url, parsed_url, port
