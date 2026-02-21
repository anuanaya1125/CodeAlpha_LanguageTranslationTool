import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌐 Language Translation Tool")

text = st.text_area("Enter text to translate:")
target_lang = st.text_input("Target language code (e.g., 'en', 'fr', 'ur')")

if st.button("Translate"):
    if text and target_lang:
        try:
            translation = GoogleTranslator(source='auto', target=target_lang).translate(text)
            st.success(translation)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.error("Please enter text and target language code")