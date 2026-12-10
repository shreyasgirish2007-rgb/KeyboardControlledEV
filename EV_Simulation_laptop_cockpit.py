import tkinter as tk
import socket

# --- NETWORK CONFIGURATION ---
# Replace this string with the target IP your ESP32 prints to the Serial Monitor!
TARGET_IP = "YOUR_ESP32_IP" 
TARGET_PORT = 4210

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # Clean, raw UDP socket

def send_network_packet(character_flag):
    try:
        sock.sendto(character_flag.encode(), (TARGET_IP, TARGET_PORT))
    except Exception as e:
        print(f"Network error: {e}")

# --- KEYBOARD DECODER EVENTS ---
def key_pressed(event):
    key = event.char.lower()
    if key == 'w':
        status_label.config(text="PROPULSION: FORWARD", fg="#00ffcc")
        send_network_packet("W")
    elif key == 's':
        status_label.config(text="PROPULSION: REVERSE", fg="#ff3333")
        send_network_packet("S")
    elif key == 'a':
        status_label.config(text="STEERING: FULL LEFT", fg="#ffff00")
        send_network_packet("A")
    elif key == 'd':
        status_label.config(text="STEERING: FULL RIGHT", fg="#ffff00")
        send_network_packet("D")

def key_released(event):
    if event.char.lower() in ['w', 's', 'a', 'd']:
        status_label.config(text="PROPULSION: BRAKE / NEUTRAL", fg="#888888")
        send_network_packet("X")

# --- UI WINDOW DISPLAY DESIGN ---
root = tk.Tk()
root.title("EV LAPTOP COCKPIT PANEL")
root.geometry("450x300")
root.configure(bg="#111111")

title = tk.Label(root, text="1:16 EV DESKTOP HUD", font=("Courier New", 20, "bold"), bg="#111111", fg="#00ffcc")
title.pack(pady=30)

status_label = tk.Label(root, text="STATUS: STANDBY (CLICK TO FOCUS)", font=("Arial", 12, "bold"), bg="#111111", fg="#666666")
status_label.pack(pady=20)

footer = tk.Label(root, text="Controls: Hold W, A, S, D keys to drive.\nRelease keys to brake.", font=("Arial", 10), bg="#111111", fg="#444444")
footer.pack(side="bottom", pady=20)

# Establish active hardware event bindings
root.bind("<KeyPress>", key_pressed)
root.bind("<KeyRelease>", key_released)

root.mainloop()
