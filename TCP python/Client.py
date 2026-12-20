from socket import *

ClientIP = '127.0.0.1'
ServerPort = 12000
# Ask the operating system to create an IPv4 TCP socket.
ClientSocket = socket(AF_INET,SOCK_STREAM)
# Connect to the server; the TCP three-way handshake occurs here.
ClientSocket.connect((ClientIP,ServerPort))
buffer = b''
while True:
    Message = input('Type the message here :\n')
    if Message == 'quit':
        ClientSocket.close()
        break
    ClientSocket.sendall(Message.encode()+b'\n')
    # Wait until the buffer contains a complete newline-delimited message.
    while b'\n' not in buffer:
        data = ClientSocket.recv(1024)
        # Append received data and wait for the message delimiter if needed.
        buffer += data

    index = buffer.find(b'\n')
    completmessage = buffer[:index]

    # Skip the current delimiter.
    buffer = buffer[index+1:]
    print('Server:'+completmessage.decode())
