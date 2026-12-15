"""Port status checker (skeleton). Complete the TODOs.
Use ONLY on 127.0.0.1 or scanme.nmap.org (see permission_and_ethics.md).
"""
import socket

MAX_PORTS = 100


def parse_ports(text):
    """'8000' -> [8000]; '20-25' -> [20, 21, 22, 23, 24, 25]. Raises ValueError with a clear message."""
    text = text.strip()
    try:
        if "-" in text:
            start, end = (int(x) for x in text.split("-", 1))
        else:
            start = end = int(text)
    except ValueError:
        raise ValueError("port must be a number from 1-65535, e.g. 8000 or 20-25")
    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        raise ValueError("port must be 1-65535")
    if start > end:
        raise ValueError("start port must not be bigger than end port")
    if end - start + 1 > MAX_PORTS:
        raise ValueError(f"too many ports (maximum is {MAX_PORTS})")
    return list(range(start, end + 1))


def check_port(host, port, timeout=1.0):
    """Return True if a TCP connection to (host, port) succeeds."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        return s.connect_ex((host, port)) == 0
    finally:
        s.close()


def main():
    host = input("Host (127.0.0.1 or scanme.nmap.org): ").strip()
    try:
        ports = parse_ports(input("Port or range (e.g. 8000 or 20-25): "))
    except ValueError as err:
        print("Invalid port:", err)
        return
    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Cannot resolve host '{host}'. Check the spelling.")
        return
    for port in ports:
        print(f"{host}:{port}", "Open" if check_port(host, port) else "Closed")


if __name__ == "__main__":
    main()
