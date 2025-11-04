import socket
import select

HOST = "task.miminet.ru"
PORT = 8010

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(5)

try:
    s.connect((HOST, PORT))

    rdy = select.select([s], [], [], 2)
    if not rdy[0]:
        raise RuntimeError("no response")

    image_data = b''
    while True:
        data = s.recv(4096)
        image_data += data
        if len(data) < 4096:
            break

    if not image_data:
        raise RuntimeError("socket connection broken")

    image_data = image_data[::-1]
    print(image_data)

    with open('new_image.png', 'wb') as f:
        f.write(image_data)

except Exception as e:
    print("Socket error: " + str(e))
