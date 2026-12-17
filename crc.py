# Program 4: Error detection using CRC-CCITT (16-bit)
# Generator polynomial: x^16 + x^12 + x^5 + 1 = 10001000000100001

def divide(data, gen):
    """Modulo-2 (XOR) division. Returns the remainder (last len(gen)-1 bits)."""
    data = list(data)
    for i in range(len(data) - len(gen) + 1):
        if data[i] == '1':                       # divide only if leading bit is 1
            for j in range(len(gen)):
                data[i + j] = '0' if data[i + j] == gen[j] else '1'   # XOR
    return ''.join(data)[-(len(gen) - 1):]

gen = "10001000000100001"
msg = input("Message: ")
crc = divide(msg + "0" * 16, gen)                # append 16 zeros, divide
print("CRC:", crc)
print("Sent:", msg + crc)

rec = input("Received: ")
print("No error" if divide(rec, gen) == "0" * 16 else "Error")
