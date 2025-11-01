import socket
import threading
import time
import sys
HOST = "192.168.100.5"
PORT = 2020
name = input("Enter your nickname : ")
client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
client.connect((HOST , PORT))

def send_message():
    client.send(name.encode())
    print(f"{name} Joined the Chat Room!!!")
    message = ""
    try:
        while True :
            message = input("> ")
            if message.strip().lower() == "exit":
                print("disconnecting in...")
                print("3")
                time.sleep(1)
                print("2")
                time.sleep(1)
                print("1")
                time.sleep(1)
                print("disconnected Successfully!!!")
                client.close()
                break
            client.sendall(message.encode())
    except:
        pass


def rec_message():
    try:
        while True:
            message = client.recv(1024).decode()
            if not message:
                return
            sys.stdout.write("\r" + " " * 80 + "\r")
            print(message)
            sys.stdout.write("> ")
            sys.stdout.flush()
    except:
        pass


rec_thread = threading.Thread(target=rec_message)
rec_thread.start()

send_thread = threading.Thread(target=send_message)
send_thread.start()