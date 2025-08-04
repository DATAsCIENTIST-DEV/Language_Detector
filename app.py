import streamlit as st
import pickle

# Load the model and vectorizer
model = pickle.load(open("language_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Page config
st.set_page_config(page_title="🌍 Language Detector", layout="centered")

# Add custom CSS for better design
st.markdown("""
    <style>
        body {
            background-color: #f0f2f6;
        }
        .stTextArea textarea {
            background-color: #fdfdfd;
            border: 1px solid #ccc;
            padding: 10px;
        }
        .big-font {
            font-size: 22px !important;
            color: #333333;
        }
    </style>
""", unsafe_allow_html=True)

# App title
st.markdown("<h1 style='text-align: center; color: #4B8BBE;'>🌍 Language Detector App</h1>", unsafe_allow_html=True)
st.markdown("<p class='big-font'>Paste any sentence or paragraph and click the button to know the language.</p>", unsafe_allow_html=True)

# Input
user_input = st.text_area("✍️ Enter text here", height=150)

# Button and Output
if st.button("🔍 Detect Language"):
    if user_input.strip() != "":
        input_vect = vectorizer.transform([user_input])
        prediction = model.predict(input_vect)[0]
        st.success(f"🌐 **Predicted Language:** `{prediction}`")
    else:
        st.warning("⚠️ Please enter some text to detect.")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: grey;'>Built with ❤️ using Streamlit</p>", unsafe_allow_html=True)

