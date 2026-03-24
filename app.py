import streamlit as st

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="HERO Learning App", layout="wide")

# =========================
# CUSTOM CSS (Yellow + White Theme)
# =========================
st.markdown("""
<style>
body {
    background-color: #FFFDF5;  /* dominan putih soft */
}
.main {
    background-color: #FFFDF5;
}
.card {
    padding: 15px;
    border-radius: 15px;
    color: black;
    text-align: center;
    font-weight: bold;
}
.video-box {
    background-color: black;
    height: 120px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    color: white;
    font-size: 30px;
}
.lock {
    font-size: 20px;
}
.stSidebar {
    background-color: #FFD966;  /* sidebar kuning telur */
}
.stButton>button {
    background-color: #FFD966;
    color: black;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================
st.sidebar.image("logo.png", width=120)  # logo di sidebar
st.sidebar.title("HERO 🚀")
page = st.sidebar.radio("Menu", ["Home", "Video Learning", "Virtual Lab", "Score Page"])

# =========================
# USER HEADER
# =========================
def user_header():
    col1, col2 = st.columns([5, 1])
    with col1:
        st.write("**Kurni Ramadhani | Kelas 1 SMA**")
    with col2:
        st.write("🔔 ⚙️")

# =========================
# HOME PAGE
# =========================
if page == "Home":
    user_header()
    st.title("Welcome to HERO 🧠✨")
    st.subheader("📚 Recommended Learning Videos")

    subjects = {
        "Physics": "#FDE2A7",    # kuning lembut
        "Chemistry": "#B4F8C8",  # hijau soft
        "Biology": "#FFB7C5",    # pink soft
        "Math": "#A7C7E7"         # biru soft
    }

    for subject, bg_color in subjects.items():
        st.markdown(f"### {subject}")
        cols = st.columns(4)
        for i, col in enumerate(cols):
            with col:
                st.markdown(f"""
                <div class='card' style='background-color:{bg_color}'>
                    <div class='video-box'>▶</div>
                    Video {i+1} - {subject} Concept
                </div>
                """, unsafe_allow_html=True)

# =========================
# VIDEO LEARNING
# =========================
elif page == "Video Learning":
    user_header()
    st.title("📚 Physics Learning Journey")
    st.write("Belajar itu proses, bukan hasil instan. Terus maju dan pahami setiap konsep ✨")
    st.write("Kamu tidak harus sempurna, cukup konsisten 🚀")

    st.subheader("🎬 Part 1 (Unlocked)")
    st.video("https://www.youtube.com/watch?v=3o8v6c6l3X8")

    st.subheader("🔒 Part 2")
    st.info("Selesaikan Part 1 untuk membuka video ini")

    st.subheader("🔒 Part 3")
    st.info("Selesaikan Part sebelumnya")

    st.subheader("🔒 Part 4")
    st.info("Selesaikan semua checkpoint sebelumnya")

# =========================
# VIRTUAL LAB
# =========================
elif page == "Virtual Lab":
    user_header()
    st.title("🔬 Virtual Laboratory")
    subject = st.selectbox("Choose Subject", ["Physics", "Chemistry", "Biology", "Math"])
    st.subheader(f"{subject} Simulation")

    if subject == "Physics":
        force = st.slider("Force (N)", 0, 100, 50)
        mass = st.slider("Mass (kg)", 1, 10, 5)
        st.write(f"Acceleration ≈ {force/mass:.2f} m/s²")
    elif subject == "Chemistry":
        temp = st.slider("Temperature (°C)", 0, 100, 25)
        st.write("Semakin tinggi suhu → reaksi makin cepat")
    elif subject == "Biology":
        light = st.slider("Light Intensity", 0, 100, 50)
        st.write("Fotosintesis meningkat dengan cahaya")
    elif subject == "Math":
        x = st.slider("Value of x", 0, 10, 5)
        st.write(f"y = x² → {x**2}")

    st.subheader("📄 Worksheet (LKS)")
    st.text_input("1. Apa yang kamu amati?")
    st.text_input("2. Jelaskan konsepnya")
    st.text_area("3. Kesimpulan")

# =========================
# SCORE PAGE
# =========================
elif page == "Score Page":
    user_header()
    st.title("📊 Your Learning Progress")
    st.write("Setiap langkah kecil adalah kemajuan besar 🚀")
    st.write("Terus belajar, kamu sedang berkembang ✨")

    scores = {"Math": 85, "Physics": 78, "Chemistry": 90, "Biology": 88}
    st.bar_chart(scores)

    st.subheader("Detail Nilai")
    for subject, score in scores.items():
        if score >= 85:
            indikator = "🟢 Sangat Baik"
        elif score >= 70:
            indikator = "🟡 Cukup"
        else:
            indikator = "🔴 Perlu Perbaikan"
        st.write(f"{subject}: {score} ({indikator})")