import socket


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('localhost', 5000))
server_socket.listen()

while True:
    print('вошли в первый цикл')
    client_socket, addr = server_socket.accept()
    print('приняли запрос', addr)

    while True:
        print('вошли во второй цикл')
        request = client_socket.recv(5000)

        if not request:
            break
        else:
            response = 'HI\n'.encode()
            client_socket.send(response)

    print('вернулись на первый цикл')
    client_socket.close()















