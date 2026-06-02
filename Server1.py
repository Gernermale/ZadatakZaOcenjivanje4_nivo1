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

my_hash = Hashing("data1")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    #Server1 sluzi kao klijent ovde, posto on slusa vrednost od server 2


    #Moze se promeni vrednost u data1 ili data2 i moze tako da se proveri
    #da li su identicni ili ne, poprilicno jednostavan sistem

    s.sendall(my_hash.encode())
    other_hash = s.recv(1024).decode()

if my_hash == other_hash:
    print("Fajlovi su isti")
else:
    print("Fajlovi nisu identični")