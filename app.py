
import streamlit as st
import time

st.set_page_config(page_title="Terima Kasih", page_icon="🎁")

if "opened" not in st.session_state:
    st.session_state.opened=False

st.title("❤️ Selamat Datang ❤️")
st.write("Tekan tombol di bawah untuk membuka hadiah.")

if not st.session_state.opened:
    if st.button("🎁 Buka Hadiah", use_container_width=True):
        with st.spinner("Menyiapkan hadiah..."):
            time.sleep(2)
        st.session_state.opened=True
        st.rerun()
else:
    st.balloons()
    st.markdown("## 💝 Terima kasih atas hadiahnya 💝")
    st.markdown("### ❤️ Dari Ghiyan ❤️")
    st.markdown("""
❤️ ❤️ ❤️

Semoga hadiah ini membawa kebahagiaan, senyuman,
dan menjadi kenangan yang indah.

(づ￣ ³￣)づ
""")
    if st.button("🔄 Lihat Lagi"):
        st.session_state.opened=False
        st.rerun()
