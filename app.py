import streamlit as st
import random
import time

# Set up page layout
st.set_page_config(page_title="Cricket DRS & Tracker", layout="centered")
st.title("🏏 Cricket Analytics & DRS Dashboard")

# Initialize app state variables
if "runs" not in st.session_state:
    st.session_state.runs = 0
if "balls" not in st.session_state:
    st.session_state.balls = 0
if "history" not in st.session_state:
    st.session_state.history = []

# --- SECTION 1: LIVE RUN COUNTER & SPEED TRACKER ---
st.header("📊 Live Match Counter")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Runs", st.session_state.runs)
with col2:
    overs = f"{st.session_state.balls // 6}.{st.session_state.balls % 6}"
    st.metric("Overs Bowled", overs)
with col3:
    latest_speed = st.session_state.history[-1]['speed'] if st.session_state.history else 0
    st.metric("Last Ball Speed", f"{latest_speed} km/h")

st.subheader("Log Latest Delivery")
speed_input = st.number_input("Enter Ball Speed (km/h):", min_value=0, max_value=160, value=125)
run_input = st.selectbox("Runs Scored:", [0, 1, 2, 3, 4, 6, "Wide", "No Ball", "Wicket"])

if st.button("🔴 Record Ball"):
    # Calculate score adjustments
    if run_input in ["Wide", "No Ball"]:
        st.session_state.runs += 1
    elif run_input == "Wicket":
        st.session_state.balls += 1
    else:
        st.session_state.runs += int(run_input)
        st.session_state.balls += 1
    
    # Save delivery record
    st.session_state.history.append({"runs": run_input, "speed": speed_input})
    st.rerun()

# --- SECTION 2: DRS SIMULATOR ---
st.markdown("---")
st.header("🛑 Decision Review System (DRS)")

drs_type = st.radio("Select Review Type:", ["Ball Tracking (LBW)", "UltraEdge (Snicko)"])

if st.button("⚡ Process DRS Review"):
    with st.spinner("Analyzing technological feeds..."):
        time.sleep(1.5)  # Simulate processing delay
        
        if drs_type == "Ball Tracking (LBW)":
            pitching = random.choice(["In Line", "Outside Off", "Outside Leg"])
            impact = random.choice(["In Line", "Outside", "Umpire's Call"])
            wickets = random.choice(["Hitting", "Missing", "Umpire's Call"])
            
            st.write(f"**Pitching:** {pitching}")
            st.write(f"**Impact:** {impact}")
            st.write(f"**Wickets:** {wickets}")
            
            if pitching == "Outside Leg" or impact == "Outside" or wickets == "Missing":
                st.error("❌ NOT OUT")
            elif "Umpire's Call" in [impact, wickets]:
                st.warning("⚠️ UMPIRE'S CALL")
            else:
                st.success("🔴 OUT")
                
        else:  # UltraEdge
            edge_detected = random.choice([True, False])
            if edge_detected:
                st.error("🔊 Spike Detected! OUT")
            else:
                st.success("🤫 No Spike. NOT OUT")

# --- SECTION 3: RECENT BALL LOG ---
if st.session_state.history:
    st.markdown("---")
    st.subheader("📜 Recent Balls Log")
    for i, ball in enumerate(reversed(st.session_state.history[-6:])):
        st.text(f"Ball {len(st.session_state.history)-i}: {ball['runs']} runs | Speed: {ball['speed']} km/h")
