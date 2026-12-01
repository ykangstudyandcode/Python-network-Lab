from socket import *

ServerPort = 12000
#服务器也需要初始化让操作系统知道你将要使用什么传输协议和ip地址
ServerSocket = socket(AF_INET,SOCK_DGRAM)
#这个是将端口12000分配给这个Socket
try:
    ServerSocket.bind(('',ServerPort))
except OSError:
    print(f"端口号{ServerPort}已经被占用")
    ServerSocket.close()
    exit(1)

print('服务器已经准备好了')

while True:
    try:
        #接收客户端的讯息
        Message,addr = ServerSocket.recvfrom(2048)

        DecodeMessage = Message.decode().upper()
        EncodeMessage = DecodeMessage.encode()
        ServerSocket.sendto(EncodeMessage,addr)
    except OSError:
        ServerSocket.close()



