# Title: UDP Server (Python 3)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('localhost', 12345))
print("UDP Server listening on port 12345...")

data, addr = server_socket.recvfrom(1024)
print("Received from client:", data.decode())

server_socket.sendto("Hello from UDP Server!".encode(), addr)
server_socket.close()

# Output:
# UDP Server listening on port 12345...
# Received from client: Hello from UDP Client!