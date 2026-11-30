import socket
HOST="127.0.0.1"
PORT=5060

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    client_socket.sendall("hello socket".encode("utf-8"))

    response_data=client_socket.recv(1024)
    print(f"პასუხი: {response_data.decode('utf-8')}")