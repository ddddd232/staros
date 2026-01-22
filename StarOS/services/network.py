import socket
import threading

def start_server(port=5000):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', port))
    server.listen(5)
    print(f"Network service listening on port {port}")

    def client_handler(conn, addr):
        print(f"Connection from {addr}")
        conn.send(b"Welcome to StarOS network shell!\n")
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.send(b"You said: " + data)
        conn.close()

    def accept_loop():
        while True:
            conn, addr = server.accept()
            threading.Thread(target=client_handler, args=(conn, addr), daemon=True).start()

    threading.Thread(target=accept_loop, daemon=True).start()
