import socket
import select

NTP_SERVER = "task.miminet.ru"
PORT = 8011
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
data = b""

try:
    client.connect((NTP_SERVER, PORT))

    storage = {}
    while len(storage) < 7:
        client.send(data)

        rdy = select.select([client], [], [client], 0.9)
        if not rdy[0]:
            raise RuntimeError("socket recv broken")

        data = client.recv(1024)
        storage[len(data)] = data

    last, *parts = sorted(storage)
    right_png = b""
    for part in parts:
        right_png += storage[part]
    right_png += storage[last]

    with open("udp.png", "wb") as f:
        f.write(right_png)

except Exception as e:
    print("Socket error: " + str(e))
