from http.server import BaseHTTPRequestHandler, HTTPServer
from pprint import pprint
from urllib.parse import parse_qs
import json
import functools
import load_balancer.__init__ as peb

def main():
    class PBE_Request_Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            params = json.loads(post_data.decode("utf-8"))

            print("PATH:", self.path)
            print("HEADERS:")
            print(self.headers)
            print("BODY:", post_data)
            print("BODY DECODED:", post_data.decode("utf-8"))
            print("PARAMS:", params)
            print("PARAMS TYPE:", type(params))

            server_id = params.get(peb.PEB_DEFAULT_SERVER_VARIABLE_NAME, [None])
            server_name = peb.PEB_Servers.get(server_id, {}).get("name", "Unknown Server")
            print(f"Server Name: {server_name}")
            print(f"Server ID: {server_id}")
            # server_id = params.get("server_id", [None])
            result = f"Hello, {server_name}!"
            response = functools.partial(json.dumps, {"result": result})
            response = response().encode("utf-8")
            print(f"Request received for server_id: {server_id}, responding with: {result}")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()


            self.wfile.write(response)

    server_forever = HTTPServer(("localhost", 8000), PBE_Request_Handler)
    server_forever.serve_forever()

if __name__=="__main__":
    main()
