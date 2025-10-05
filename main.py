import streamlit as st
import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

N8N_TRIGGER_URL = os.getenv("N8N_TRIGGER_URL")
GOOGLE_SHEET_URL = os.getenv("GOOGLE_SHEET_URL")  # Your Google Sheet URL
CONTACT_EMAIL = os.getenv("CONTACT_EMAIL")  # My Email. Free to contact me :)


# --- Streamlit Page Configuration
st.set_page_config(
    page_title="AI-Powered Price Optimizer&Agent for Shopify",
    page_icon="🚀",
    layout="centered",  # 'wide' or 'centered'
    initial_sidebar_state="collapsed"  # 'expanded' or 'collapsed'
)

# --- Custom CSS for Styling  ---
st.markdown("""
    <style>
        /* CRITICAL: Targets the content container and removes the default top padding */
        div.block-container {
            padding-top: 1rem; /* Üst boşluğu minimuma indirir (varsayılan 5-6rem'den azaltır) */
            padding-bottom: 0rem;
        }

        .main-header {
            font-size: 3em;
            color: #4CAF50; /* Yeşil */
            text-align: center;
            margin-bottom: 0.5em;
        }
        .subheader {
            font-size: 1.5em;
            color: #555555;
            text-align: center;
            margin-bottom: 2em;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            font-size: 1.2em;
            padding: 0.8em 1.5em;
            border-radius: 0.5em;
            border: none;
            transition: all 0.2s ease-in-out;
            margin: 1em 0;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #45a049;
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        .stSuccess, .stError, .stWarning, .stInfo {
            font-size: 1.1em;
            padding: 1em;
            border-radius: 0.5em;
            margin-top: 1em;
        }
        .stDownloadButton > button {
            background-color: #2196F3; /* Mavi */
            color: white;
        }
        .stDownloadButton > button:hover {
            background-color: #0b7dda;
        }
        .footer {
            text-align: center;
            margin-top: 3em;
            color: #888888;
            font-size: 0.9em;
        }
    </style>
""", unsafe_allow_html=True)

# --- Header Section  ---
st.markdown('<p class="main-header">🚀 AI-Powered Price Optimizer/Agent for Shopify</p>', unsafe_allow_html=True)
st.markdown(
    """
    <p style="font-size:30px; font-weight:800; color:white; margin-bottom:15px;">
        Leveraging AI to Fine-Tune your Shopify Product Pricing for Maximum Competitiveness and Profit.
    </p>
    """,
    unsafe_allow_html=True
)


# --- Explanation Section (Açıklama Bölümü) ---
st.write("""
Welcome to our cutting-edge AI-driven pricing analysis tool! This application orchestrates a powerful backend workflow:
1.  **Shopify Data Integration:** Fetches your latest product listings and current prices from Shopify.
2.  **Market Intelligence (Pinecone):** Compares your prices against comprehensive market data, competitor pricing, and cost structures stored in our Pinecone Vector Store.
3.  **Real-time Validation (SerpAPI):** Utilizes SerpAPI for live market research when Pinecone data is insufficient or outdated, ensuring up-to-the-minute accuracy.
4.  **AI-Driven Recommendation:** Our AI Agent, acting as an expert Financial Analyst, processes all this information, leverages a Calculator Tool for financial modeling, and determines optimal pricing strategies.
5.  **Google Sheets Reporting:** All final pricing recommendations, comparisons, and detailed justifications are meticulously recorded in a dedicated Google Sheet for your review and action.
""")

st.info(
    "💡 **Ready to Optimize?** Simply click the button below to initiate a comprehensive pricing analysis across your Shopify catalog.")

# --- Action Button (Aksiyon Butonu) ---
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("📈 Start AI Pricing Analysis"):
        with st.spinner('Initiating n8n Workflow and AI Analysis... This might take a moment.'):
            # Optional: Simulate network latency or processing time for better UX
            time.sleep(2)

            try:
                # Send POST request to n8n Webhook
                response = requests.post(N8N_TRIGGER_URL)

                if response.status_code == 200 or response.status_code == 202:
                    st.success("✅ Analysis Workflow Successfully Triggered!")
                    st.balloons()

                    st.markdown("---")
                    st.header("Results & Reporting")
                    st.warning(
                        "Your comprehensive pricing analysis is running **in the background**. All detailed recommendations and data are being meticulously saved to your dedicated Google Sheet.")

                    # Direct link to Google Sheet
                    if GOOGLE_SHEET_URL and GOOGLE_SHEET_URL != "YOUR_GOOGLE_SHEET_URL_HERE":
                        st.markdown(
                            f"**Access Your Full Report Here:** [📊 View Google Sheets Analysis]({GOOGLE_SHEET_URL})")
                    else:
                        st.info(
                            "Please configure the `GOOGLE_SHEET_URL` in the application code to access your reports directly.")

                    st.markdown("---")
                    st.info(
                        "You can close this page, the analysis will continue to run. Check your Google Sheet shortly!")

                else:
                    st.error(
                        f"❌ n8n Trigger Error: Server responded with status code {response.status_code}. Please check your n8n workflow and Webhook URL.")
                    st.json(response.json() if response.text else "No response body.")

            except requests.exceptions.RequestException as e:
                st.error(
                    f"🌐 Connection Error: Could not reach the n8n server. Please ensure n8n is running and the URL is correct. Error: {e}")

# --- Footer Section (Alt Kısım) ---
st.markdown("---")
st.markdown(
    f'<p class="footer">Developed as a portfolio project by [Yusuf Koray Can]. For support, contact <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>',
    unsafe_allow_html=True)


N8N_AGENT_URL = "https://yusufkoraycan.app.n8n.cloud/webhook/35eb2dc8-4e37-47bd-8ee6-81174074b912"

st.markdown("---")
st.header("🤖 Instant Pricing Consultant (Agent Query)")
st.info(
    "Ask quick questions about a single product or market trend. Agent provides instant answers using Pinecone and SerpAPI.")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input("Ask a question about pricing strategy, competitor prices or costs...")

if prompt:

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Agent is analyzing... (sending to n8n)"):
        try:

            payload = {"query": prompt}
            agent_response = requests.post(N8N_AGENT_URL, json=payload)

            if agent_response.status_code == 200:

                agent_text = agent_response.json().get('output', 'Error: Agent response not received.')


                with st.chat_message("assistant"):
                    st.text(agent_text)

                st.session_state.messages.append({"role": "assistant", "content": agent_text})
            else:
                st.error(f"Agent Connection Error: Status {agent_response.status_code}")

        except requests.exceptions.RequestException as e:
            st.error(f"Network Error: Agent Webhook could not be reached. Error: {e}")
