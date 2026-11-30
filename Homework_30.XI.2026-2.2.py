import socket
HOST="127.0.0.1"
PORT=5060
COMMANDS = [
    "add 3 4",
    "mul 2.5 4",
    "div 1 0",
    "pow 2 3",
    "add 1",
    "add a b",
    "quit",
]


def run_client() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_sock:
        client_sock.connect((HOST, PORT))

        for cmd in COMMANDS:
            client_sock.sendall(cmd.encode("utf-8"))
            response = client_sock.recv(1024).decode("utf-8")
            print(f"{cmd:<10} → {response}")


if __name__ == "__main__":
    run_client()