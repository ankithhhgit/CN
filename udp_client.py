# Program 3 (client): UDP file transfer
# Sends a file name to the server and prints the contents it sends back.

import socket

c = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
c.sendto(input("File name: ").encode(), ("localhost", 5000))
print(c.recvfrom(4096)[0].decode())
c.close()
