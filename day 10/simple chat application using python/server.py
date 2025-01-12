import socket
import threading

# List to keep track of all connected clients
clients = []
usernames = {}

# Broadcasting function to send message to all clients
def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            try:
                client.send(message)
            except:
                # Handle client disconnection
                clients.remove(client)

# Handling client messages
def handle_client(client_socket):
    while True:
        try:
            message = client_socket.recv(1024)
            if message:
                broadcast(message, client_socket)
        except:
            # Handle client disconnection
            clients.remove(client_socket)
            client_socket.close()
            break

# Server setup
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 12345))  # Bind to localhost on port 12345
    server_socket.listen(5)
    print("Server started. Waiting for clients...")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"New connection from {client_address}")
        clients.append(client_socket)

        # Ask for the username
        client_socket.send("Enter your username: ".encode())
        username = client_socket.recv(1024).decode()
        usernames[client_socket] = username

        print(f"{username} has connected.")
        broadcast(f"{username} has joined the chat!".encode(), client_socket)

        # Handle incoming messages from this client
        thread = threading.Thread(target=handle_client, args=(client_socket,))
        thread.start()

# Run the server
if __name__ == "__main__":
    start_server()
