
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs


import json

connections = {
    "<server_id>" : [
        {
            "ip" : "<ip_address>",
            "ports" : ["<port_number>"],
            "connections" : 0
            }
    ]
}


def PEB_Round_Robin(server_list: dict):
    return

class PBE_Request_Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers["Content-Length"])
        post_data = self.rfile.read(content_length)
        params = parse_qs(post_data.decode("utf-8"))

        server_id = params.get("server_id", [None])[0]
        result = f"Hello, {server_id}!"
        response = json.dumps({"result": result}).encode("utf-8")
        print(f"Request received for server_id: {server_id}, responding with: {result}")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()


        self.wfile.write(response)

server_forever = HTTPServer(("localhost", 8000), PBE_Request_Handler)
server_forever.serve_forever()