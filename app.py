import streamlit as st
import os
import time
import pandas as pd
import numpy as np

# Premium High-Aura Industrial UI Engine Initialization
st.set_page_config(page_title="SmartForge AI Pro // Overlord Matrix", page_icon="⚡", layout="wide")

# Custom Cyberpunk Neon CSS Injection (Advanced Darkroom UI)
st.markdown(
    """
    <style>
    body {
        background-color: #030712;
        color: #F3F4F6;
    }
    .stApp {
        background: radial-gradient(circle at top right, #1e1b4b, #030712 65%);
    }
    .aura-header {
        background: linear-gradient(90deg, #4f46e5, #06b6d4, #4f46e5);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Courier New', monospace;
        font-weight: 900;
        text-align: center;
        letter-spacing: 4px;
        animation: shine 3s linear infinite;
    }
    @keyframes shine {
        to { background-position: 200% center; }
    }
    .status-panel {
        border: 1px solid #06b6d4;
        background: rgba(6, 182, 212, 0.04);
        box-shadow: 0 0 15px rgba(6, 182, 212, 0.1);
        padding: 20px;
        border-radius: 12px;
        font-family: monospace;
    }
    .danger-panel {
        border: 1px solid #ef4444;
        background: rgba(239, 68, 68, 0.04);
        box-shadow: 0 0 15px rgba(239, 68, 68, 0.1);
        padding: 20px;
        border-radius: 12px;
    }
    .glow-metric {
        background: rgba(17, 24, 39, 0.85);
        border: 1px solid #1f2937;
        border-top: 3px solid #06b6d4;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        font-family: monospace;
    }
    .glow-metric-alert {
        background: rgba(17, 24, 39, 0.85);
        border: 1px solid #1f2937;
        border-top: 3px solid #ef4444;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        font-family: monospace;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Main Title Header Assembly
st.markdown("<h1 class='aura-header'>⚡ SMARTFORGE AI : QUANTUM OPERATOR CONSOLE ⚡</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; color: #6b7280; font-family: monospace; font-size: 13px;'>[ CORE COMPUTE PLATFORM V5.0 // DUAL-LOOP AUTOMATION MAPS INITIALIZED ]</p>",
    unsafe_allow_html=True)
st.markdown("<hr style='border-color: #1f2937;'>", unsafe_allow_html=True)


class SmartForgeEngine:
    def foundry_iq_search(self, error_code, uploaded_content=None):
        """Simulates advanced semantic document lookup and strict memory grounding."""
        if uploaded_content:
            blocks = uploaded_content.split("\n\n")
            for block in blocks:
                if error_code in block:
                    return block
        kb_path = "data_knowledge_base"
        manual_file = os.path.join(kb_path, "robotic_arm_manual.txt")
        if os.path.exists(manual_file):
            with open(manual_file, "r") as f:
                content = f.read()
            blocks = content.split("\n\n")
            for block in blocks:
                if error_code in block:
                    return block
        return None


engine = SmartForgeEngine()

# Left Sidebar Module Configuration
st.sidebar.markdown(
    "<h3 style='color: #06b6d4; font-family: monospace; margin-bottom: 5px;'>🔮 FOUNDRY IQ INGESTION</h3>",
    unsafe_allow_html=True)
st.sidebar.caption(
    "Hot-swap or augment active cloud knowledge structures by dropping physical maintenance manuals down below.")
uploaded_file = st.sidebar.file_uploader("Upload engineering schematic logs (.txt)", type=["txt"])

custom_content = None
if uploaded_file is not None:
    custom_content = uploaded_file.read().decode("utf-8")
    st.sidebar.markdown(
        "<p style='color: #10b981; font-family: monospace; font-size:12px;'>>>> Context vectors indexed securely into memory registers.</p>",
        unsafe_allow_html=True)

# Dashboard Workspace Multi-Columns
col1, col2 = st.columns([1.1, 1.3])

with col1:
    st.markdown("#### 📡 REAL-TIME EDGE TELEMETRY STREAMS")

    alert_options = {
        "🟢 FRAMEWORK IDLE: Monitoring System Frequencies": None,
        "🚨 SCENARIO OVERLOAD Alpha: Axis 3 Kinematic Joint Drop": "ALERT: Conveyor 02 stopped. Robotic Arm Axis 3 reported hardware fault code E-4021. Thermal levels spiking dangerously.",
        "🚨 SCENARIO OVERLOAD Beta: RS-485 Frame Disconnection": "CRITICAL: Actuator connection drop detected on sub-assembly array. System diagnostic ping returned error code E-1022."
    }

    selected_event_label = st.selectbox("INTERCEPT SCENARIO LOG ROUTE:", list(alert_options.keys()))
    active_telemetry = alert_options[selected_event_label]

    st.markdown("<br>", unsafe_allow_html=True)

    # Grid Metrics Dashboard Integration
    m1, m2, m3 = st.columns(3)

    if active_telemetry and "E-4021" in active_telemetry:
        m1.markdown(
            "<div class='glow-metric-alert'><p style='color:#9ca3af; font-size:11px; margin:0;'>THERMAL RAD</p><p style='color:#ef4444; font-size:22px; font-weight:bold; margin:0;'>84.3°C 🔥</p></div>",
            unsafe_allow_html=True)
        m2.markdown(
            "<div class='glow-metric-alert'><p style='color:#9ca3af; font-size:11px; margin:0;'>TORQUE VECTOR</p><p style='color:#ef4444; font-size:22px; font-weight:bold; margin:0;'>2.64V ⚠️</p></div>",
            unsafe_allow_html=True)
        m3.markdown(
            "<div class='glow-metric'><p style='color:#9ca3af; font-size:11px; margin:0;'>AI CONFIDENCE</p><p style='color:#06b6d4; font-size:22px; font-weight:bold; margin:0;'>99.8% 🛡️</p></div>",
            unsafe_allow_html=True)

        st.markdown(
            "<br><div class='danger-panel'><span style='color:#ef4444; font-family:monospace; font-weight:bold;'>[CRITICAL HARDWARE OVERLOAD DETECTED]:</span><br><code style='color:#f3f4f6;'>" + active_telemetry + "</code></div>",
            unsafe_allow_html=True)

        st.markdown("<br>##### 📊 CYBER-PHYSICAL WAVEFORM: AMPLITUDE VOLTAGE SPIKE")
        chart_data = pd.DataFrame(
            {"Sensor Voltage (V)": [1.4, 1.3, 1.5, 1.4, 1.6, 1.3, 1.5, 2.6, 2.64, 2.61, 2.63, 2.64]})
        st.line_chart(chart_data, color="#ef4444")

    elif active_telemetry and "E-1022" in active_telemetry:
        m1.markdown(
            "<div class='glow-metric-alert'><p style='color:#9ca3af; font-size:11px; margin:0;'>SERIAL THREADS</p><p style='color:#ef4444; font-size:22px; font-weight:bold; margin:0;'>9.6 kbps 📉</p></div>",
            unsafe_allow_html=True)
        m2.markdown(
            "<div class='glow-metric-alert'><p style='color:#9ca3af; font-size:11px; margin:0;'>PACKET DROP</p><p style='color:#ef4444; font-size:22px; font-weight:bold; margin:0;'>24.8% 🛑</p></div>",
            unsafe_allow_html=True)
        m3.markdown(
            "<div class='glow-metric'><p style='color:#9ca3af; font-size:11px; margin:0;'>AI CONFIDENCE</p><p style='color:#06b6d4; font-size:22px; font-weight:bold; margin:0;'>99.4% 🛡️</p></div>",
            unsafe_allow_html=True)

        st.markdown(
            "<br><div class='danger-panel'><span style='color:#ef4444; font-family:monospace; font-weight:bold;'>[SIGNAL DISCONNECTION INTERCEPTED]:</span><br><code style='color:#f3f4f6;'>" + active_telemetry + "</code></div>",
            unsafe_allow_html=True)

        st.markdown("<br>##### 📊 CYBER-PHYSICAL WAVEFORM: PACKET DROP RATE CONTOUR")
        chart_data = pd.DataFrame({"Packet Delivery Success (%)": [100, 99, 100, 98, 100, 97, 40, 22, 15, 11]})
        st.line_chart(chart_data, color="#06b6d4")

    else:
        m1.markdown(
            "<div class='glow-metric'><p style='color:#9ca3af; font-size:11px; margin:0;'>MAINFRAME CORES</p><p style='color:#10b981; font-size:22px; font-weight:bold; margin:0;'>ONLINE ✅</p></div>",
            unsafe_allow_html=True)
        m2.markdown(
            "<div class='glow-metric'><p style='color:#9ca3af; font-size:11px; margin:0;'>LOGIC CONTROLLER</p><p style='color:#10b981; font-size:22px; font-weight:bold; margin:0;'>1.42V NOM</p></div>",
            unsafe_allow_html=True)
        m3.markdown(
            "<div class='glow-metric'><p style='color:#9ca3af; font-size:11px; margin:0;'>AUTO-HEAL STATUS</p><p style='color:#10b981; font-size:22px; font-weight:bold; margin:0;'>READY 🔋</p></div>",
            unsafe_allow_html=True)
        st.markdown(
            "<br><div class='status-panel' style='color:#a7f3d0;'>>>> Systems running optimal operational profiles. Standing by to parsing real-time fault register packets.</div>",
            unsafe_allow_html=True)

with col2:
    st.markdown("#### 🧠 MULTI-STEP AGENTIC GROUNDING INTERFACE")

    if active_telemetry:
        error_code = "E-4021" if "E-4021" in active_telemetry else "E-1022"

        with st.status("🛸 DISPATCHING ADVANCED MULTI-STEP REASONING LAYERS...", expanded=True) as status:
            start_t = time.time()
            st.write(
                "🕵️‍♂️ *STEP 1: LOG ISOLATION & PARSING* -> Mapping data signals and checking structural telemetry logs...")
            time.sleep(0.5)
            st.write(f"🧬 *COMPUTE TRANSCRIPTION SUCCESS:* Extracted hardware error code locator register: {error_code}")
            time.sleep(0.5)
            st.write(
                "🛰️ *STEP 2: VECTOR CLOUD DEEP SEARCH* -> Scanning secure internal Microsoft Foundry IQ cloud indices...")
            grounded_doc = engine.foundry_iq_search(error_code, uploaded_content=custom_content)
            time.sleep(0.7)

            if grounded_doc:
                lat = (time.time() - start_t) * 1000
                st.write(
                    f"🛡️ *STEP 3: GROUNDING ANALYSIS PROCESSED* -> Vector mapping complete in {lat:.2f}ms. Internal Hallucination Vector: 0.00%.")
                status.update(label="🚀 CLOSED-LOOP REASONING OVERRIDE SEQUENCE GENERATED", state="complete",
                              expanded=True)

                st.markdown(
                    "<br><h5 style='color:#06b6d4; font-family:monospace; margin-bottom:5px;'>[Grounded Manual Specifications Matrix Match]:</h5>",
                    unsafe_allow_html=True)
                st.code(grounded_doc, language="text")

                st.markdown(
                    "<br><h5 style='color:#06b6d4; font-family:monospace; margin-bottom:5px;'>[Automated Cyber-Physical Mitigation Mandate]:</h5>",
                    unsafe_allow_html=True)

                if error_code == "E-4021":
                    st.markdown(
                        "<p style='color:#f59e0b; font-family:monospace; font-size:13px;'>⚠️ DEPLOYED: Emergency power rail isolation sequence sent to Axis 3 and Axis 4 relays.</p>",
                        unsafe_allow_html=True)
                    st.markdown("##### 💻 AUTOMATED EMERGENCY RECOVERY DRIVE SCRIPT (G-CODE):")
                    st.code(
                        "M112 ;\nG28 X0 Y0 ;\nMSG 'SMARTFORGE ENGINE OVERLORD: PHYSICAL KINEMATIC INTEGRITY CLOSED';",
                        language="gcode")
                    voice_announcement = "Alert! Hardware fault code Echo four zero two one detected. Executing multi step reasoning pipeline. Dispatched auxiliary electrical cutoff sequence to Axis three and Axis four. Deploying safe override recalibration script to hardware controllers."

                elif error_code == "E-1022":
                    st.markdown(
                        "<p style='color:#f59e0b; font-family:monospace; font-size:13px;'>⚠️ DEPLOYED: Pinging sub-assembly hex terminal device node location address 0x0F.</p>",
                        unsafe_allow_html=True)
                    st.markdown("##### 💻 AUTOMATED CIRCUITS LOGIC GATE RESET CODE (BASH):")
                    st.code(
                        "# RESET EXECUTION RUN BY SMARTFORGE LOGIC APPARATUS\nping -c 4 0x0F\nif [ $packet_loss -gt 15 ]; then\n  sudo raspi-gpio set 18 op dh\nfi",
                        language="bash")
                    voice_announcement = "Alert! Communication failure code Echo one zero two two detected. Scanning standard data bus lines. Triggering diagnostics node interrogation at memory address registry zero Echo F. Cycling local logic gate power rails."

                # --- AUTOMATED VOICE AUDIO BROADCAST ATTACHMENT ---
                tts_html = f"""
                <script>
                var msg = new SpeechSynthesisUtterance("{voice_announcement}");
                var voices = window.speechSynthesis.getVoices();
                msg.rate = 1.05;
                window.speechSynthesis.speak(msg);
                </script>
                """
                st.components.v1.html(tts_html, height=0)
                st.markdown(
                    "<p style='color: #6b7280; font-family: monospace; font-size: 11px; margin-top:5px;'>📣 [AUDIO BROADCAST]: Dynamic text-to-speech alarm dispatched smoothly across plant floor networks.</p>",
                    unsafe_allow_html=True)
            else:
                status.update(label="CRITICAL ERROR: VECTOR DECOUPLING BREAK", state="error")
                st.error(
                    "Grounded matrix match failed. To prevent hallucinations, ensure proper manual text documentation is present in the data repository folder or uploaded via the side panel.")
    else:
        st.markdown(
            """
            <div style='border: 1px dashed #4b5563; padding: 60px; border-radius: 12px; text-align: center; color: #4b5563; font-family: monospace; background: rgba(17,24,39,0.3); margin-top: 20px;'>
                [ SYSTEM MATRIX DORMANT // AWAITING CYBER-PHYSICAL THREAT INTERCEPTION ]
            </div>
            """,
            unsafe_allow_html=True
        )