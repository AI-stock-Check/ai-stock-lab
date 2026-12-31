import streamlit as st

st.set_page_config(
    page_title="Supercuan Detailed Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Supercuan AI Detailed Analysis")

if "selected_ticker" not in st.session_state:
    st.warning("Belum ada ticker yang dipilih.")
    if st.button("Kembali ke Analysis"):
        st.switch_page("pages/2_Analysis.py")
    st.stop()

ticker = st.session_state["selected_ticker"]
market = st.session_state["selected_market"]

st.subheader(f"Detailed Analysis: {ticker}")
st.caption(f"Market: {market}")

st.info("Detailed scoring analysis akan ditampilkan di halaman ini.")

if st.button("⬅ Kembali ke Analysis"):
    st.switch_page("pages/2_Analysis.py")
