import os
import time

IMAGE = "image-service.txt"
FOLDER = "images"
DELAY = 1 # Seconds to wait before responding, so the number is visible in the text file

last = os.path.getmtime(IMAGE) # File modification time of the PRNG service file

def check_file():
    global last
    current = os.path.getmtime(IMAGE)

    if current != last:
        last = current
        with open(IMAGE) as f:
            number = f.read().strip() # Get number from PRNG
            
            if number.isdigit(): #Make sure it's an actual number
                number = int(number)

                # Get all .png files in the images folder
                paths = [os.path.join(FOLDER, name) for name in os.listdir(FOLDER) if name.endswith(".png")]
                size = len(paths)

                if (number >= size):
                    number = number % size

                time.sleep(DELAY)
                print(f"{IMAGE} has changed! New path: {paths[number]}")

                # Write path to "image-service.txt"
                with open(IMAGE, "w") as f: 
                    f.write(paths[number])
    

# Main loop, always listening for a generated number from main.py
def main():
    print("Image Service running!")

    # Create the images folder if it doesn't exist
    if not os.path.exists(FOLDER):
        os.makedirs(FOLDER)  

    while True:
        check_file() # Check file every second
        time.sleep(1)
        
if __name__ == "__main__":
    main()
