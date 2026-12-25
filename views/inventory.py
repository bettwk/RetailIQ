import streamlit as st


def render():
    st.title("Stok")
    st.caption("Stok seviyeleri, kritik ürünler ve yeniden sipariş önerileri")
    st.info("Stok analizi servisleri hazır olduğunda bu sayfada gösterilecek.",
            icon=":material/construction:")
