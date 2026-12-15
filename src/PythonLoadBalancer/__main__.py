from http.server import BaseHTTPRequestHandler, HTTPServer

import pprint
from urllib.parse import parse_qs
import json
import functools
import load_balancer.__init__ as peb

#GIT reset name

def HandleSelectedAlgorithm(server_id: str, session_id: str | None = None):
    """Handles the selected algorithm for load balancing.

    :param server_id: The ID of the server.
    :type server_id: str
    :param session_id: The ID of the session (optional).
    :type session_id: str, optional
    :return: The selected IP and port based on the algorithm.
    :return type: tuple[str, int] | None"""
    
    selected_algo = peb.PEB_Servers_Runtime[server_id]["selected_algo"]
    
    match selected_algo:
        case "round_robin":
            print(f"Round Robin selected for server_id: {server_id}")
            return peb.PEB_Round_Robin(server_id, peb.PEB_Servers_Runtime)
        case "least_connections":
            print(f"Least Connections selected for server_id: {server_id}")
            return peb.PEB_Least_Connections(server_id, peb.PEB_Servers_Runtime)
        case "sticky_session":
            if session_id is None:
                raise ValueError("Session ID must be provided for sticky session.")
            print(f"Sticky Session selected for server_id: {server_id}")
            return peb.PEB_Sticky_Session(server_id, peb.PEB_Servers_Runtime, session_id)
        case _:
            raise ValueError(f"Unknown algorithm: {selected_algo}")

def main():
    class PBE_Request_Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            params = json.loads(post_data.decode("utf-8"))

            print("PATH:", self.path)
            
            pprint.pprint(f"BODY: {post_data}")
            pprint.pprint(f"PARAMS: {params}")

            server_id = params.get(peb.PEB_DEFAULT_SERVER_VARIABLE_NAME, [None])
            server_name = peb.PEB_Servers_Runtime.get(server_id, {}).get("name", "Unknown Server")
            pprint.pprint(f"Server Name: {server_name}")
            pprint.pprint(f"Server ID: {server_id}")
            # server_id = params.get("server_id", [None])
            
            result = f"Hello, {server_name}!"
            session_id = self.headers.get("Cookie", None)
            if session_id:
                session_id = parse_qs(session_id).get("session_id", [None])[0]
                pprint.pprint(f"Session ID from Cookie: {session_id}")
            else:
                pprint.pprint("No Session ID found in Cookie.")
            dataset = HandleSelectedAlgorithm(server_id, session_id)
            pprint.pprint(f"Selected dataset for server_id {server_id}: {dataset}")
            # response = functools.partial(json.dumps, {"result": result})
            response = peb.PEB_Connect_to_Server(dataset["ip"], dataset["ports"][0], get="test")
            response_code = 200 if response is not None else 500
            if response is None:
                response = json.dumps({"error": "Failed to connect to the server.", "server_id": server_id, "server_name": server_name, "selected_IP": dataset})
            pprint.pprint(f"Request received for server_id: {server_id}, responding with: {result}")
            self.send_response(response_code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()


            self.wfile.write(response.capitalize().encode("utf-8"))

    server_forever = HTTPServer(("localhost", 8000), PBE_Request_Handler)
    server_forever.serve_forever()

if __name__=="__main__":
    main()
