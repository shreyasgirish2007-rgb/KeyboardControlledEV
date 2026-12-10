import socket
import threading
from flask import Flask, render_template_string

# --- 1. HARDWARE DATA TUNNEL ---
# Enter your vehicle's actual network IP handle here
ESP32_IP = "YOUR_ESP32_IP" 
ESP32_PORT = 4210

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def transmit_signal(flag):
    try:
        sock.sendto(flag.encode(), (ESP32_IP, ESP32_PORT))
    except Exception as error:
        print(f"Transmission dropout: {error}")

# --- 2. HIGH-FIDELITY GAMING HUD (HTML/CSS) ---
GAMING_UI = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>EV-1 CHASSIS COMMAND</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;900&family=Share+Tech+Mono&display=swap');
        
        body {
            margin: 0;
            padding: 0;
            background-color: #030508;
            /* Creates a futuristic, glowing tactical grid background layout entirely via CSS */
            background-image: 
                linear-gradient(rgba(0, 229, 255, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 229, 255, 0.03) 1px, transparent 1px);
            background-size: 30px 30px;
            color: #ffffff;
            font-family: 'Orbitron', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            overflow: hidden;
            user-select: none;
        }

        /* Top Bar Telemetry HUD */
        .header-panel {
            position: absolute;
            top: 0;
            width: 100%;
            padding: 20px;
            background: linear-gradient(180deg, rgba(10, 20, 30, 0.8), transparent);
            border-bottom: 1px solid rgba(0, 229, 255, 0.2);
            box-shadow: 0 0 30px rgba(0, 229, 255, 0.05);
            text-align: center;
        }

        .header-panel h1 {
            margin: 0;
            font-size: 26px;
            font-weight: 900;
            letter-spacing: 8px;
            color: #00e5ff;
            text-shadow: 0 0 15px rgba(0, 229, 255, 0.6);
        }

        .sys-status {
            font-family: 'Share Tech Mono', monospace;
            font-size: 14px;
            color: #7a8c9e;
            margin-top: 5px;
            letter-spacing: 2px;
        }

        /* Main Cockpit Display Frame */
        .cockpit-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            background: rgba(5, 12, 20, 0.6);
            border: 2px solid #1a3644;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 0 50px rgba(0, 0, 0, 0.8), inset 0 0 30px rgba(0, 229, 255, 0.05);
            backdrop-filter: blur(10px);
        }

        /* Live Center Readout Screen */
        .telemetry-screen {
            width: 340px;
            padding: 15px;
            background: #020b14;
            border: 1px solid #00e5ff;
            border-radius: 8px;
            box-shadow: 0 0 20px rgba(0, 229, 255, 0.2), inset 0 0 15px rgba(0, 229, 255, 0.1);
            font-family: 'Share Tech Mono', monospace;
            color: #00ffaa;
            font-size: 16px;
            text-align: left;
            margin-bottom: 40px;
            line-height: 1.6;
        }

        .pulse-dot {
            display: inline-block;
            width: 8px;
            height: 8px;
            background-color: #00ffaa;
            border-radius: 50%;
            margin-right: 8px;
            animation: pulse 1.5s infinite;
        }

        @keyframes pulse {
            0% { opacity: 0.3; box-shadow: 0 0 0 0 rgba(0,255,170,0.4); }
            50% { opacity: 1; box-shadow: 0 0 10px 4px rgba(0,255,170,0.4); }
            100% { opacity: 0.3; box-shadow: 0 0 0 0 rgba(0,255,170,0.0); }
        }

        /* Tactical Game Console Cross D-Pad Styling */
        .control-pad {
            display: grid;
            grid-template-columns: repeat(3, 90px);
            gap: 15px;
            justify-content: center;
        }

        .key-cap {
            width: 90px;
            height: 90px;
            background: linear-gradient(135deg, #102230, #08121a);
            border: 2px solid #204054;
            border-radius: 15px;
            color: #4a697d;
            font-size: 32px;
            font-weight: 900;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 8px 16px rgba(0,0,0,0.5), inset 0 2px 5px rgba(255,255,255,0.05);
            transition: all 0.1s ease;
        }

        /* Visual Action Frame - Triggers instantly when holding keys */
        .key-cap.active-press {
            background: linear-gradient(135deg, #00e5ff, #008ca1);
            border-color: #80f3ff;
            color: #030508;
            box-shadow: 0 0 30px rgba(0, 229, 255, 0.6), inset 0 2px 10px rgba(255,255,255,0.4);
            transform: scale(0.95) translateY(4px);
        }

        .center-axis {
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
            color: #204054;
            font-weight: bold;
            letter-spacing: 1px;
        }

        .instructions-footer {
            margin-top: 30px;
            font-family: 'Share Tech Mono', monospace;
            font-size: 12px;
            color: #4a697d;
            letter-spacing: 1px;
        }
    </style>
</head>
<body>

    <div class="header-panel">
        <h1>KEYBOARD CONTROLLER</h1>
        <div class="sys-status">SECURE LOCAL BRIDGE // DESKTOP INPUT HOST</div>
    </div>

    <div class="cockpit-container">
        <div class="telemetry-screen">
            <div><span class="pulse-dot"></span>DATALINK: CONSOLE ONLINE</div>
            <div id="telemetry-speed">PROPULSION: NEUTRAL</div>
            <div id="telemetry-steer">VECTOR: AXLE ALIGNED [90°]</div>
	    <div>W - FORWARD   A - LEFT</div>
	    <div>S - REVERSE   D - RIGHT</div>
        </div>

        <div class="control-pad">
            <div></div>
            <div class="key-cap" id="key-W">W</div>
            <div></div>

            <div class="key-cap" id="key-A">A</div>
            <div class="center-axis">HUD</div>
            <div class="key-cap" id="key-D">D</div>

            <div></div>
            <div class="key-cap" id="key-S">S</div>
            <div></div>
        </div>
        
        <div class="instructions-footer"> HOLD KEYBOARD WASD KEYS TO CONTROL THE EV </div>
    </div>

    <script>
        const speedTxt = document.getElementById('telemetry-speed');
        const steerTxt = document.getElementById('telemetry-steer');
        
        // Track the real-time keystate matrix to prevent repetitive packet spamming
        let keyState = { w: false, a: false, s: false, d: false };

        function updateHUD(speedMsg, steerMsg) {
            if(speedMsg) speedTxt.innerText = "PROPULSION: " + speedMsg;
            if(steerMsg) steerTxt.innerText = "VECTOR: " + steerMsg;
        }

        window.addEventListener('keydown', (event) => {
            let key = event.key.toLowerCase();
            if (keyState.hasOwnProperty(key) && !keyState[key]) {
                keyState[key] = true;
                
                // Add the visual glow style instantly to the key block
                document.getElementById('key-' + key.toUpperCase()).classList.add('active-press');
                
                if (key === 'w') { fetch('/w_down'); updateHUD('FORWARD FORCED [MAX]', 'STRAIGHT [90°]'); }
                if (key === 's') { fetch('/s_down'); updateHUD('REVERSE GAIN [MAX]', 'STRAIGHT [90°]'); }
                if (key === 'a') { fetch('/a_down'); updateHUD(null, 'PORT LOCK [55°]'); }
                if (key === 'd') { fetch('/d_down'); updateHUD(null, 'STARBOARD LOCK [125°]'); }
            }
        });

        window.addEventListener('keyup', (event) => {
            let key = event.key.toLowerCase();
            if (keyState.hasOwnProperty(key)) {
                keyState[key] = false;
                
                // Remove the visual illumination state immediately
                document.getElementById('key-' + key.toUpperCase()).classList.remove('active-press');
                
                fetch('/key_up');
                updateHUD('NEUTRAL / BRAKE', 'AXLE ALIGNED [90°]');
            }
        });
    </script>
</body>
</html>
"""

# --- 3. THE BACKEND FLASK NETWORK ACCESS LINK ---
app = Flask(__name__)

@app.route('/')
def index():
    return render_template_string(GAMING_UI)

@app.route('/w_down')
def w_down(): transmit_signal("W"); return "OK"

@app.route('/s_down')
def s_down(): transmit_signal("S"); return "OK"

@app.route('/a_down')
def a_down(): transmit_signal("A"); return "OK"

@app.route('/d_down')
def d_down(): transmit_signal("D"); return "OK"

@app.route('/key_up')
def key_up(): transmit_signal("X"); return "OK"

if __name__ == '__main__':
    print("\n" + "="*60)
    print(" 🕹️  HIGH-FIDELITY CONSOLE LINK ENGINE ACTIVE")
    print(" ➔ STEP 1: Keep this command prompt running.")
    print(" ➔ STEP 2: Open your laptop browser and navigate to: http://localhost:5000")
    print("="*60 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
