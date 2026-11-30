import socket
HOST="127.0.0.1"
PORT=5060


def calculate(command: str) -> str:
    parts = command.strip().split()
    if len(parts) != 3:
        return "შეცდომა: ფორმატია: ბრძანება რიცხვი რიცხვი"

    op, a_str, b_str = parts

    try:
        a = float(a_str)
        b = float(b_str)
    except ValueError:
        return "შეცდომა: არგუმენტები რიცხვები უნდა იყოს"

    if op == "add":
        result = a + b
    elif op == "sub":
        result = a - b
    elif op == "mul":
        result = a * b
    elif op == "div":
        if b == 0:
            return "შეცდომა: ნულზე გაყოფა"
        result = a / b
    else:
        return f"შეცდომა: უცნობი ბრძანება {op}"

    return f"{result:g}"


def run_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((HOST, PORT))
        server_sock.listen(1)
        print("სერვერი ელოდება კლიენტს...")

        conn, addr = server_sock.accept()
        with conn:
            print(f"დაკავშირდა კლიენტი: {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break

                command = data.decode("utf-8").strip()
                if not command:
                    continue

                if command == "quit":
                    conn.sendall("ნახვამდის".encode("utf-8"))
                    print("მივიღეთ: quit — სერვერი დასრულდა")
                    break

                response = calculate(command)
                conn.sendall(response.encode("utf-8"))


if __name__ == "__main__":
    run_server()