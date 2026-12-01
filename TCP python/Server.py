from socket import *

ServerPort = 12000
#需要初始化操作系统指定ipv4并且使用TCP传输协议
ServerSocket = socket(AF_INET,SOCK_STREAM)

#让Socket监听12000端口
ServerSocket.bind(('',ServerPort))
ServerSocket.listen(1)

print('Server is waitting for connection')
while True:
    # 当TCP三次握手结束后，会返回一个Socket，我更喜欢叫他tunnel。因为后续所有交流都会使用这个tunnel传输信息
    ConnectionSocket, addr = ServerSocket.accept()
    try:
        while True:
            Message = ConnectionSocket.recv(1024)
            if not Message:
                break
            Message = Message.decode().upper()
            ConnectionSocket.sendall(Message.encode())
    except OSError as e:
        print(f"OS error: {e}")

    finally:
        ConnectionSocket.close()
