import streamlit as st

KPI_PLACEHOLDERS = ["Toplam Gelir", "Satış Adedi", "Ortalama Sepet", "Kritik Stok"]


def render():
    st.title("Dashboard")
    st.caption("İşletmenin genel performansına tek bakışta özet")

    columns = st.columns(len(KPI_PLACEHOLDERS))
    for column, label in zip(columns, KPI_PLACEHOLDERS):
        with column.container(border=True):
            st.metric(label, "—")

    left, right = st.columns([2, 1])
    with left.container(border=True, height=320):
        st.markdown("**Gelir trendi**")
        st.caption("Satış verisi bağlandığında burada gösterilecek.")
    with right.container(border=True, height=320):
        st.markdown("**Kategori dağılımı**")
        st.caption("Satış verisi bağlandığında burada gösterilecek.")
