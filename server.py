import socket
import threading
import sys

clients = {}
server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
PORT = 2020
HOST = ''
LOCAL_HOST = "192.168.100.5"
def recieve_message(conn):
    try:
        client_name = conn.recv(1024).decode()
        print(f"{client_name} Joined the Chat Room!!!")
        clients[conn] = client_name
        while True:
            message = conn.recv(1024).decode()
            if not message:
                break
            text = f"{clients[conn]}: {message}"
            print(text)
            broadcast(text , conn)
    except:
        pass
    finally:
        text = f"{client_name} disconnected!!!"
        print(text)
        broadcast(text , conn)
        if conn in clients:
            del clients[conn]
        conn.close()

def broadcast(message , conn):
    try:
        for c in clients.keys():
            if c != conn:
                try:
                    c.send(message.encode())
                except:
                    print(f"Removing disconnected client: {clients[c]}")
                    del clients[c]
    except:
        print(f"Broadcast error: ")


def send_message(conn):
    message = ""
    try:
        while True :
            message = input("> ")
            if message.strip().lower() == "exit":
                conn.send("I'm gone, Bye Bye!!!".encode())
                conn.close()
                sys.exit()
                break
            else :
                message = "Admin: " + message
                for c in clients.keys():
                    try:
                        c.send(message.encode())
                    except:
                        pass
    except:
        pass


server.bind((LOCAL_HOST , PORT))
server.listen(1)
print("Listening...")
while True:
    conn , addr = server.accept()

    rec_thread = threading.Thread(target=recieve_message , args=(conn,))
    rec_thread.start()

    send_thread = threading.Thread(target=send_message , args=(conn,))
    send_thread.start()
