from socket import *

ServerPort = 12000
# Ask the operating system to create an IPv4 TCP socket.
ServerSocket = socket(AF_INET,SOCK_STREAM)

# Bind the socket to port 12000 and start listening for connections.
ServerSocket.bind(('',ServerPort))
ServerSocket.listen(1)


print('Server is waitting for connection')
while True:
    # After the TCP three-way handshake, accept() returns a socket used for all subsequent communication.
    ConnectionSocket, addr = ServerSocket.accept()
    # Create a buffer for assembling complete messages.
    buffer = b""
    try:
        while True:
            Message = ConnectionSocket.recv(1024)
            if not Message:
                    break
            buffer += Message
            while b'\n' in buffer:
                index = buffer.find(b'\n')
                completmessage = buffer[:index]
                buffer = buffer[index+1:]
                completmessage = completmessage.decode().upper()
                ConnectionSocket.sendall(completmessage.encode()+b'\n')

    except OSError as e:
        print(f"OS error: {e}")

    finally:
        ConnectionSocket.close()
