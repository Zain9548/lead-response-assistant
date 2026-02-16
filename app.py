import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# ✅ Updated Model (Correct Format)
model = genai.GenerativeModel("models/gemini-3-flash-preview")


# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Lead Response Assistant (Gemini)",
    page_icon="💬",
    layout="centered"
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
.main-title {
    font-size: 32px;
    font-weight: 800;
    color: white;
    margin-bottom: 5px;
    text-align: center;
}
.sub-title {
    font-size: 15px;
    color: #cbd5e1;
    text-align: center;
    margin-bottom: 25px;
}
.card {
    background: #111827;
    border: 1px solid #1f2937;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown('<div class="main-title">💬 Lead Response Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Gemini API based assistant that generates safe, professional customer replies.</div>', unsafe_allow_html=True)

# -------------------- PROMPTS --------------------
RESPONSE_PROMPT = """
You are a professional customer support assistant.

TASK:
Read the customer enquiry and generate a helpful reply.

RULES:
- Understand the intent properly.
- Acknowledge the issue.
- Ask relevant follow-up questions.
- Provide safe next steps.
- Avoid hallucinations.
- Avoid false promises.
- Use simple, natural and human language.
- Do not use heavy technical jargon.
- If information is missing, ask questions instead of assuming.

OUTPUT FORMAT:
Subject: (one line)

Hello,

1) Acknowledgement (1-2 lines)
2) Possible explanation (without claiming certainty)
3) Follow-up questions (bullet points)
4) Safe next steps (bullet points)
5) Next action recommendation

Regards,
Support Team
"""

VALIDATION_PROMPT = """
You are an AI Quality Checker.

TASK:
Improve the reply by removing:
- hallucinations
- fake guarantees
- assumptions
- overconfident statements

Make it safe, professional, and client-friendly.

Return ONLY the final improved reply.
"""

# -------------------- FUNCTION --------------------
def generate_text(prompt, user_input):
    full_prompt = prompt + "\n\nCustomer Enquiry:\n" + user_input
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"❌ Error: {str(e)}"


# -------------------- UI INPUT --------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

customer_message = st.text_area(
    "📩 Customer Enquiry",
    placeholder="Example: Hi, I am getting damp patches on my bedroom wall after rains. What should I do?",
    height=180
)

generate_btn = st.button("🚀 Generate Final Reply", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------------------- OUTPUT --------------------
if generate_btn:

    if not GEMINI_API_KEY:
        st.error("❌ GEMINI_API_KEY not found. Please set it in .env file.")
    elif customer_message.strip() == "":
        st.warning("⚠️ Please enter customer enquiry first.")
    else:
        with st.spinner("✍️ Generating reply..."):
            draft_reply = generate_text(RESPONSE_PROMPT, customer_message)

        with st.spinner("✅ Validating reply (no hallucination)..."):
            final_reply = generate_text(VALIDATION_PROMPT, draft_reply)

        st.markdown("## ✅ Final Reply (Client Ready)")
        st.text_area("Final Reply", final_reply, height=320)

        st.download_button(
            label="⬇️ Download Reply as TXT",
            data=final_reply,
            file_name="final_reply.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.success("🎉 Reply Generated Successfully!")
