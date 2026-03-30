from core.UserInput import get_user_input
from core.RequestBuilder import build_request
from core.ConnectionPart import connect_send_receive_data
from core.ResponseCleaner import clean_response
from core.ResponseChecker import check_response
from urllib.parse import urljoin
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def show_response(checked_response, final_url, redirect_count, cookie):
    version = checked_response.get("version", "Unknown")
    status_code = checked_response.get("status_code", "Unknown")
    headers = checked_response.get("headers", {})
    body = checked_response.get("body", "")

    summary_table = Table(show_header=False, box=None, padding=(0, 1))
    summary_table.add_row("Final URL", final_url)
    summary_table.add_row("HTTP Version", str(version))
    summary_table.add_row("Status Code", str(status_code))
    summary_table.add_row("Redirect Count", str(redirect_count))
    summary_table.add_row("Cookie", cookie if cookie else "No cookie stored")

    console.print()
    console.print(
        Panel(
            summary_table,
            title="HTTP Client Result",
            border_style="cyan",
            expand=False,
        )
    )

    header_table = Table(title="Response Headers", border_style="green")
    header_table.add_column("Header", style="bold cyan", no_wrap=True)
    header_table.add_column("Value", style="white")

    for name, value in headers.items():
        header_table.add_row(str(name), str(value))

    console.print(header_table)

    body_preview = body if body else "No body received"
    if len(body_preview) > 1500:
        body_preview = body_preview[:1500] + "\n\n... body truncated ..."

    console.print(
        Panel(
            body_preview,
            title="Response Body",
            border_style="magenta",
            expand=False,
        )
    )


def main():
    url = None
    cookie = None
    max_requests = 10
    request_count = 0
    url, parsed_url, port = get_user_input(url)

    while True:
        request = build_request(parsed_url, cookie)
        response = connect_send_receive_data(parsed_url, request, port)
        cleaned_response = clean_response(response)
        checked_response = check_response(cleaned_response)

        if checked_response.get("cookie"):
            cookie = checked_response.get("cookie")

        if checked_response.get("redirect") is True:
            request_count += 1
            print(f"Request Happened ({request_count}) Times.")

            if request_count > max_requests:
                print("Too Many Redirect Requests!")
                break

            if checked_response.get("full_url"):
                url = checked_response.get("full_url")
            else:
                base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
                url = urljoin(base_url, checked_response.get("path"))

            url, parsed_url, port = get_user_input(url)
            continue

        if checked_response.get("status_code") == 200:
            show_response(checked_response, url, request_count, cookie)
        else:
            print("Request Finished! but the status is not 200")

        break


if __name__ == "__main__":
    main()
