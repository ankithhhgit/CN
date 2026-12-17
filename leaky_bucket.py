# Program 1: Congestion control using the Leaky Bucket algorithm
# Packets enter a bucket of fixed size and leave at a constant rate.
# If the bucket overflows, the extra packets are dropped.

bucket_size = int(input("Bucket size: "))
rate = int(input("Output rate: "))
seconds = int(input("Seconds: "))
incoming = [int(input(f"Packet size at sec {i+1}: ")) for i in range(seconds)]

in_bucket = 0
sec = 0
print("Sec\tReceived\tSent\tLeft\tDropped")

while sec < seconds or in_bucket > 0:
    received = incoming[sec] if sec < seconds else 0   # 0 after input ends
    in_bucket += received                              # packet enters

    dropped = 0
    if in_bucket > bucket_size:                        # overflow
        dropped = in_bucket - bucket_size
        in_bucket = bucket_size

    sent = min(in_bucket, rate)                        # constant output
    in_bucket -= sent

    sec += 1
    print(sec, received, sent, in_bucket, dropped, sep="\t")
