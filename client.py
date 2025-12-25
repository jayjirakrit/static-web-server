import logging

from socket import *
from const import PORT, SERVER_ADDRESS

_logger = logging.getLogger(__name__)

input_message = input("Enter the message to send to the server: ") 

client_socket = socket(AF_INET, SOCK_STREAM) # create a TCP socket
server_address = (SERVER_ADDRESS, PORT)
client_socket.connect(server_address)
client_socket.send(input_message.encode()) # send as bytes or we could encode a string
response = client_socket.recv(1024) # buffer size is 1024 bytes
print("Response:", response.decode())

client_socket.close()
