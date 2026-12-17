# Program 2 (client): TCP file transfer
# Sends a file name to the server and prints the contents it sends back.

import socket

c = socket.socket()
c.connect(("localhost", 5000))
c.send(input("File name: ").encode())
print(c.recv(4096).decode())
c.close()
