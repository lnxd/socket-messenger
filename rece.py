from socket import *
from crypt import en as encrypt
from crypt import de as decrypt

host = 'localhost'
port = 50885
address = (host, port)
buffer_size = 1024

server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(address)
server_socket.listen(5)

display="""
 ______   _____  _______      _____  _______
 |_____] |     |    |    ___ |     | |______
 |_____] |_____|    |        |_____| ______|
                                            
virtual server, ver1.0
"""
def display_temp():
    from os import system as cmd
    cmd("cls")
    print display


#while True:
display_temp()
print 'Waiting for connection...'
client_socket, client_address = server_socket.accept()
display_temp()
print 'Client:', client_address

while True:
    data = client_socket.recv(buffer_size)
    print "Decrypting: ", data
    data = decrypt(data)
    if not data:
        break
    display_temp()
    print 'Client:', client_address
    client_socket.send(encrypt('%s %s \n' % ('Sent: ', data)))
    print "Recieved: VS:", data, "\n"

client_socket.close()

server_socket.close()
