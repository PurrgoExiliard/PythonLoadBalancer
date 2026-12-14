import requests # pyright: ignore[reportMissingModuleSource]
# WHY IT HAD WARNING IT IS FUCKING INSTALED!!!
# REEEEEEEEEEEEEEEEEEEEEEE

connections = {
"<server_id>" : 
    {
        "last_ip" : 0,
        "ips" : [
            {
                "ip" : "<ip_address>",
                "ports" : ["<port_number>"],
                "connections" : 0,
                "user_ids" : {
                    "<user_id>" : "<ip_address>"
                }
            }
        ]
    }   
}


def PEB_Connect_to_Server(ip: str, port: int = 443, get : str = None) -> str | None:
    """Connects to a server and returns the response.

    :param ip: IP address of the server.
    :type ip: str
    :param port: Port number of the server.
    :type port: int
    :param get: Query parameter for the GET request.
    :type get: str, optional
    :return: Response from the server.
    :return type: str | None"""
    #AI generated comments
    prefix = "http"
    match port:
        case 443:
            prefix = "https"
        case 80:
            prefix = "http"
        case _:
            prefix = "http"
    
    url = f"{prefix}://{ip}:{port}/?={get}" if get else f"{prefix}://{ip}:{port}"
    
    try:
        response = requests.get(url)
        return response.text.encode("utf-8")
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to {url}: {e}")
        return None;


def IncrementConnections():
    """Increments the connection count."""