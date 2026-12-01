from socket import *

#添加ip地址和端口，因为网路最少需要知道目标IP才能找到设备，知道端口才能保证使用该设备准备使用什么服务
ServerIP = '127.0.0.1'
ServerPort = 12000
#这行代码是为了让操作系统初始化一个socket，这里面会使用IPV4和UDP协议
socket = socket(AF_INET,SOCK_DGRAM)

massage = input('Please type your message here :')
EncodeMessage = massage.encode()

socket.sendto(EncodeMessage,(ServerIP,ServerPort))
ServerMessage,addr=socket.recvfrom(2048)

print(ServerMessage.decode())

socket.close()