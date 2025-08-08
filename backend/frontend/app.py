# app.py
import streamlit as st
from backend import auth, waste_detector, summarizer, location_mapper, db
import os
from PIL import Image

st.title("Smart Waste Management System")

# Login or Register
auth_mode = st.sidebar.selectbox("Login/Register", ["Login", "Register"])

if auth_mode == "Register":
    username = st.sidebar.text_input("New Username")
    password = st.sidebar.text_input("New Password", type="password")
    if st.sidebar.button("Register"):
        success, msg = auth.register(username, password)
        st.sidebar.success(msg) if success else st.sidebar.error(msg)

if auth_mode == "Login":
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")
    if st.sidebar.button("Login"):
        logged_in, msg = auth.login(username, password)
        if logged_in:
            st.success(msg)

            # Upload Image
            uploaded_file = st.file_uploader("Upload Waste Image", type=["jpg", "png", "jpeg"])
            address = st.text_input("Enter address (e.g., Banjara Hills, Hyderabad)")

            if uploaded_file and address:
                img_path = os.path.join("data/captured_images", uploaded_file.name)
                with open(img_path, "wb") as f:
                    f.write(uploaded_file.read())

                st.image(img_path, caption="Uploaded Image")

                # Detect Waste
                waste_type = waste_detector.detect_waste(img_path)
                st.info(f"Detected Waste Type: **{waste_type}**")

                # Precaution Summary
                summary = summarizer.get_precaution_summary(waste_type)
                st.write("### Precautions & Advice")
                st.write(summary)

                # Location Map
                lat, lon = location_mapper.get_coordinates(address)
                location_mapper.generate_map(lat, lon)
                st.components.v1.html(open("map.html", 'r').read(), height=500)

                # Save Report
                db.save_report(username, img_path, waste_type, lat, lon)
        else:
            st.error(msg)