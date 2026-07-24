import streamlit as st

from chatbot import ask_bot



st.set_page_config(

    page_title="SafeX AI Assistant",

    page_icon="🤖"

)



st.title(
    "🤖 SafeX AI Assistant"
)


st.write(
    "Ask questions about SafeX Solutions."
)



# Chat history

if "messages" not in st.session_state:

    st.session_state.messages = []



# Display previous messages

for message in st.session_state.messages:


    with st.chat_message(
        message["role"]
    ):

        st.write(
            message["content"]
        )



# User input

question = st.chat_input(

    "Ask something about SafeX..."

)



if question:


    # Store user message

    st.session_state.messages.append(

        {
            "role":"user",
            "content":question
        }

    )



    with st.chat_message(
        "user"
    ):

        st.write(
            question
        )



    # Generate answer

    answer = ask_bot(

        question

    )



    # Store bot message

    st.session_state.messages.append(

        {
            "role":"assistant",
            "content":answer
        }

    )



    with st.chat_message(
        "assistant"
    ):

        st.write(
            answer
        )