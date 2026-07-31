import streamlit as st
from mistralai.client import Mistral
import os

st.set_page_config(page_title="ChatJohn", page_icon="👾​")
st.title("👾​ ChatJohn")
st.caption("Assistant IA sur l'économie mondiale")

api_key = os.environ.get("MISTRAL_API_KEY")
client = Mistral(api_key=api_key)

# Initialiser historique du chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# affichage de l'historique du chat apres la renitiallement de site    
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])    

question = st.chat_input("Pose ta question :")


if question:
    try:
        reponse = client.chat.complete(
            model="mistral-small-latest",
            messages =[{"role": "system", "content": "tu es une ia qui repond uniquement a des question lie a l'economie, l'inflation, la dette, les politiques economique.si on une question sort de se cardre repond poliment desole mais je suis specialise uniquement en question economique"}] +
                      st.session_state.messages + 
                      [{"role": "user", "content" : question}]
        )
        # affichage du message de l'utilisateur
        st.chat_message("user").markdown(question)
        # ajout du message de l'utilisateur dans l'historique
        st.session_state.messages.append({"role": "user", "content": question})
        # affichage de la reponse de chatJohn
        reponse = reponse.choices[0].message.content
        with st.chat_message("assistant"):
           st.markdown(reponse)
        # ajout de la reponse de chatJohn dans l'historique
        st.session_state.messages.append({"role": "assistant", "content": reponse})
    except Exception as e:
        st.error("Oops une erreur est survenue")    
        

