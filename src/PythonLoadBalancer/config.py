PEB_Servers =  {
    "7503989a-d5ba-4739-a46e-2e0ed3396a84" : {
        "selected_algo" : "least_connections",
        "name" : "Server 1",
        "last_ip_id" : 0,
        "ips": [
            {
                "ip": "127.0.0.3",
                "ports": [8000, 8001, 8002, 8003],
                "connection_count": 5,
                "session_ids": {}
            },
            {
                "ip": "127.0.0.5",
                "ports": [8000, 8001, 8002, 8003],
                "connection_count": 1,
                "session_ids": {}
            },
            {
                "ip": "127.0.0.6",
                "ports": [8000, 8001, 8002, 8003],
                "connection_count": 3,
                "session_ids": {}
            },
            {
                "ip": "127.0.0.7",
                "ports": [8000, 8001, 8002, 8003],
                "connection_count": 0,
                "session_ids": {}
            },
            ],
    },    
    "07acb085-9e2d-4471-a0ab-d23f1305a15e" : {
        "selected_algo" : "round_robin",
        "name" : "Server 2",
        "last_ip_id" : 0,
        "ips": [
            {
                "ip": "127.0.0.2",
                "ports": [8004, 8005, 8006, 8007],
                "connection_count": 0,
                "session_ids": {}
            },
            {
                "ip": "127.0.0.4",
                "ports": [8004, 8005, 8006, 8007],
                "connection_count": 0,
                "session_ids": {}
            },

        ]
    }       
}



PEB_BALANCER_IP = "127.0.0.1"
PEB_DEFAULT_SERVER_VARIABLE_NAME = "PEB_FROM_SERVER_UID"

# 7503989a-d5ba-4739-a46e-2e0ed3396a84
# 07acb085-9e2d-4471-a0ab-d23f1305a15e
