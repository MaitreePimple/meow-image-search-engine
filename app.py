import streamlit as st
from model import load_dataset, extract_features, find_similar
import tempfile

st.set_page_config(page_title="🐾Meow Search Engine", layout="wide")

# 🎨 FUN STYLE
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fef9f9, #eef7ff);
}

/* Title */
.title {
    text-align: center;
    font-size: 50px;
    font-weight: 800;
    color: #ff6b6b;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #555;
    margin-bottom: 20px;
}

/* Upload box */
.upload-box {
    background: pink;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    text-align: center;
}

/* Image cards */
.card {
    background: pink;
    padding: 10px;
    border-radius: 12px;
    box-shadow: 0 5px 12px rgba(0,0,0,0.1);
    transition: transform 0.2s ease;
}
.card:hover {
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

# 🐱 HEADER
st.markdown("<div class='title'>🐾 Meow Search Engine</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload a cat & find its twins 😺✨</div>", unsafe_allow_html=True)

# 🐾 CUTE CAT ANIMATION
st.image(
    "https://media.tenor.com/TS7aSPWwXJ4AAAAi/capoo-waiting.gif",
    width=120
)

# Load dataset
@st.cache_data
def load_data():
    return load_dataset("images")

image_paths, features_list = load_data()

# Upload
st.markdown("<div class='upload-box'>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("📤 Upload your cat image", type=["jpg"])
st.markdown("</div>", unsafe_allow_html=True)

if uploaded_file:
    # 🖼️ SHOW QUERY BIG (TOP)
    st.markdown("### 🐱 Your Cat")
    st.image(uploaded_file, width=300)

    # Save temp
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        temp.write(uploaded_file.read())
        temp_path = temp.name

    # Extract + Search
    query_features = extract_features(temp_path)
    results = find_similar(query_features, features_list, image_paths)

    # 🔍 RESULTS BELOW
    st.markdown("### 😺 Similar Cats")

    cols = st.columns(5)

    for i, (path, score) in enumerate(results):
        with cols[i]:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.image(path, use_container_width=True)
            st.caption(f"💖 {score:.2f}")
            st.markdown("</div>", unsafe_allow_html=True)

else:
    st.markdown(
    "<p style='text-align:center; font-size:18px; color:black;'>👆 Upload a image to begin 🐾</p>",
    unsafe_allow_html=True
)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Made with 🐱 + ❤️</p>",
    unsafe_allow_html=True
)
