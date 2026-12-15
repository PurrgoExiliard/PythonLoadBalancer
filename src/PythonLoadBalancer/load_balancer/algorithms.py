import json
import pprint


def PEB_Round_Robin(server_id: str, PEB_Servers_Runtime: dict):
    
    print(f"Round Robin selected for server_id: {server_id}")
    last_id = PEB_Servers_Runtime[server_id]["last_ip_id"]
    if last_id >= len(PEB_Servers_Runtime[server_id]["ips"]) - 1:
        last_id = 0
    else:
        last_id += 1
    PEB_Servers_Runtime[server_id]["last_ip_id"] = last_id
    PEB_Servers_Runtime[server_id]["ips"][last_id]["connection_count"] += 1
    print(f"Selected IP index for server_id {server_id}: {last_id}")
    return PEB_Servers_Runtime[server_id]["ips"][last_id]


def PEB_Least_Connections(server_id: str, PEB_Servers_Runtime: dict):
    
    connections = []
    server = PEB_Servers_Runtime[server_id]
    pprint.pprint(f"Server {server_id}: {server}")
    selected_ip_id = 0
    for i in range(len(server["ips"])):
        pprint.pprint(f"Checking IP index {i} for server_id {server_id}: {server['ips'][i]['ip']} with connection count {server['ips'][i]['connection_count']}")
        ip = server["ips"][i]
        connections.append({"id" : int(i),"ip" : ip["ip"],"count" : ip["connection_count"]})
    for id, count in enumerate(connections):
        if count["count"] < connections[selected_ip_id]["count"]:
            selected_ip_id = id
        else:
            continue
    PEB_Servers_Runtime[server_id]["last_ip_id"] = selected_ip_id
    PEB_Servers_Runtime[server_id]["ips"][selected_ip_id]["connection_count"] += 1
    pprint.pprint(f"Least Connections selected for server_id: {server_id}")
    pprint.pprint(f"Selected IP index for server_id {server_id}: {selected_ip_id}")
    return PEB_Servers_Runtime[server_id]["ips"][selected_ip_id]

    
def PEB_Sticky_Session(server_id: str, PEB_Servers_Runtime: dict, session_id: str):
    
    server = PEB_Servers_Runtime[server_id]
    for ip in server["ips"]:
        if session_id in ip["session_ids"]:
            return ip

    server_ip_dataset = PEB_Least_Connections(server_id, PEB_Servers_Runtime)
    pprint.pprint(f"Sticky Session selected for server_id: {server_id}")
    pprint.pprint(f"Selected IP index for server_id {server_id}: {server_ip_dataset['ip']}")
    PEB_Servers_Runtime[server_id]["ips"][server_ip_dataset["ip"]]["session_ids"][session_id] = session_id
    PEB_Servers_Runtime[server_id]["ips"][server_ip_dataset["ip"]]["connection_count"] += 1
    PEB_Servers_Runtime[server_id]["last_ip_id"] = server_ip_dataset["ip"]
    return PEB_Servers_Runtime[server_id]["ips"][server_ip_dataset]

