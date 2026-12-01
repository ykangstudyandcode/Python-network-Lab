from socket import *

ClientIP = '127.0.0.1'
ServerPort = 12000
#需要初始化操作系统使用IPv4和TCP传输协议
ClientSocket = socket(AF_INET,SOCK_STREAM)
#与服务器连接，TCP三次挥手发生在这
ClientSocket.connect((ClientIP,ServerPort))
while True:
    Message = input('Type the message here :\n')
    if Message == 'quit':
        ClientSocket.close()
        break
    ClientSocket.sendall(Message.encode())
    ServerMessage = ClientSocket.recv(2048).decode()
    print(f"Server return Message \n{ServerMessage}")
