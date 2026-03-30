from http.cookies import SimpleCookie


def check_response(cleaned_response):
    version, status_code, reason, headers, body = cleaned_response
    checked_data = {}
    if status_code == 200:
        checked_data["version"] = version
        checked_data["status_code"] = status_code
        checked_data["reason"] = reason
        checked_data["headers"] = headers
        checked_data["body"] = body
        return checked_data
    elif status_code in (301, 302, 303, 304, 305, 306, 307):
        checked_data["redirect"] = True
        location = headers.get("Location") or headers.get("location")
        if location:
            location = location.strip()
            if location.startswith("http"):
                checked_data["full_url"] = location
            else:
                checked_data["path"] = location

        set_cookie = headers.get("Set-Cookie") or headers.get("set-cookie")
        if set_cookie:
            cookie = SimpleCookie()
            cookie.load(set_cookie)
            for key, morsel in cookie.items():
                checked_data["cookie"] = f"{key}={morsel.value}"
                break

        return checked_data
    elif status_code == 404:
        print("Page Doesn't Exists!")
        checked_data["redirect"] = False
        return checked_data

    else:
        print("Internal Error")
        checked_data["redirect"] = False
        return checked_data
