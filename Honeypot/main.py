import socket
from logger import (
    log_connection,
    log_username,
    log_password
)
from fakeshell import execute_command, get_prompt
from database import init_db
from database import (
    init_db,
    save_credentials,
    save_command
)

HOST = "0.0.0.0"
PORT = 2222

init_db()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print(f"[*] Honeypot listening on {PORT}")

def receive_password(client):
    data = b""

    while True:
        char = client.recv(1)

        if not char:
            break

        if char == b"\r":
            client.recv(1)
            client.send(b"\r\n")
            break

        data += char

    return data.decode(errors="ignore")

def receive_line(client):
    data = b""

    while True:
        char = client.recv(1)

        if not char:
            break

        # Enter в Telnet
        if char == b"\r":
            client.recv(1)  # съедаем \n
            break

        data += char

    return data.decode(errors="ignore")

while True:
    client, address = server.accept()

    print(f"[+] Connection from {address}")
    log_connection(address[0])

    client.send(b"Fake SSH Server\r\n")
    client.send(b"login: ")

    username = receive_line(client)

    print(f"[+] Username entered: {username}")

    log_username(address[0], username)

    client.send(b"password: ")

    password = receive_password(client)

    print(f"[+] Password entered: {password}")

    log_password(address[0], password)

    save_credentials(
        address[0],
        username,
        password
    )
    
    client.send(
    b"\r\nLast login: Tue May 24 10:15:01 2026\r\n"
    )

    while True:
         
        prompt = get_prompt()

        client.send(prompt.encode())

        command = receive_line(client)

        print(f"[CMD] {command}")

        if command == "exit":
            client.send(b"logout\r\n")
            break
        
        result = execute_command(command)

        client.send(
        f"\r\n{result}\r\n".encode()
        )

    save_command(
        address[0],
        command
    )

    result = execute_command(command)

    client.send(
        f"\r\n{result}\r\n".encode()
    )


    