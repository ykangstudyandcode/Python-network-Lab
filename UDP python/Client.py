from socket import *

# Set the destination IP address and port so the client can find the host and service.
ServerIP = '127.0.0.1'
ServerPort = 12000
# Ask the operating system to create an IPv4 UDP socket.
socket = socket(AF_INET,SOCK_DGRAM)

massage = input('Please type your message here :')
EncodeMessage = massage.encode()

socket.sendto(EncodeMessage,(ServerIP,ServerPort))
ServerMessage,addr=socket.recvfrom(2048)

print(ServerMessage.decode())

socket.close()
