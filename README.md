#  Port Status Checker

A beginner-friendly Python tool that tells you whether a TCP port is **Open** or **Closed**.
Built as Task 2 of my VirtualWorks Cyber Security internship.

## ⚠️ Permission first

Only use this tool on computers you own or have permission to test.
I only tested it on my own PC (`127.0.0.1`) and on `scanme.nmap.org`,
which the Nmap project allows for light practice scans.
Scanning other systems without permission can count as an attack and can
break laws like India's IT Act, 2000.

## ✨ Features

- Check one port (`8000`) or a range (`20-25`), up to 100 ports at once
- 1-second timeout so it never hangs
- Clear error messages for a wrong host name or bad port input
- Uses only Python's built-in `socket` module (nothing to install)

##  How to run

```
python port_checker.py
```

Then type a host (`127.0.0.1` or `scanme.nmap.org`) and a port or range.

##  How it works

The script opens a TCP connection with `connect_ex`.
If it returns `0`, someone is listening, so the port is **Open**.
Any other result means **Closed**.

## Sample output

Server running (`python -m http.server 8000` in another terminal):
```
Host (127.0.0.1 or scanme.nmap.org): 127.0.0.1
Port or range (e.g. 8000 or 20-25): 8000
127.0.0.1:8000 Open
```

After stopping the server (Ctrl+C):
```
127.0.0.1:8000 Closed
```

Wrong host name:
```
Host (127.0.0.1 or scanme.nmap.org): this-host-does-not-exist.example
Port or range (e.g. 8000 or 20-25): 80
Cannot resolve host 'this-host-does-not-exist.example'. Check the spelling.
```

Bad port input:
```
Port or range (e.g. 8000 or 20-25): 70000
Invalid port: port must be 1-65535
```

##  Common ports

- **22 (SSH):** encrypted remote login, mostly used to manage servers
- **80 (HTTP):** normal websites, no encryption
- **443 (HTTPS):** websites protected with TLS encryption

# Author
Afrin Herehal