# Title: Multithreaded TCP Server (Python 3)
import socket
import threading

print_lock = threading.Lock()

def handle_client(client_socket, address):
    with print_lock:
        print("[+] New connection from {}".format(address))
    while True:
        try:
            data = client_socket.recv(1024).decode()
            if not data:
                break
            with print_lock:
                print("[{}] {}".format(address, data))
            client_socket.send("Message received: {}".format(data).encode())
        except Exception:
            break
    with print_lock:
        print("[-] Connection closed: {}".format(address))
    client_socket.close()

def start_server(host='127.0.0.1', port=5000):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(5)
    server.settimeout(0.5)
    with print_lock:
        print("[SERVER] Listening on {}:{}".format(host, port))
    try:
        while True:
            try:
                client_socket, addr = server.accept()
            except socket.timeout:
                continue
            client_socket.settimeout(None)
            client_thread = threading.Thread(target=handle_client, args=(client_socket, addr))
            client_thread.daemon = True
            client_thread.start()
            with print_lock:
                print("[ACTIVE CONNECTIONS] {}".format(threading.active_count() - 1))
    except KeyboardInterrupt:
        with print_lock:
            print("\n[SERVER] Shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()

# Output:
# [SERVER] Listening on 127.0.0.1:5000
# [+] New connection from ('127.0.0.1', 62620)
# [ACTIVE CONNECTIONS] 1
# [('127.0.0.1', 62620)] Hello Server
# [('127.0.0.1', 62620)] How are you?
# [-] Connection closed: ('127.0.0.1', 62620)