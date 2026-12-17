# Title: TCP Server (Python 2)
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('localhost', 12345))
server_socket.listen(1)
print "TCP Server listening on port 12345..."

conn, addr = server_socket.accept()
print "Connection from", addr

data = conn.recv(1024)
print "Received from client:", data
conn.send("Hello from Server!")
conn.close()
server_socket.close()

# Output:
# TCP Server listening on port 12345...
# Connection from ('127.0.0.1', 62614)
# Received from client: Hello from TCP Client!