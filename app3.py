import streamlit as st
import streamlit.components.v1 as components
import random
import time
import math

# ---------------------------------
# TRANSITOS AI - MAIN APPLICATION
# ---------------------------------

st.set_page_config(
    page_title="TransitOS AI",
    page_icon="🚌",
    layout="wide"
)

# Custom Styling
st.markdown("""
<style>
.main {
    background-color: #0b1120;
}
.stApp {
    background-color: #0b1120;
    color: white;
}
h1, h2, h3 {
    color: #38bdf8;
}
[data-testid="stMetric"] {
    background-color: #172033;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Main Header
st.title("🚌 TransitOS AI")
st.subheader("Intelligent Autonomous Electric Bus System")

st.markdown("""
**AI-Powered Smart Transportation Simulator**

Battery Management | Solar Energy | Autonomous Driving |
Passenger Monitoring | Smart Safety
""")

st.divider()
# ---------------------------------
# BLOCK 2 - BUS CONTROL SYSTEM
# ---------------------------------

st.header("⚙️ Bus Control Center")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🔋 Battery Management")
    battery = st.slider(
        "Battery Charge (%)", 0, 100, 85
    )

    st.metric("Current Battery", f"{battery}%")

    st.subheader("☀️ Solar Energy Generator")
    solar = st.slider(
        "Solar Energy Generation (kW)", 0, 100, 25
    )

    st.metric("Solar Power", f"{solar} kW")

with col2:
    st.subheader("👥 Passenger Monitoring")
    passengers = st.number_input(
        "Number of Passengers",
        min_value=0,
        max_value=100,
        value=35
    )

    st.metric("Passengers", passengers)

    st.subheader("🚦 Autonomous Driving")
    driving_mode = st.selectbox(
        "Driving Mode",
        ["Eco", "Normal", "Sport"]
    )

    weather = st.selectbox(
        "Weather Condition",
        ["Sunny", "Cloudy", "Rainy", "Foggy"]
    )

st.divider()

st.subheader("🛡️ Safety Controls")

obstacle = st.checkbox("Simulate Road Obstacle")

traffic_signal = st.selectbox(
    "Traffic Signal",
    ["Green", "Yellow", "Red"]
)
# ---------------------------------
# BLOCK 3 - 3D BUS SIMULATOR
# ---------------------------------

st.header("🚌 3D Autonomous Bus Simulator")

bus_speed = 60

if driving_mode == "Eco":
    bus_speed = 40
elif driving_mode == "Sport":
    bus_speed = 90

if weather in ["Rainy", "Foggy"]:
    bus_speed = min(bus_speed, 40)

if obstacle or traffic_signal == "Red":
    bus_speed = 0
    st.error("⚠️ Safety System Activated: Bus Stopped")
elif traffic_signal == "Yellow":
    bus_speed = min(bus_speed, 20)

st.metric("Bus Speed", f"{bus_speed} km/h")

# 3D Bus Visualisation

components.html(
"""
<!DOCTYPE html>
<html>
<head>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<style>
body { margin:0; background:#101827; overflow:hidden; }
</style>
</head>
<body>
<script>
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x87ceeb);

const camera = new THREE.PerspectiveCamera(
60, window.innerWidth/450, 0.1, 1000
);
camera.position.set(6,5,8);
camera.lookAt(0,0,0);

const renderer = new THREE.WebGLRenderer({antialias:true});
renderer.setSize(window.innerWidth,450);
document.body.appendChild(renderer.domElement);

scene.add(new THREE.AmbientLight(0xffffff,0.8));

const road = new THREE.Mesh(
new THREE.BoxGeometry(30,0.1,8),
new THREE.MeshStandardMaterial({color:0x333333})
);
road.position.y=-0.5;
scene.add(road);

// Bus
const bus = new THREE.Group();

const body = new THREE.Mesh(
new THREE.BoxGeometry(4,1.5,1.8),
new THREE.MeshStandardMaterial({color:0x0099dd})
);
body.position.y=0.5;
bus.add(body);

// Windows
const windows = new THREE.Mesh(
new THREE.BoxGeometry(3.5,0.6,1.82),
new THREE.MeshStandardMaterial({color:0x102040})
);
windows.position.y=0.95;
bus.add(windows);

// Solar panel
const panel = new THREE.Mesh(
new THREE.BoxGeometry(2.5,0.08,1.3),
new THREE.MeshStandardMaterial({color:0x111827})
);
panel.position.y=1.3;
bus.add(panel);

// Wheels
for(let x of [-1.3,1.3]){
 for(let z of [-0.95,0.95]){
  const wheel = new THREE.Mesh(
   new THREE.CylinderGeometry(0.4,0.4,0.2,24),
   new THREE.MeshStandardMaterial({color:0x111111})
  );
  wheel.rotation.x=Math.PI/2;
  wheel.position.set(x,-0.2,z);
  bus.add(wheel);
 }
}

scene.add(bus);

// Road obstacle
const obstacle = new THREE.Mesh(
new THREE.BoxGeometry(1,1,1),
new THREE.MeshStandardMaterial({color:0xff0000})
);
obstacle.position.set(5,0,0);
scene.add(obstacle);

function animate(){
 requestAnimationFrame(animate);
 bus.position.x += 0.005;
 if(bus.position.x > 3) bus.position.x = -3;
 renderer.render(scene,camera);
}
animate();
</script>
</body>
</html>
""",
height=470
)
# ---------------------------------
# BLOCK 4 - AI ANALYTICS & MONITORING
# ---------------------------------

st.divider()

st.header("📊 AI Energy & Performance Analytics")

# Energy consumption calculation
energy_consumption = (
    15
    + passengers * 0.15
    + (10 if driving_mode == "Sport" else 5)
    + (8 if weather == "Rainy" else 0)
)

solar_contribution = solar

net_energy = max(0, energy_consumption - solar_contribution)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⚡ Energy Consumption",
        f"{energy_consumption:.2f} kW"
    )

with col2:
    st.metric(
        "☀️ Solar Contribution",
        f"{solar_contribution} kW"
    )

with col3:
    st.metric(
        "🔋 Net Energy Demand",
        f"{net_energy:.2f} kW"
    )

st.divider()

# Safety monitoring
st.header("🛡️ AI Safety Monitoring")

if obstacle:
    st.error("🚨 Obstacle Detected - Emergency Stop Activated")
elif traffic_signal == "Red":
    st.error("🔴 Red Traffic Signal - Bus Stopped")
else:
    st.success("🟢 Road Status: Safe")

# Weather information
st.subheader("🌦️ Environmental Monitoring")

st.write("Current Weather:", weather)

if weather == "Rainy":
    st.warning("Rain detected. Reduced driving speed.")
elif weather == "Foggy":
    st.warning("Fog detected. Visibility is reduced.")
else:
    st.success("Weather conditions are suitable.")

# Passenger status
st.subheader("👥 Passenger Status")

if passengers > 50:
    st.warning("High passenger load detected.")
else:
    st.success("Passenger capacity is within the configured limit.")

# Final project information
st.divider()

st.markdown("""
### TransitOS AI
**Smart Electric Autonomous Bus Simulation**

Features:
- Battery Management
- Solar Energy Generation
- Passenger Monitoring
- AI Driving Modes
- Weather Monitoring
- 3D Bus Visualization
- Obstacle Detection
- Traffic Signal Monitoring
- Energy Analytics
- Safety Alerts

*Educational software simulation only.
Not connected to a real autonomous vehicle.*
""")

st.success("TransitOS AI Simulation Loaded Successfully!")