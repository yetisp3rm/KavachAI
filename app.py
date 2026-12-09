import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

@st.cache_data
def load_data():
    data = [
        ("Dear customer, your SBI YONO account will be blocked today. Update PAN card immediately at bit.ly/sbi-kyc", 1),
        ("URGENT: Your electricity connection will be disconnected tonight at 9:30 PM due to unpaid bill. Call 9876543210", 1),
        ("Congratulations! You have won Rs. 25,00,000 in KBC Lottery. Claim now by paying processing fee.", 1),
        ("Rs. 15,000 credited to your UPI ID! Click link to accept money into your bank account: http://upi-claim.in", 1),
        ("Your KYC is pending! PayTM wallet will be suspended in 24 hours. Complete verification now.", 1),
        ("Work from home and earn Rs. 5000 daily just by liking YouTube videos! Message on WhatsApp now.", 1),
        ("Alert: Unusual login detected on your HDFC NetBanking. Verify identity immediately or account freezes.", 1),
        ("FREE entry in 2 a wkly comp to win FA Cup final tkts! Text FA to 87121 to receive entry question", 1),
        ("Dear user, your parcel from India Post is on hold due to incomplete address. Update link: https://tinyurl.com", 1),
        ("Get instant personal loan up to Rs. 5 Lakhs without CIBIL score! Zero paperwork, click here.", 1),
        ("Aapke khate mein 10,000 rupaye bheje gaye hain. PIN daalkar receive karein.", 1),
        ("WINNER!! As a valued network customer you have been selected to receive a £900 prize reward!", 1),
        ("Your income tax refund of Rs. 18,450 is approved. Submit bank details on link to get credit.", 1),
        ("Final Reminder: Your Jio SIM card will be deactivated today. Call customer care executive immediately.", 1),
        ("Exclusive offer! Buy iPhone 15 Pro for just Rs. 999. Limited stock, order fast!", 1),
        ("Rs. 450.00 debited from A/c XX1234 on 09-12-26 via UPI to Zomato. Ref No 432198765432.", 0),
        ("Your OTP for Aadhaar authentication is 849201. Do not share this OTP with anyone.", 0),
        ("Hey, are we still meeting at the library at 4 PM to finish the AI project file?", 0),
        ("Dear Customer, your electricity bill of Rs. 1,240 for month Nov is generated. Due date 20-12-26.", 0),
        ("Your Amazon order #402-1928374 has been shipped and will arrive by tomorrow evening.", 0),
        ("Mom said to bring milk and bread on your way back from tuition.", 0),
        ("Rs. 2,000.00 credited to your SBI A/c XX5678 by NEFT from Rahul Sharma.", 0),
        ("Happy Birthday! Wishing you a great year ahead and all the best for board exams.", 0),
        ("IRCTC Ticket Confirmed: PNR 2849102938, Train 12002 Bhopal Shatabdi, Coach C4, Seat 22.", 0),
        ("Reminder: School practical exam starts at 9:00 AM sharp tomorrow. Bring your logbook.", 0),
        ("Your Airtel prepaid recharge of Rs. 299 is successful. Unlimited calls & 1.5GB/day active.", 0),
        ("Can you send me the PDF notes of Chapter 4 Data Science?", 0),
        ("Thank you for shopping at Reliance Digital. Your invoice number is RD99281.", 0),
        ("Good morning! Let me know once you reach the station.", 0),
        ("Your table booking at Cafe Mocha for 4 guests at 7:30 PM is confirmed.", 0)
    ]
    return pd.DataFrame(data, columns=["message", "label"])

@st.cache_resource
def train_model(df):
    X = df["message"]
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    vectorizer = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2))
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    model = MultinomialNB()
    model.fit(X_train_tfidf, y_train)
    y_pred = model.predict(X_test_tfidf)
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    return vectorizer, model, acc, cm

st.set_page_config(page_title="KavachAI - Scam Shield")

st.title("KavachAI: UPI & SMS Scam Detector")
st.markdown("CBSE Class 12 Artificial Intelligence Capstone Project | Aligned with UN SDG 16")

df = load_data()
vectorizer, model, accuracy, cm = train_model(df)

st.sidebar.header("Model Performance")
st.sidebar.metric("Test Accuracy", f"{accuracy * 100:.1f}%")
st.sidebar.write("Algorithm: Multinomial Naive Bayes")
st.sidebar.write("NLP Technique: TF-IDF Vectorization")
st.sidebar.write("Confusion Matrix:")
st.sidebar.dataframe(pd.DataFrame(cm, columns=["Pred Safe", "Pred Scam"], index=["Actual Safe", "Actual Scam"]))

st.subheader("Test a Message Live")
user_input = st.text_area(
    "Paste any suspicious SMS, WhatsApp forward, or UPI alert below:",
    height=120,
    placeholder="Example: Urgent! Your bank KYC is expired. Click bit.ly/kyc-update to avoid block..."
)

if st.button("Analyze Message", type="primary"):
    if user_input.strip() == "":
        st.warning("Please enter a message first!")
    else:
        input_tfidf = vectorizer.transform([user_input])
        prediction = model.predict(input_tfidf)[0]
        probabilities = model.predict_proba(input_tfidf)[0]

        if prediction == 1:
            confidence = probabilities[1] * 100
            st.error(f"SCAM / PHISHING DETECTED! (Confidence: {confidence:.1f}%)")
            st.write("Safety Advice: Do NOT click any links, share OTPs, or enter your UPI PIN.")
        else:
            confidence = probabilities[0] * 100
            st.success(f"SAFE / LEGITIMATE MESSAGE (Confidence: {confidence:.1f}%)")

st.markdown("---")
st.caption("Quick Test Examples for Examiner:")
col1, col2 = st.columns(2)
with col1:
    st.code("Dear user, your electricity bill is unpaid. Power cuts at 9PM. Call 9811223344", language="text")
with col2:
    st.code("Rs. 500 debited from A/c XX8910 via UPI to Swiggy. Ref 123456789.", language="text")
  
