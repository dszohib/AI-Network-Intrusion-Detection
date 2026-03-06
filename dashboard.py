import streamlit as st
import pandas as pd
from intrusion_detector import detect_intrusion

st.title("AI Network Intrusion Detection")

dur = st.slider("Connection Duration",0.0,2.0,0.1)
spkts = st.slider("Source Packets",1,100,10)
dpkts = st.slider("Destination Packets",1,100,10)
sbytes = st.slider("Source Bytes",100,10000,500)
dbytes = st.slider("Destination Bytes",100,10000,600)
rate = st.slider("Packet Rate",0,300,20)
sttl = st.slider("Source TTL",0,255,64)
dttl = st.slider("Destination TTL",0,255,64)

if st.button("Detect Intrusion"):

    data = {
        "dur":dur,
        "spkts":spkts,
        "dpkts":dpkts,
        "sbytes":sbytes,
        "dbytes":dbytes,
        "rate":rate,
        "sttl":sttl,
        "dttl":dttl,
        "traffic_volume":sbytes+dbytes,
        "packet_ratio":spkts/(dpkts+1),
        "ttl_gap":abs(sttl-dttl)
    }

    threat,prob = detect_intrusion(data)

    st.write("Intrusion Detected:",threat)
    st.write("Probability:",prob)