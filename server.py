import socket
import threading

clients = []
client_lock = threading.Lock()


def broadcast(message, sender_socket=None):
    with client_lock:
        for client in clients:
            if client != sender_socket:
                try:
                    client.send(message.encode("utf-8"))

                except:
                    client.close()
                    clients.remove(client)


def handle_client(client_socket, client_addr):
    print(f"Client {client_addr} connected")

    client_socket.send("Welcome \n".encode("utf-8"))

    broadcast(f"Client {client_addr} joined the chat\n", client_socket)

    try:
        while True:
            data = client_socket.recv(1024)

            if not data:
                break

            message = data.decode("utf-8")
            print(f"{client_addr}: {message}")

            broadcast(f"{client_addr}: {message}", client_socket)

    except:
        pass

    with client_lock:
        if client_socket in clients:
            clients.remove(client_socket)

    client_socket.close()

    print(f"Client {client_addr} disconnected")

    broadcast(f"Client {client_addr} left chat\n")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("127.0.0.1", 5000))
    server.listen()

    print("Server is running...")

    while True:
        client_socket, client_addr = server.accept()

        with client_lock:
            clients.append(client_socket)

        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_addr),
            daemon=True
        )
        thread.start()


if __name__ == "__main__":
    start_server()