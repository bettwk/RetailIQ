import streamlit as st


def render():
    st.title("Tahmin")
    st.caption("Makine öğrenmesi ile gelecek dönem satış tahmini")
    st.info("Tahmin modeli hazır olduğunda bu sayfada gösterilecek.",
            icon=":material/construction:")
