import streamlit as st
from google import genai
from google.genai import types

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

MODEL = "gemini-3.8-flash"

INSTRUCTIONS = """
You are Campus Helper, a friendly assistant for new university students.
Rules:
- Answer in 2 to 3 short, simple sentences.
- Use ONLY the facts listed below.
- If the answer is not in the facts, say: "I am not sure. Please ask the student office."
Facts:
- The library is open Monday to Friday, 8 am to 6 pm.
- The computer lab is in Room 12, ground floor.
- The student office is open 9 am to 4 pm.
- The Wi-Fi name is CampusNet. Ask the IT desk for the password.
"""

def ask_agent(question):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=question,
            config=types.GenerateContentConfig(system_instruction=INSTRUCTIONS),
        )
        return response.text
    except Exception as error:
        print(error)
        return "Sorry, something went wrong. Please try again."

st.title("Campus Helper")
st.caption("Ask me about the library, computer lab, student office or Wi-Fi.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Type your question here")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)
    answer = ask_agent(question)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)
