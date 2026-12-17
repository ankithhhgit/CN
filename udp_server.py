# Program 3 (server): UDP file transfer
# Receives a file name from the client and sends back the file contents.
# Run this first, from the folder that contains the file.

import socket, os

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("localhost", 5000))
print("UDP server waiting...")

name, addr = s.recvfrom(1024)
name = name.decode()
if os.path.exists(name):
    s.sendto(open(name).read().encode(), addr)
else:
    s.sendto(b"File not found", addr)
s.close()
