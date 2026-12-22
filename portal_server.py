import http.server
import socketserver
import os
import webbrowser

PORT = 8000
DIRECTORY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portal")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

if __name__ == "__main__":
    print(f"Starting Fraud Detection Ecosystem Portal on http://127.0.0.1:{PORT} ...")
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Portal running at: http://127.0.0.1:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down portal server.")
