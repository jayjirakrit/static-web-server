import threading
import logging

from socket import *
from utils import read_file
from const import BASE_DIR, CRFR, PORT

_logger = logging.getLogger(__name__)

server_socket = socket(AF_INET, SOCK_STREAM)  # create a TCP socket
server_socket.bind(('', PORT))  # bind to all interfaces on the specified port
server_socket.listen(5)  # listen for incoming connections
print("The server is ready to receive on port", PORT)

def handle_client(client):
    """
    Handle incoming client connection
    """
    try:
        message = client.recv(1024)  # receive up to 1024 bytes
        request = message.decode().splitlines()[0] if message.decode().splitlines() else ""
        path = request.split()[1] if request.split()[1] != "/" else "/index.html"
        file = read_file(f"{BASE_DIR}{path}")
        response = f"HTTP/1.1 200 OK{CRFR}{file}{CRFR}" if file else f"HTTP/1.1 404 Not Found{CRFR}File Not Found{CRFR}"
    except Exception as e:
        print(f"Error handling client: {e}")
        response = f"HTTP/1.1 500 Internal Server Error{CRFR}{str(e)}{CRFR}"

    client.send(response.encode())
    client.close()

while True:
    client_socket, address = server_socket.accept()  # accept a new connection
    client_thread = threading.Thread(target=handle_client, args=(client_socket,))
    client_thread.start()

server_socket.close()
