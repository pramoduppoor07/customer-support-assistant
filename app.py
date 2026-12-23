import streamlit as st
from transformers import pipeline

MODEL = "uppoorpramod123/banking-support-classifier"
LIMIT = 0.9

st.set_page_config(page_title="Customer Support Assistant", page_icon="💬")


@st.cache_resource(show_spinner="Loading the model...")
def load_model():
    return pipeline("text-classification", model=MODEL)


classifier = load_model()

st.title("Customer Support Assistant")
st.write("Type a banking question. The model works out what you need, or passes you to a human if it isn't sure.")

with st.form("question"):
    message = st.text_input("Your message", placeholder="I lost my card yesterday, what should I do?", max_chars=300)
    submitted = st.form_submit_button("Send")

if submitted and message.strip():
    answer = classifier(message, truncation=True)[0]
    category = answer["label"].replace("_", " ").capitalize()

    if answer["score"] >= LIMIT:
        st.success(f"Category: {category}")
    else:
        st.warning("Not sure, sending this to a human")
        st.write(f"Best guess: {category}")

    st.write(f"The model is {answer['score']:.0%} sure. It needs at least {LIMIT:.0%} to answer.")

st.caption("Fine-tuned DistilBERT, 77 banking categories. A student project, not a real bank. Please don't enter personal or card details.")
