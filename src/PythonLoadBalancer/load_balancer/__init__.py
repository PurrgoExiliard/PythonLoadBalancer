import socket
from config import PEB_Servers, PEB_BALANCER_IP, PEB_DEFAULT_SERVER_VARIABLE_NAME
PEB_Servers_Runtime = PEB_Servers
from load_balancer.connection import PEB_Connect_to_Server, IncrementConnections
from load_balancer.algorithms import PEB_Least_Connections, PEB_Sticky_Session, PEB_Round_Robin


if __name__ == "__main__":
    print("init")
    print(PEB_Servers)