import socket
HOST="127.0.0.1"
PORT=5060

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print("სერვერი ელოდება კლიენტს...")

    with server_socket.accept()[0] as conn:
        data=conn.recv(1024)
        message=data.decode("utf-8")
        print(f"მივიღეთ: {message}")

        response=message.upper().encode("utf-8")
        conn.sendall(response)

print("სერვერი დასრულდა")