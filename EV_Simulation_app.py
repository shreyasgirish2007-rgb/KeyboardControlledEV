import tkinter as tk
import socket
import sys

# --- 1. UDP TRANSMITTER SETUP ---
LAPTOP_IP = "127.0.0.1"  # Change to your actual Laptop WiFi IP for phone routing
UDP_PORT = 4210

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    print("🎯 Wireless UDP Engine Armed and Ready!")
except Exception as e:
    print(f"⚠️ Socket setup failed: {e}")
    sys.exit()

# --- 2. CORE GAME ENGINE LOGIC ---
def send_cmd(command):
    if command == "X":
        status_label.config(text="STATUS: BRAKE / NEUTRAL", fg="#ff3333")
    else:
        status_label.config(text=f"STATUS: TRANSMITTING [{command}]", fg="#00ffcc")
    
    # Send character packet over UDP loopback
    try:
        sock.sendto(command.encode(), (LAPTOP_IP, UDP_PORT))
    except Exception as err:
        print(f"Packet send error: {err}")

# --- 3. KEYBOARD WASD BINDING ROUTINES ---
def on_key_press(event):
    key = event.char.lower()
    if key == 'w': send_cmd("W")
    elif key == 's': send_cmd("S")
    elif key == 'a': send_cmd("A")
    elif key == 'd': send_cmd("D")

def on_key_release(event):
    if event.char.lower() in ['w', 's', 'a', 'd']:
        send_cmd("X")

# --- 4. GRAPHICAL UI DESIGN (ARCADE STYLE) ---
root = tk.Tk()
root.title("1:16 EV GAMEPAD APP")
root.geometry("400x450")
root.configure(bg="#121212")

# Bind laptop physical keys to window focus frame
root.bind("<KeyPress>", on_key_press)
root.bind("<KeyRelease>", on_key_release)

# Header Title Elements
title_label = tk.Label(root, text="EV PROTOTYPE COCKPIT", font=("Arial", 20, "bold"), bg="#121212", fg="#00ffcc")
title_label.pack(pady=20)

status_label = tk.Label(root, text="STATUS: STANDBY", font=("Arial", 14, "bold"), bg="#121212", fg="#888888")
status_label.pack(pady=10)

# Grid Frame Holder for Buttons
grid_frame = tk.Frame(root, bg="#121212")
grid_frame.pack(pady=20)

# Custom Styling configurations for Touch Elements
btn_opts = {"font": ("Arial", 18, "bold"), "width": 5, "height": 2, "bg": "#222222", "fg": "#ffffff", "activebackground": "#00ffcc", "activeforeground": "#121212", "bd": 2, "relief": "groove"}

# Build UI Layout Matrix Grid
# Row 1: Forward Button
btn_w = tk.Button(grid_frame, text="W", **btn_opts)
btn_w.grid(row=0, column=1, pady=5)
# Bind mouse click interactions to track touch holds dynamically
btn_w.bind("<ButtonPress-1>", lambda e: send_cmd("W"))
btn_w.bind("<ButtonRelease-1>", lambda e: send_cmd("X"))

# Row 2: Steering Controls
btn_a = tk.Button(grid_frame, text="A", **btn_opts)
btn_a.grid(row=1, column=0, px=5)
btn_a.bind("<ButtonPress-1>", lambda e: send_cmd("A"))
btn_a.bind("<ButtonRelease-1>", lambda e: send_cmd("X"))

center_marker = tk.Label(grid_frame, text="EV", font=("Arial", 16, "bold"), bg="#121212", fg="#00ffcc", width=5)
center_marker.grid(row=1, column=1)

btn_d = tk.Button(grid_frame, text="D", **btn_opts)
btn_d.grid(row=1, column=2, px=5)
btn_d.bind("<ButtonPress-1>", lambda e: send_cmd("D"))
btn_d.bind("<ButtonRelease-1>", lambda e: send_cmd("X"))

# Row 3: Reverse Button
btn_s = tk.Button(grid_frame, text="S", **btn_opts)
btn_s.grid(row=2, column=1, pady=5)
btn_s.bind("<ButtonPress-1>", lambda e: send_cmd("S"))
btn_s.bind("<ButtonRelease-1>", lambda e: send_cmd("X"))

# Footer Info Box
footer = tk.Label(root, text="Laptop: Hold WASD Keys\nMobile Link: Run via Remote Desktop App", font=("Arial", 10), bg="#121212", fg="#555555")
footer.pack(side="bottom", pady=20)

root.mainloop()