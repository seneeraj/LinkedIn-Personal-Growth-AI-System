import streamlit as st
from utils import extract_text_from_pdf, ask_ai
import prompts

# ---------------- CONFIG ----------------
st.set_page_config(page_title="LinkedIn Growth AI", layout="wide")

st.title("🚀 LinkedIn Personal Growth AI System")

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

if "optimized" not in st.session_state:
    st.session_state.optimized = None

if "carousel" not in st.session_state:
    st.session_state.carousel = None

if "score" not in st.session_state:
    st.session_state.score = None

if "branding" not in st.session_state:
    st.session_state.branding = None

# ================= SIDEBAR =================
st.sidebar.header("⚙️ Settings & Inputs")

mode = st.sidebar.radio(
    "🔧 Mode",
    ["Local LLM (Free)", "User API Key", "Developer Mode"]
)

user_api_key = None
model_choice = "gpt-4o-mini"

if mode == "User API Key":
    user_api_key = st.sidebar.text_input("🔑 OpenAI API Key", type="password")

if mode != "Local LLM (Free)":
    model_choice = st.sidebar.selectbox(
        "🤖 Model",
        ["gpt-4o-mini", "gpt-4o"]
    )

uploaded_file = st.sidebar.file_uploader("📄 Upload Resume", type="pdf")
linkedin_url = st.sidebar.text_input("🔗 LinkedIn URL")

generate = st.sidebar.button("✨ Generate")
clear = st.sidebar.button("🗑 Clear Results")

# Clear session
if clear:
    st.session_state.clear()
    st.rerun()

# ================= MAIN TABS =================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Output",
    "🎠 Carousel",
    "📥 Download",
    "🧠 History"
])

# ================= GENERATE =================
if generate:

    if not uploaded_file or not linkedin_url:
        st.warning("⚠️ Please upload resume and enter LinkedIn URL")
        st.stop()

    if mode == "User API Key" and not user_api_key:
        st.warning("⚠️ Please enter API key")
        st.stop()

    with st.spinner("🔍 Generating AI content..."):

        try:
            resume_text = extract_text_from_pdf(uploaded_file)

            # -------- AI FLOW --------
            positioning = ask_ai(
                prompts.positioning_prompt(resume_text, linkedin_url),
                mode, user_api_key, model_choice
            )

            ideas = ask_ai(
                prompts.content_ideas_prompt(positioning, positioning),
                mode, user_api_key, model_choice
            )

            post = ask_ai(
                prompts.post_prompt(ideas, positioning),
                mode, user_api_key, model_choice
            )

            optimized = ask_ai(
                prompts.optimize_prompt(post),
                mode, user_api_key, model_choice
            )

            branding = ask_ai(
                prompts.branding_prompt(post),
                mode, user_api_key, model_choice
            )

            # -------- SCORE --------
            score_prompt = f"""
            Score this LinkedIn post (0-100) based on:
            Hook strength, clarity, engagement.

            Post:
            {optimized}
            """
            score = ask_ai(score_prompt, mode, user_api_key, model_choice)

            # -------- CAROUSEL --------
            carousel_prompt = f"""
            Convert this into LinkedIn carousel slides.

            Post:
            {optimized}
            """
            carousel = ask_ai(carousel_prompt, mode, user_api_key, model_choice)

            # -------- SAVE STATE --------
            st.session_state.optimized = optimized
            st.session_state.carousel = carousel
            st.session_state.score = score
            st.session_state.branding = branding

            st.session_state.history.append({
                "post": optimized,
                "score": score
            })

            st.success("✅ Content generated successfully!")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# ================= TAB 1: OUTPUT =================
with tab1:
    if st.session_state.optimized:
        st.subheader("⚡ Final Post")
        st.write(st.session_state.optimized)

        st.code(st.session_state.optimized)

        st.subheader("🎯 Score")
        st.success(st.session_state.score)

        st.subheader("🧠 Branding Versions")
        st.write(st.session_state.branding)
    else:
        st.info("👉 Generate content from sidebar")

# ================= TAB 2: CAROUSEL =================
with tab2:
    if st.session_state.carousel:
        st.subheader("🎠 Carousel Content")
        st.write(st.session_state.carousel)
    else:
        st.info("👉 Generate content first")

# ================= TAB 3: DOWNLOAD =================
with tab3:
    if st.session_state.optimized:

        st.download_button(
            "📥 Download Post",
            st.session_state.optimized,
            file_name="linkedin_post.txt",
            mime="text/plain"
        )

        st.download_button(
            "📥 Download Carousel",
            st.session_state.carousel,
            file_name="carousel.txt",
            mime="text/plain"
        )

    else:
        st.info("👉 Nothing to download yet")

# ================= TAB 4: HISTORY =================
with tab4:
    st.subheader("🧠 Past Generated Posts")

    if st.session_state.history:
        for i, item in enumerate(st.session_state.history[::-1]):
            st.write(f"### Post {i+1}")
            st.write(item["post"])
            st.info(item["score"])
            st.markdown("---")
    else:
        st.info("No history yet.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("💡 Hybrid AI System: Local (Ollama) + OpenAI")