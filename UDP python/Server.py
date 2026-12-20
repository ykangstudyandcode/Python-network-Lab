from socket import *

ServerPort = 12000
# Ask the operating system to create an IPv4 UDP socket for the server.
ServerSocket = socket(AF_INET,SOCK_DGRAM)
# Bind port 12000 to this socket.
try:
    ServerSocket.bind(('',ServerPort))
except OSError:
    print(f"端口号{ServerPort}已经被占用")
    ServerSocket.close()
    exit(1)

print('服务器已经准备好了')

while True:
    try:
        # Receive a message from the client.
        Message,addr = ServerSocket.recvfrom(2048)

        DecodeMessage = Message.decode().upper()
        EncodeMessage = DecodeMessage.encode()
        ServerSocket.sendto(EncodeMessage,addr)
    except OSError:
        ServerSocket.close()



