from socket import *
from time import sleep
from os import system as cmd
from crypt import en as encrypt
from crypt import de as decrypt

host = 'localhost'
port = 50885
address = (host, port)
buffer_size = 1024

client_socket = socket(AF_INET, SOCK_STREAM)

display="""
 ______   _____  _______      _____  _______
 |_____] |     |    |    ___ |     | |______
 |_____] |_____|    |        |_____| ______|
                                            
ver1.0
"""
def display_temp():
    from os import system as cmd
    cmd("cls")
    print display


def connect_(address):
    while True:
        try:
            client_socket.connect(address)
            display_temp()
            print "Server: ", address
            break
        except:
            cmd("start c:/python27/python rece.py")
            print "Could not connect to bot-os..."
            sleep(1)
    start_send()

def start_send():
    while True:
        data = raw_input('> ')
        if not data==(""):
            client_socket.send(encrypt(data))
            data = client_socket.recv(buffer_size)
            display_temp()
            print "Server: ", address
            print decrypt(data), '\n'
        else:
            pass

def __init__():
    display_temp()
    while True:
        connect_(address)

__init__()

client_socket.close()
