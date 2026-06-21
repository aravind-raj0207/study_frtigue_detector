import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("study.pkl", "rb"))

st.set_page_config(page_title="Study Fatigue Detector")

st.title("🧠 Smart Study Fatigue Detector")
st.write("Predict your mental fatigue level 📚")

# User Inputs
study_duration = st.slider("Study Duration (minutes)", 10, 300, 60)
breaks_taken = st.number_input("Breaks Taken", 0, 10, 1)
typing_speed = st.slider("Typing Speed (chars/min)", 50, 300, 180)
idle_time = st.slider("Idle Time (minutes)", 0, 30, 5)

time_of_day = st.selectbox("Time of Day", ["Morning", "Afternoon", "Night"])
self_rating = st.slider("Focus Rating (1–5)", 1, 5, 3)

# Encode categorical input
time_map = {"Morning": 1, "Afternoon": 2, "Night": 3}
time_of_day = time_map[time_of_day]

# Predict
if st.button("Check Fatigue Level"):
    input_data = np.array([[study_duration, breaks_taken, typing_speed,
                            idle_time, time_of_day, self_rating]])

    prediction = model.predict(input_data)[0]

    if prediction == 0:
        st.success("✅ You are focused. Keep going!")
    elif prediction == 1:
        st.warning("⚠️ Focus is reducing. Take a short break.")
    else:
        st.error("🛑 Fatigue detected. Take rest now!")