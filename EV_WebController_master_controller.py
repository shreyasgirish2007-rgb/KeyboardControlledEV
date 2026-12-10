import socket
import threading
import tkinter as tk
from flask import Flask

# --- 1. HARDWARE NETWORK CONFIGURATION ---
ESP32_IP = "YOUR_ESP32_IP"  # REMEMBER: Change to your car's actual IP!
ESP32_PORT = 4210

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# --- 2. THE FLASK SERVER (MOBILE LISTENER) ---
app = Flask(__name__)

def send_to_car(command, source="LAPTOP WASD"):
    try:
        sock.sendto(command.encode(), (ESP32_IP, ESP32_PORT))
        # Update the live GUI log
        if command == "X":
            log_var.set(f"[{source}] VECTOR: NEUTRAL / BRAKE")
        else:
            log_var.set(f"[{source}] TRANSMITTING VECTOR: {command}")
    except Exception as e:
        log_var.set(f"[NETWORK ERROR] {e}")

@app.route('/forward')
def forward(): send_to_car("W", "MOBILE APP"); return "OK"
@app.route('/reverse')
def reverse(): send_to_car("S", "MOBILE APP"); return "OK"
@app.route('/left')
def left(): send_to_car("A", "MOBILE APP"); return "OK"
@app.route('/right')
def right(): send_to_car("D", "MOBILE APP"); return "OK"
@app.route('/stop')
def stop(): send_to_car("X", "MOBILE APP"); return "OK"

# --- 3. THE UPGRADED LAPTOP GUI (TKINTER) ---
# Color Palette
BG_DARK = "#0a0a0a"       # Deep background
PANEL_BG = "#141414"      # Slightly lighter panel background
ACCENT_CYAN = "#00E5FF"   # Active state glow
ACCENT_RED = "#E63946"    # Branding / Status
TEXT_DIM = "#555555"      # Inactive text
TEXT_LIGHT = "#ffffff"    # Active text

def update_ui_key_press(key_char):
    """Visually 'lights up' the corresponding UI button"""
    if key_char == 'w': lbl_w.config(bg=ACCENT_CYAN, fg=BG_DARK, bd=2, relief="solid")
    elif key_char == 's': lbl_s.config(bg=ACCENT_CYAN, fg=BG_DARK, bd=2, relief="solid")
    elif key_char == 'a': lbl_a.config(bg=ACCENT_CYAN, fg=BG_DARK, bd=2, relief="solid")
    elif key_char == 'd': lbl_d.config(bg=ACCENT_CYAN, fg=BG_DARK, bd=2, relief="solid")

def update_ui_key_release(key_char):
    """Dims the UI button back to normal"""
    if key_char == 'w': lbl_w.config(bg=PANEL_BG, fg=TEXT_DIM, bd=2, relief="groove")
    elif key_char == 's': lbl_s.config(bg=PANEL_BG, fg=TEXT_DIM, bd=2, relief="groove")
    elif key_char == 'a': lbl_a.config(bg=PANEL_BG, fg=TEXT_DIM, bd=2, relief="groove")
    elif key_char == 'd': lbl_d.config(bg=PANEL_BG, fg=TEXT_DIM, bd=2, relief="groove")

def key_pressed(event):
    k = event.char.lower()
    if k in ['w', 's', 'a', 'd']:
        update_ui_key_press(k)
        send_to_car(k.upper())

def key_released(event):
    k = event.char.lower()
    if k in ['w', 's', 'a', 'd']:
        update_ui_key_release(k)
        send_to_car("X")

# Boot the GUI Window
root = tk.Tk()
root.title("CHASSIS UPLINK TERMINAL")
root.geometry("550x350")
root.configure(bg=BG_DARK)

# Header
header_frame = tk.Frame(root, bg=BG_DARK)
header_frame.pack(fill="x", pady=15)
tk.Label(header_frame, text="EV-1 MASTER UPLINK", font=("Courier New", 22, "bold"), fg=ACCENT_RED, bg=BG_DARK).pack()
tk.Label(header_frame, text="System: ONLINE | Awaiting Input Focus", font=("Arial", 10), fg=ACCENT_CYAN, bg=BG_DARK).pack()

# Main Container (Left: Status, Right: WASD)
main_frame = tk.Frame(root, bg=BG_DARK)
main_frame.pack(fill="both", expand=True, padx=20)

# Left Panel: Network Info
info_frame = tk.Frame(main_frame, bg=PANEL_BG, bd=2, relief="ridge", padx=15, pady=15)
info_frame.pack(side="left", fill="y")

hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)

tk.Label(info_frame, text="NETWORK STATUS", font=("Arial", 10, "bold"), fg=TEXT_LIGHT, bg=PANEL_BG).pack(anchor="w", pady=(0,10))
tk.Label(info_frame, text=f"Target EV IP:\n{ESP32_IP}", font=("Courier", 9), fg=ACCENT_CYAN, bg=PANEL_BG, justify="left").pack(anchor="w", pady=5)
tk.Label(info_frame, text=f"Mobile App IP:\nhttp://{local_ip}:5000", font=("Courier", 9), fg=ACCENT_CYAN, bg=PANEL_BG, justify="left").pack(anchor="w", pady=5)

# Right Panel: WASD Matrix
wasd_frame = tk.Frame(main_frame, bg=BG_DARK)
wasd_frame.pack(side="right", expand=True)

btn_font = ("Arial", 18, "bold")
btn_opts = {"width": 4, "height": 2, "bg": PANEL_BG, "fg": TEXT_DIM, "bd": 2, "relief": "groove"}

lbl_w = tk.Label(wasd_frame, text="W", **btn_opts)
lbl_w.grid(row=0, column=1, padx=5, pady=5)

lbl_a = tk.Label(wasd_frame, text="A", **btn_opts)
lbl_a.grid(row=1, column=0, padx=5, pady=5)

tk.Label(wasd_frame, text="SYS", font=("Arial", 10, "bold"), fg=ACCENT_RED, bg=BG_DARK).grid(row=1, column=1)

lbl_d = tk.Label(wasd_frame, text="D", **btn_opts)
lbl_d.grid(row=1, column=2, padx=5, pady=5)

lbl_s = tk.Label(wasd_frame, text="S", **btn_opts)
lbl_s.grid(row=2, column=1, padx=5, pady=5)

# Bottom: Live Telemetry Log
log_var = tk.StringVar()
log_var.set("[SYSTEM] INITIALIZED. READY FOR COMMANDS.")
log_frame = tk.Frame(root, bg="#000000", bd=1, relief="sunken")
log_frame.pack(fill="x", side="bottom", padx=20, pady=20)
tk.Label(log_frame, textvariable=log_var, font=("Courier", 11, "bold"), fg="#00FF00", bg="#000000", pady=10).pack()

# Key Bindings
root.bind("<KeyPress>", key_pressed)
root.bind("<KeyRelease>", key_released)

# Boot the web server in the background
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False), daemon=True).start()

# Keep window in focus initially
root.focus_force()
root.mainloop()
