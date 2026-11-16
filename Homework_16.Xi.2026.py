#სერვერი
import socket
HOST = '127.0.0.1'
PORT = 5060
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print("სერვერი ელოდება კლიენტს...")

    conn, addr = server_socket.accept()
    with conn:
        data = conn.recv(1024)
        if data:
            received_text = data.decode('utf-8')
            print(f"მივიღეთ: {received_text}")

            response_text = received_text.upper()
            conn.sendall(response_text.encode('utf-8'))

print("სერვერი დასრულდა")

#კლიენტი
import socket
HOST = '127.0.0.1'
PORT = 5060
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))

    message = "hello socket"
    client_socket.sendall(message.encode('utf-8'))

    data = client_socket.recv(1024)
    response = data.decode('utf-8')
    print(f"პასუხი: {response}")

    #სერვერი ელოდება კლიენტსო მიწერდა კაი ხანი.