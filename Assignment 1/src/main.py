import tkinter as tk
import os

BG = "#1e1e1e"
FG = "#ffffff"
VIEW_BG = "#2a2a2a"
BLUE = "#2f80ed"
BLUE_ACTIVE = "#1c6ed8"

# Fixed size of the image viewport
VIEW_W = 640
VIEW_H = 440

#prng service communication file
PRNG = "prng-service.txt"
IMAGE = "image-service.txt"
CLEAR_DELAY = 1000 # Milliseconds both files stay blank before "run" is written

last = os.path.getmtime(PRNG) # File modification time of the PRNG service file
root = tk.Tk()
root.configure(bg=BG)

# Fixed-size viewport so the window doesn't resize with each image
viewport = tk.Frame(root, width=VIEW_W, height=VIEW_H, bg=VIEW_BG)
viewport.pack_propagate(False)
viewport.pack(pady=(30, 10))

# create the label once, empty for now
label = tk.Label(viewport, bg=VIEW_BG)
label.pack(expand=True)

path_label = tk.Label(root, text="", bg=BG, fg="#9a9a9a", font=("Segoe UI", 9))
path_label.pack()

btn = tk.Button(root, text="Get Image", bg=BLUE, fg=FG, activebackground=BLUE_ACTIVE,
                activeforeground=FG, disabledforeground="#a9c4ec", relief="flat", bd=0,
                padx=24, pady=8, font=("Segoe UI", 11, "bold"), cursor="hand2")

def on_click(btn):
    btn.config(state="disabled")

    # Blank both files so each request starts from empty
    for name in (PRNG, IMAGE):
        open(name, "w").close()

    root.after(CLEAR_DELAY, send_run)

def send_run():
    #Write "run" to "prng-service.txt"
    with open(PRNG, "w") as f:
        f.write("run")
    check_file() # Check for changes in "prng-service.txt"


def watch_Image(): 
     with open(IMAGE) as f:
          path = f.read().strip() # Get path from "image-service.txt"
           # Check if path exists
          if os.path.exists(path):
            print(f"{IMAGE} has changed! New path: {path}")
            
            try: 
                img = tk.PhotoImage(file=path)

                label.config(image=img)
                label.image = img
                path_label.config(text=path)
                btn.config(state="normal")
            except Exception as e:
                print(f"Error loading image: {e}")

            return               
     root.after(1000, watch_Image)  # check again in 1 sec

def updateImage(btn, path):
    btn.config(state="normal")
    return

#Look to check for changes 
def check_file():
    global last
    current = os.path.getmtime(PRNG)
    if current != last:
        last = current
        print(f"{PRNG} has changed!")

        with open(PRNG) as f:
            number = f.read().strip() # Get number from PRNG

            if number.isdigit(): #Make sure it's an actual number
                print(f"Generated number: {number}")

                with open(IMAGE, "w") as f: # Write number to "image-service.txt"
                    f.write(str(number))
                watch_Image() # Start watching for changes in "image-service.txt"
                return # Stop watching "prng-service.txt" until the next click

    root.after(1000, check_file)  # check again in 1 sec


def main():  
    btn.config(command=lambda: on_click(btn))
    btn.pack(pady=15)

    root.title("Simple GUI")
    root.title("My App")
    root.geometry("800x600")
    root.configure(bg=BG)
    root.mainloop()
    
if __name__ == "__main__":
    main()