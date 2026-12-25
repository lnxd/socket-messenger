# Socket Messenger

A learning exercise in Python 2: a client and a server that pass typed messages over a local TCP socket, made for BOT-OS, a bot project of mine at the time.

> The "encryption" in `crypt.py` turns the text into hex, reverses it, compresses it with bzip2 and reverses it again. There's no key, so anyone who knows the steps can read it. It was never secure and shouldn't be used for anything.

## Running it

It needs Python 2. The files here (`send.py` and `rece.py`) are the Windows copy, and `send.py` starts the server with `c:/python27/python` if it can't connect. The April 2012 Linux version (`remote.py` and `virtual_server.py`) is in the history.