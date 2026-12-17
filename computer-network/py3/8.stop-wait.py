# Title: Stop & Wait Protocol Simulation (Python 3)
import random
import time

def sender(frames):
    print("Stop & Wait protocol simulation")
    i = 0
    while i < len(frames):
        frame = frames[i]
        print("\nSender: Sending frame {}".format(frame))
        time.sleep(2)
        ack = random.choice([True, False])
        if ack:
            print("Receiver: Frame {} received successfully".format(frame))
            print("Sender: Ack {} received. Sending next frame.".format(frame))
            i += 1
        else:
            print("Receiver: Frame {} lost or Ack not received".format(frame))
            print("Sender: Timeout! Resending frame {}".format(frame))

def main():
    frames = [0, 1, 2, 3, 4]
    sender(frames)

main()

# Output:
# Stop & Wait protocol simulation
#
# Sender: Sending frame 0
# Receiver: Frame 0 lost or Ack not received
# Sender: Timeout! Resending frame 0
#
# Sender: Sending frame 0
# Receiver: Frame 0 lost or Ack not received
# Sender: Timeout! Resending frame 0
#
# Sender: Sending frame 0
# Receiver: Frame 0 received successfully
# Sender: Ack 0 received. Sending next frame.
#
# Sender: Sending frame 1
# Receiver: Frame 1 received successfully
# Sender: Ack 1 received. Sending next frame.
#
# Sender: Sending frame 2
# Receiver: Frame 2 lost or Ack not received
# Sender: Timeout! Resending frame 2
#
# Sender: Sending frame 2
# Receiver: Frame 2 received successfully
# Sender: Ack 2 received. Sending next frame.
#
# Sender: Sending frame 3
# Receiver: Frame 3 received successfully
# Sender: Ack 3 received. Sending next frame.
#
# Sender: Sending frame 4
# Receiver: Frame 4 received successfully
# Sender: Ack 4 received. Sending next frame.