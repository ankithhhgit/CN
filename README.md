# Computer Networks Lab - Cycle 2 (Python)

| # | Program | Files |
|---|---|---|
| 1 | Leaky bucket congestion control | `leaky_bucket.py` |
| 2 | TCP client-server file transfer | `tcp_server.py`, `tcp_client.py` |
| 3 | UDP client-server file transfer | `udp_server.py`, `udp_client.py` |
| 4 | CRC-CCITT (16-bit) error detection | `crc.py` |

## How to run

**Leaky bucket / CRC**

    python leaky_bucket.py
    python crc.py

**TCP / UDP file transfer** (run the server first, in the folder that has the file, e.g. `test.txt`)

    # terminal 1
    python tcp_server.py
    # terminal 2
    python tcp_client.py      # then type: test.txt

Use `udp_server.py` and `udp_client.py` the same way.
