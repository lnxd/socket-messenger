from socket import *
from time import sleep
from os import system as cmd
from crypt import en as encrypt
from crypt import de as decrypt
global session_id, instance

host = 'localhost'
port = 50885
address = (host, port)
buffer_size = 1024

client_socket = socket(AF_INET, SOCK_STREAM)

display="""
 ______   _____  _______      _____  _______
 |_____] |     |    |    ___ |     | |______
 |_____] |_____|    |        |_____| ______|
                                            
remote, ver1.0
"""
def display_temp():
    cmd("clear")
    print display


def connect_(address):
    global session_id, instance
    while True:
        try:
            client_socket.connect(address)
            display_temp()
            print "Server:   ", address
            try:
                instance = client_socket.recv(buffer_size)
                print "Instance: ", instance, "\n"
                #sleep(1)
                session_id = decrypt(client_socket.recv(buffer_size))
                print session_id
            except:
                print "Failed to retrieve instance name..."
            break
        except:
            print "Could not connect to bot-os..."
            sleep(1)
    start_send()

def start_send():
    while True:
        global instance
        data = raw_input('> ')
        if not data==(""):
            client_socket.send(encrypt(data))
            data = client_socket.recv(buffer_size)
            display_temp()
            print "Instance: ", instance
            print decrypt(data), '\n'
            sleep(3)
        else:
            pass

def __init__():
    display_temp()
    while True:
        connect_(address)

__init__()

client_socket.close()
