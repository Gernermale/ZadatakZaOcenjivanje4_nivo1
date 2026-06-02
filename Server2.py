import socket
import hashlib

HOST = "127.0.0.1"
PORT = 1000

def Hashing(filename):
    txt = hashlib.sha256()

    with open(filename, "rb") as f:
        while chunk := f.read(4096):
            txt.update(chunk)

    return txt.hexdigest()

my_hash = Hashing("data2")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)

    conn, addr = s.accept()

    with conn:
        received_hash = conn.recv(1024).decode()
        conn.sendall(my_hash.encode())