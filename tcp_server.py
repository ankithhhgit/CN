# Program 2 (server): TCP file transfer
# Receives a file name from the client and sends back the file contents.
# Run this first, from the folder that contains the file.

import socket, os

s = socket.socket()
s.bind(("localhost", 5000))
s.listen(1)
print("TCP server waiting...")
conn, addr = s.accept()

name = conn.recv(1024).decode()
if os.path.exists(name):
    conn.send(open(name).read().encode())
else:
    conn.send(b"File not found")
conn.close()
s.close()
