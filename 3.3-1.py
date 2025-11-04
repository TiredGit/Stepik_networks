import socket
import select

NTP_SERVER = "task.miminet.ru"
PORT = 8010

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

data = '\x1b' + 47 * '\0'

try:
    client.connect((NTP_SERVER, PORT))
    client.send(data.encode('utf-8'))

    rdy = select.select([client], [], [client], 0.9)

    if not rdy[0]:
        raise RuntimeError("socket recv broken")

    data = client.recv(1024)
    print(data.decode('utf-8'))
except Exception as e:
    print("Socket error: " + str(e))
