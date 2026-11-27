import time
import os

PRNG = "prng-service.txt"
DELAY = 1
last = os.path.getmtime(PRNG)

# Linear Congruential Generator.
# For Pseudo Random Number Generation
# https://stackoverflow.com/questions/19140589/linear-congruential-generator-in-python
class LCG:
    def __init__(self, seed):
        self.state = seed
        self.a = 1664525
        self.c = 1013904223
        self.m = 2**32

    def next(self):
        self.state = (self.a * self.state + self.c) % self.m
        return self.state

lcg = LCG(int(time.time()))  # Seed once with the current time

#Generates PRNG and writes to "prng-service.txt"
def generateNumber():
    number = lcg.next()

    print(f"{PRNG} has changed! Generated number: {number}")

    with open(PRNG, "w") as f:
            f.write(str(number))

#Common change check function
def check_file():
    global last
    current = os.path.getmtime(PRNG)

    if current != last:
        last = current
        with open(PRNG) as f:
             # Must match "run" to generate a new number
            if f.read().strip() == "run":
                time.sleep(DELAY)
                generateNumber()


# Main loop, always listening for "run" command from main.py
def main():
    print("PRNG Service running!")

    while True:
        check_file() # Check file every second
        time.sleep(1)
       
if __name__ == "__main__":
    main()
