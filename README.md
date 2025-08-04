📌 About the Project
This is a Language Detection App built using Python’s machine learning libraries and deployed with Streamlit. It predicts the language of any input text among 15+ supported languages.

📂 How it Works
1️⃣ Data Collection & Model Training

Collect text samples in multiple languages (English, Arabic, Tamil, etc.).

Vectorize text using TfidfVectorizer so the machine can process words as numbers.

Train a classifier (e.g., Multinomial Naive Bayes or Logistic Regression) on the vectorized data.

Save the trained model and vectorizer using pickle as .pkl files.

2️⃣ Why Pickle?
Pickle allows you to save Python objects (like your model) to disk and load them later — so you don’t have to retrain your model every time the app runs. This makes deployment faster.

3️⃣ Streamlit Frontend (app.py)
This script creates an interactive web app that:

Loads the pickled model and vectorizer.

Provides a text box for user input.

When the button is clicked, vectorizes the text and predicts the language.

Displays the predicted language neatly.

📝 app.py Code Explanation
python
Copy
Edit
import streamlit as st
import pickle
Imports streamlit for the web interface.

Imports pickle to load the trained model and vectorizer.

python
Copy
Edit
# Load the model and vectorizer
model = pickle.load(open("language_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
Loads the trained ML model and text vectorizer that were saved earlier as .pkl files.

python
Copy
Edit
# Page config
st.set_page_config(page_title="🌍 Language Detector", layout="centered")
Configures the Streamlit app’s page title and layout.

python
Copy
Edit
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
Injects custom CSS styles to make the app look better: sets background color, text area styling, and big fonts for headings.

python
Copy
Edit
# App title and description
st.markdown("<h1 style='text-align: center; color: #4B8BBE;'>🌍 Language Detector App</h1>", unsafe_allow_html=True)
st.markdown("<p class='big-font'>Paste any sentence or paragraph and click the button to know the language.</p>", unsafe_allow_html=True)
Displays the main title and an introductory line at the top of the app.

python
Copy
Edit
# Input text box
user_input = st.text_area("✍️ Enter text here", height=150)
Shows a multi-line text box where users can paste or type the text to be detected.

python
Copy
Edit
# Button and Output
if st.button("🔍 Detect Language"):
    if user_input.strip() != "":
        input_vect = vectorizer.transform([user_input])
        prediction = model.predict(input_vect)[0]
        st.success(f"🌐 **Predicted Language:** `{prediction}`")
    else:
        st.warning("⚠️ Please enter some text to detect.")
Adds a button labeled “Detect Language”.

When clicked, it checks if there’s text in the input box:

If yes: vectorizes the text, predicts the language, and shows the result in a green success box.

If not: shows a warning asking the user to enter text.

python
Copy
Edit
# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: grey;'>Built with ❤️ using Streamlit</p>", unsafe_allow_html=True)
Adds a footer with a horizontal line and a small note at the bottom.

🚀 How to Run Locally
Clone the repo:

bash
Copy
Edit
git clone [your-github-link]
cd [repo-folder]
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Run the app:

bash
Copy
Edit
streamlit run app.py
Open your browser and go to http://localhost:8501/ to use the app.

🛠️ Tech Stack
Python (scikit-learn, pickle)

Streamlit (for UI)

TfidfVectorizer (for text vectorization)

Machine Learning Classifier (e.g., Naive Bayes)

🤝 Contribution
Feel free to fork, open issues, or submit pull requests. Let’s make language detection better together!
