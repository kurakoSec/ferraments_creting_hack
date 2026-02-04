import socket

host = "quasarflow.dev"

for port in range(1, 10000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.1) 
    result = sock.connect_ex((host, port))
    if result == 0:
        print(f"Port {port} is open")

    sock.close()