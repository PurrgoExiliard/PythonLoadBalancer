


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


def PEB_Round_Robin():
    global connections
