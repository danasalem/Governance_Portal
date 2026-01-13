import streamlit as st
import pandas as pd
import numpy as np
import sqlite3
from datetime import time as dt_time
import time  # For the live simulation delay

# --- PART 1: BACKEND DATABASE SETUP (SQLite) ---
# This runs once to create your 'Context-Aware' schema
def init_db():
    conn = sqlite3.connect('caef_sports.db')
    c = conn.cursor()
    
    # Table 1: Athletes (Stores Age Context)
    c.execute('''CREATE TABLE IF NOT EXISTS athletes 
                 (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, type TEXT)''')
    
    # Table 2: Consent Permissions (Dynamic Consent)
    c.execute('''CREATE TABLE IF NOT EXISTS consent 
                 (athlete_id INTEGER, performance_data BOOLEAN, commercial_data BOOLEAN)''')
    
    conn.commit()
    return conn

conn = init_db()

# --- PART 2: THE USER INTERFACE (SIDEBAR) ---
st.set_page_config(page_title="CAEF Governance Portal", layout="wide")

st.sidebar.image("https://img.icons8.com/ios-filled/100/4a90e2/artificial-intelligence.png", width=50)
st.sidebar.title("CAEF Governance")
st.sidebar.markdown("**Context-Aware Ethical Framework**")

# Simulating a Login
st.sidebar.header("User Context")
user_role = st.sidebar.selectbox("Select User Profile:", 
                                 ["Youth Athlete (U17)", "Professional Athlete", "Team Scout / Data Auditor"])

# Define Context Variables based on login
if user_role == "Youth Athlete (U17)":
    is_minor = True
    context_color = "orange"
else:
    is_minor = False
    context_color = "green"

# --- PART 3: MAIN APP LOGIC ---

# Create Tabs for the different Thesis Components
tab1, tab2, tab3 = st.tabs(["🛡️ Governance Portal", "🔌 Right to Disconnect", "⚖️ Bias Audit Simulation"])

# === TAB 1: GOVERNANCE PORTAL (Dynamic Consent) ===
with tab1:
    st.header(f"Data Privacy Dashboard ({user_role})")
    st.info("This module demonstrates the 'Dynamic Consent' pillar of the CAEF.")

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Essential Monitoring")
        st.success("✅ Health & Safety Sensors (Mandatory)")
        st.caption("Heart rate variability and concussion sensors are active for your safety.")

    with col2:
        st.subheader("Data Permissions")
        
        # TOGGLE 1: Performance Data
        st.toggle("Share Tactical Data with Coaches", value=True, 
                  help="Allows coaching staff to view your positioning and sprint speeds.")
        
        # TOGGLE 2: Commercial Data (CONTEXT AWARE LOGIC)
        if is_minor:
            st.warning("🔒 Commercial Sharing Disabled")
            st.caption("⚠️ **CAEF Protocol:** Data monetization is strictly prohibited for athletes under 18.")
            st.toggle("Share with Betting Partners", value=False, disabled=True)
        else:
            commercial = st.toggle("Share with Betting/Media Partners", value=False)
            if commercial:
                st.write("Generating revenue share smart contract...")

# === TAB 2: RIGHT TO DISCONNECT (Mental Health) ===
with tab2:
    st.header("Psychological Safety Scheduler")
    st.markdown("Use this tool to enforce your **Right to Disconnect** from biometric surveillance.")
    
    col_a, col_b = st.columns([1, 2])
    
    with col_a:
        st.subheader("Set Monitoring Hours")
        start_time = st.slider("Start Monitoring:", value=dt_time(9, 0))
        end_time = st.slider("End Monitoring:", value=dt_time(17, 0))
        
    with col_b:
        st.subheader("Current Status")
        # Simple logic to check if "now" is within hours (simulated)
        st.metric(label="System Status", value="ACTIVE", delta="Recording Data")
        st.markdown(f"**Policy:** Sensors will automatically deactivate at **{end_time.strftime('%H:%M')}**.")
        
        if st.button("🚨 Emergency Override"):
            st.error("Override logged in Audit Trail for review.")

# === TAB 3: BIAS AUDIT SIMULATION (The Code Artifact) ===
with tab3:
    st.header("Algorithmic Fairness Audit")
    st.markdown("This simulation tests the **'Mandatory Bias Audit'** required by CAEF before player selection.")

    # 1. Generate Fake Scouting Data
    if st.button("RUN SCOUTING ALGORITHM"):
        # Creating dummy data
        data = {
            'Player': [f'Player {i}' for i in range(1, 11)],
            'Sprint_Speed': np.random.uniform(25, 35, 10),
            'Tactical_IQ': np.random.uniform(60, 99, 10),
            'Origin': ['Local', 'Intl', 'Local', 'Intl', 'Local', 'Intl', 'Local', 'Intl', 'Local', 'Intl']
        }
        df = pd.DataFrame(data)
        
        # 2. The "Black Box" Selection (Biased)
        # It only cares about Speed, ignoring IQ (which international players might excel at)
        df['AI_Score'] = df['Sprint_Speed'] * 3 
        df['Selected_Status'] = np.where(df['AI_Score'] > 95, '✅ Selected', '❌ Rejected')

        # 3. The CAEF Correction (Human-in-the-Loop)
        # If rejected but High IQ -> Flag for Review
        def apply_caef(row):
            if row['Selected_Status'] == '❌ Rejected' and row['Tactical_IQ'] > 85:
                return '⚠️ FLAG FOR REVIEW'
            return row['Selected_Status']

        df['CAEF_Audit'] = df.apply(apply_caef, axis=1)

        # Display Results
        st.subheader("Simulation Results")
        st.dataframe(df.style.applymap(lambda v: 'color: red;' if 'Rejected' in str(v) else ('color: orange;' if 'FLAG' in str(v) else None)))

        st.success(f"Audit Complete: The CAEF framework caught {len(df[df['CAEF_Audit'] == '⚠️ FLAG FOR REVIEW'])} unfair rejections based on Tactical IQ.")

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("Bachelor Thesis Prototype | GUC 2026")
# === TAB 2: LIVE BIOMETRIC SIMULATOR (Visual Flex) ===
with tab2:
    st.header("🫀 Live Biometric Stream")
    st.markdown("This module simulates a real-time data feed from a wearable device. Use the **Right to Disconnect** to cut the feed.")
    
    col_ctrl, col_viz = st.columns([1, 3])
    
    with col_ctrl:
        st.subheader("Device Control")
        monitoring_active = st.toggle("📡 Master Switch", value=True)
        heart_rate_placeholder = st.empty()
        status_placeholder = st.empty()
        
        # Simulated "Right to Disconnect" Logic
        auto_disconnect = st.checkbox("Enable Auto-Disconnect at 4:00 PM", value=True)
        
    with col_viz:
        st.subheader("Real-Time Sensor Data")
        chart_placeholder = st.empty()
    
    # SIMULATION LOOP (The "Live" Part)
    if monitoring_active:
        # Initialize data buffer
        if 'bio_data' not in st.session_state:
            st.session_state.bio_data = [70] * 50
            
        status_placeholder.success("Status: RECEIVING DATA")
        
        # Run a short loop to simulate "live" feel (updates 20 times)
        # In a real app, this would run indefinitely or via callback
        for i in range(20):
            # Check Disconnect Logic
            current_sim_time = 15 + (i * 0.1) # Simulating time passing (3 PM -> 5 PM)
            
            # If Auto-Disconnect is ON and we pass 4:00 PM (16.0), cut the feed
            if auto_disconnect and current_sim_time > 16.0:
                monitoring_active = False
                status_placeholder.error("⛔ BLOCKED: Right to Disconnect Enforced")
                break
                
            # Generate fake heart rate (normal vs stress)
            new_val = np.random.normal(140, 5) 
            st.session_state.bio_data.append(new_val)
            st.session_state.bio_data.pop(0)
            
            # Update Chart
            chart_placeholder.line_chart(st.session_state.bio_data, height=250)
            heart_rate_placeholder.metric("❤️ Heart Rate", f"{int(new_val)} BPM")
            
            time.sleep(0.1) # Fast update speed
            
    else:
        # FLATLINE VISUALIZATION
        status_placeholder.error("⛔ DATA FEED SEVERED")
        heart_rate_placeholder.metric("❤️ Heart Rate", "-- BPM")
        # Show flat line
        flat_data = [0] * 50
        chart_placeholder.line_chart(flat_data, height=250)
        # === TAB 3: EXPLAINABLE AI (Logic Flex) ===
# === TAB 3: EXPLAINABLE AI (Text-Only Version) ===
with tab3:
    st.header("🧠 Explainable AI Audit")
    st.markdown("This tool opens the 'Black Box' to show exactly why a player was rejected.")

    # 1. Input Controls
    col1, col2 = st.columns(2)
    with col1:
        sprint_speed = st.slider("Athlete Sprint Speed (km/h)", 20.0, 38.0, 28.0)
    with col2:
        recent_injury = st.selectbox("Recent Injury History?", ["None", "Minor", "Major"])

    st.divider()
    
    # 2. Logic Visualization (Using Simple Text Steps)
    st.subheader("Decision Logic Trace")
    
    # STEP 1: SPEED CHECK
    if sprint_speed > 30:
        st.success("✅ Step 1: Speed Threshold Passed (> 30 km/h)")
        speed_pass = True
    else:
        st.error(f"❌ Step 1: Speed Threshold Failed ({sprint_speed} km/h is too slow)")
        speed_pass = False
        
    # STEP 2: INJURY CHECK (Only runs if speed passed)
    if speed_pass:
        st.write("⬇️ *Proceeding to next step...*")
        if recent_injury == "Major":
            st.error("❌ Step 2: Medical Clearance Failed (High Injury Risk)")
            final_outcome = "REJECTED"
        else:
            st.success("✅ Step 2: Medical Clearance Passed")
            final_outcome = "SELECTED"
    else:
        st.caption("🚫 Step 2: Skipped (Pre-requisite not met)")
        final_outcome = "REJECTED"

    st.divider()

    # 3. Final Decision Display
    if final_outcome == "SELECTED":
        st.balloons()
        st.success("🎉 FINAL DECISION: Athlete Selected")
    else:
        st.error(f"🚫 FINAL DECISION: Athlete Rejected")
        
        # 4. The CAEF Intervention Button
        st.markdown("### 🛡️ CAEF Intervention")
        st.info("The algorithm rejected this athlete. As per CAEF protocol, you can request a human review.")
        if st.button("🚩 Flag for Human Scout Review"):
            st.warning("Intervention Logged: Case sent to Chief Scout for holistic review.")
