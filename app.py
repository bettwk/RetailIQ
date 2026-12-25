import streamlit as st

from views import assistant, dashboard, forecast, inventory, products, reports, sales

APP_NAME = "RetailIQ"
APP_TAGLINE = "Satış ve stok analiz platformu"

st.set_page_config(
    page_title=APP_NAME,
    page_icon=":material/insights:",
    layout="wide",
    initial_sidebar_state="expanded",
)

pages = {
    "Genel Bakış": [
        st.Page(dashboard.render, title="Dashboard", icon=":material/dashboard:",
                url_path="dashboard", default=True),
    ],
    "Analiz": [
        st.Page(sales.render, title="Satışlar", icon=":material/point_of_sale:",
                url_path="sales"),
        st.Page(products.render, title="Ürünler", icon=":material/category:",
                url_path="products"),
        st.Page(inventory.render, title="Stok", icon=":material/inventory_2:",
                url_path="inventory"),
        st.Page(forecast.render, title="Tahmin", icon=":material/trending_up:",
                url_path="forecast"),
    ],
    "Araçlar": [
        st.Page(assistant.render, title="AI Asistan", icon=":material/smart_toy:",
                url_path="assistant"),
        st.Page(reports.render, title="Raporlar", icon=":material/description:",
                url_path="reports"),
    ],
}

navigation = st.navigation(pages)

with st.sidebar:
    st.markdown(f"### :material/insights: {APP_NAME}")
    st.caption(APP_TAGLINE)

navigation.run()
