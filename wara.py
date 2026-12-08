from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import webbrowser
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8000


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)


if __name__ == "__main__":
    url = f"http://{HOST}:{PORT}/wara.html"
    webbrowser.open(url)
    print(f"Opening {url}")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
