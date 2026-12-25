import streamlit as st


def render():
    st.title("AI Asistan")
    st.caption("Satış ve stok verilerine doğal dille soru sorun")
    st.info("Claude API entegrasyonu hazır olduğunda bu sayfada sohbet edebileceksiniz.",
            icon=":material/construction:")
    st.chat_input("Örn. Bu ay en çok gelir getiren kategori hangisi?", disabled=True)
