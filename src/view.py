import streamlit as st
from requests.exceptions import RequestException

from model import DictionaryWord, WordType
from voicevox import VoicevoxCommunicator


def start(voicevox: VoicevoxCommunicator):
    st.set_page_config(
        page_title="User dictionary editor for Voicevox",
        layout="centered",
    )
    st.title("User dictonary editor for Voicevox")

    st.subheader("Word parameters")

    surface = st.text_input("Surface :red[*]")
    pronunciation = st.text_input("Pronunciation :red[*]")

    col1, col2, col3 = st.columns(3)
    with col1:
        accent_type = st.number_input(
            "accent",
            min_value=0,
            max_value=len(pronunciation),
            value=0,
            step=1,
        )
    with col2:
        word_type: WordType = st.selectbox(
            "word_type",
            options=list(WordType),
            format_func=lambda wt: wt.value,
        )
    with col3:
        priority = st.slider("priority", min_value=0, max_value=9, step=1, value=5)

    st.divider()

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        register_btn = st.button(
            "Register",
            type="primary",
            use_container_width=True,
            disabled=not (surface.strip() and pronunciation.strip()),
        )
    with btn_col2:
        test_btn = st.button(
            "Test play",
            use_container_width=True,
            disabled=not surface.strip(),
        )

    if register_btn:
        try:
            voicevox.add_word(
                DictionaryWord(
                    surface=surface,
                    pronunciation=pronunciation,
                    accent_type=accent_type,
                    word_type=word_type,
                    priority=priority,
                )
            )
        except RequestException as e:
            st.error(f"Failed to register word: {e}")
    if test_btn:
        with st.spinner("Generating..."):
            try:
                wav = voicevox.synthesis(surface, 2)
                st.audio(wav, format="audio/wav", autoplay=True)
            except RequestException as e:
                st.error(f"Failed to synthesis voice: {e}")
