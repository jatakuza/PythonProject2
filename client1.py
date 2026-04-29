import socket
import threading


def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Server disabled")
                break

            print(data.decode("utf-8"))
        except:
            print("Connection lost")
            break


def send_messages(sock):
    while True:
        try:
            message = input("Enter message: ")

            if message.strip():
                sock.send(message.encode("utf-8"))
        except:
            break


def start_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        sock.connect(("127.0.0.1", 5000))
    except:
        print("Cant connect")
        return

    threading.Thread(target=receive_messages, args=(sock,), daemon=True).start()

    send_messages(sock)

    sock.close()


if __name__ == "__main__":
    start_client()