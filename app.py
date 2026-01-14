import streamlit as st
import random

st.title("🌸 Friendly Stress Assessment 🌸")

name = st.text_input("Hi 😊 What's your name?")

if name:
    st.write(f"Hello **{name}** 💙 This is a friendly stress check, not a test.")

    st.subheader("😄 Warm-up")
    st.radio("Coffee or Sleep?", ["Coffee ☕", "Sleep 😴"])

    st.subheader("🌄 Choose a relaxing place")
    st.selectbox("What feels peaceful?", ["Beach 🌊", "Mountains 🏔️", "Rainy evening 🌧️", "Quiet room 🌙"])

    st.subheader("🧠 Stress Questions")
    score = 0

    questions = [
        "I feel mentally exhausted",
        "I have trouble sleeping",
        "I feel pressure from studies/work",
        "I feel irritated often",
        "I worry about my future"
    ]

    for q in questions:
        ans = st.selectbox(q, ["Never", "Sometimes", "Often", "Always"], key=q)
        score += ["Never", "Sometimes", "Often", "Always"].index(ans)

    if st.button("Check My Stress Level"):
        st.subheader("📊 Result")

        if score <= 5:
            st.success("Low Stress 😊")
        elif score <= 10:
            st.warning("Moderate Stress 😐")
        else:
            st.error("High Stress 😟")

        tips = [
            "Take a deep breath 🌿",
            "Small breaks help 🌱",
            "Your mental health matters 💙",
            "One step at a time 💪"
        ]

        st.info(random.choice(tips))
