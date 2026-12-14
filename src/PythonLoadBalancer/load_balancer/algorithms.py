import json
from config import PEB_Servers

def PEB_Round_Robin(server_id: str):
    print(f"Round Robin selected for server_id: {server_id}")
    global PEB_Servers
    last_id = PEB_Servers[server_id]["last_ip_id"]
    if last_id >= len(PEB_Servers[server_id]["ips"]) - 1:
        last_id = 0
    else:
        last_id += 1
    PEB_Servers[server_id]["last_ip_id"] = last_id
    print(f"Selected IP index for server_id {server_id}: {last_id}")
    return PEB_Servers[server_id]["ips"][last_id]


def PEB_Least_Connections(server_id: str):
    global PEB_Servers
    connections = []
    for i in  range(len(PEB_Servers)):
        server_id = list(PEB_Servers.keys())[i]
        server = PEB_Servers[server_id]
        selected_ip_id = 0
        for i in range(len(server["ips"])):
            ip = server["ips"][i]
            connections.append({"id" : int(i),"ip" : ip["ip"],"count" : ip["connection_count"]})
        for id, count in enumerate(connections):
            if count["count"] < connections[selected_ip_id]["count"]:
                selected_ip_id = id
    print(f"Least Connections selected for server_id: {server_id}")
    print(f"Selected IP index for server_id {server_id}: {selected_ip_id}")
    return PEB_Servers[server_id]["ips"][selected_ip_id]

    
def PEB_Sticky_Session(server_id: str, session_id: str):
    global PEB_Servers
    server = PEB_Servers[server_id]
    for ip in server["ips"]:
        if session_id in ip["session_ids"]:
            return ip

    server_ip_dataset = PEB_Least_Connections(server_id)
    print(f"Sticky Session selected for server_id: {server_id}")
    print(f"Selected IP index for server_id {server_id}: {server_ip_dataset['ip']}")
    PEB_Servers[server_id]["ips"][server_ip_dataset["ip"]]["session_ids"][session_id].append(session_id)
    return PEB_Servers[server_id]["ips"][server_ip_dataset]

