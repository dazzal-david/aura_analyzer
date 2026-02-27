import streamlit as st
import pandas as pd
import plotly.express as px
import random
from openai import OpenAI

# Page config MUST be the first Streamlit command
st.set_page_config(page_title="The Aura Analyzer", page_icon="🔮", layout="wide")

# Futuristic UI styling
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #0a0a0f;
        color: #e0e0e0;
    }
    
    /* Headers with neon cyan glow */
    h1, h2, h3 {
        color: #00ffff !important;
        text-shadow: 0 0 8px rgba(0, 255, 255, 0.6);
        font-family: 'Courier New', Courier, monospace;
    }
    
    /* Dataframe styling */
    .stDataFrame {
        border: 1px solid #00ffff;
        border-radius: 8px;
        box-shadow: 0 0 10px rgba(0, 255, 255, 0.2);
    }
    
    /* Divider line */
    hr {
        border-color: #333333;
    }
    
    /* Verdict box */
    .stAlert {
        background-color: rgba(20, 20, 30, 0.8) !important;
        border: 1px solid #00ffff !important;
        color: #ffffff !important;
        box-shadow: 0 0 15px rgba(0, 255, 255, 0.3);
    }
</style>
""", unsafe_allow_html=True)

st.title("🔮 The Aura Analyzer: Personality Wrapped")
st.markdown("*Upload your favorite things and let AI judge your entire existence.*")

# --- Step 1: Data Upload ---
st.header("Step 1: Upload Your DNA (Favorites)")
st.markdown("Upload a CSV file with columns: `Category`, `Item`, `Rating_Out_Of_10`")

uploaded_file = st.file_uploader("Drop your CSV vibe here", type=["csv"])

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)
        st.success("File uploaded successfully!")
        st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error reading CSV: {e}")
        st.stop()

    # --- Step 2: The Data Science Visualization ---
    st.markdown("---")
    st.header("Step 2: Your Personality Stat Profile")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("### Analyzing your traits...")
        st.markdown("We've run your favorites through our highly scientific *vibes algorithm*.")
        
    with col2:
        # Dummy stats generation
        traits = ['Gamer Energy', 'Main Character Syndrome', 'Introvert Level', 'Foodie', 'Wanderlust']
        scores = [random.randint(30, 100) for _ in range(5)]
        
        stat_df = pd.DataFrame({
            'Trait': traits,
            'Score': scores
        })
        
        # Draw the Radar Chart using plotly
        fig = px.line_polar(stat_df, r='Score', theta='Trait', line_close=True,
                            template="plotly_dark",
                            color_discrete_sequence=['#00ffff'])
        fig.update_traces(fill='toself', fillcolor='rgba(0, 255, 255, 0.3)', line=dict(width=2))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], color='#666666', gridcolor='#333333'),
                angularaxis=dict(color='#e0e0e0', gridcolor='#333333')
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=40, r=40, t=20, b=20)
        )
        
        st.plotly_chart(fig, use_container_width=True)

    # --- Step 3: The AI Roast & Reading ---
    st.markdown("---")
    st.header("Step 3: The AI Roast & Aura Score")
    
    openrouter_api_key = st.text_input("Enter your OpenRouter API Key:", type="password", help="Get one at openrouter.ai")
    
    if st.button("🔮 Reveal My Aura", type="primary"):
        if not openrouter_api_key:
            st.warning("Please provide your OpenRouter API key so the AI can judge you!")
        else:
            with st.spinner("Processing your taste (and judging you silently)..."):
                try:
                    # Set up the OpenAI client to point to OpenRouter
                    client = OpenAI(
                        base_url="https://openrouter.ai/api/v1",
                        api_key=openrouter_api_key,
                    )
                    
                    system_prompt = """You are a highly judgmental, witty psychologist and pop-culture expert. Read the user's favorite things. 
                    Give them an Overall Aura Score out of 10,000. 
                    Give them 3 brutal Red Flags and 3 Green Flags based on their tastes. 
                    Finally, write a 3-sentence summary of what their exact college stereotype is using Gen-Z slang."""
                    
                    user_data = df.to_string(index=False)
                    
                    # You can change the model here if you want to use a specific model from OpenRouter
                    completion = client.chat.completions.create(
                        model="openai/gpt-4o-mini", 
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": f"Here are my favorite things:\n{user_data}"}
                        ]
                    )
                    
                    roast = completion.choices[0].message.content
                    
                    st.markdown("### The Verdict")
                    st.info(roast)
                    
                except Exception as e:
                    st.error(f"The cosmic connection failed: {e}")
