import streamlit as st
import pandas as pd
from agent import create_agent, ask_agent, generate_chart

# ─── Page Setup ───────────────────────────────────────────────
st.set_page_config(
    page_title="StatBot Pro",
    page_icon="🤖",
    layout="wide"
)

# ─── Header ───────────────────────────────────────────────────
st.title("🤖 StatBot Pro")
st.subheader("Autonomous CSV Data Analyst Agent")
st.markdown("Upload any CSV file and ask questions in plain English!")
st.divider()

# ─── File Upload Section ───────────────────────────────────────
st.header("📂 Step 1: Upload Your CSV File")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Upload any CSV or Excel-exported CSV file"
)

if uploaded_file is not None:
    # Read the CSV
    df = pd.read_csv(uploaded_file)

    # Show the data
    st.success(f"✅ File uploaded! Found {df.shape[0]} rows and {df.shape[1]} columns.")

    with st.expander("👀 Preview Your Data (click to expand)"):
        st.dataframe(df, use_container_width=True)

    with st.expander("📊 Basic Data Info"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Rows", df.shape[0])
        with col2:
            st.metric("Total Columns", df.shape[1])
        with col3:
            st.metric("Missing Values", df.isnull().sum().sum())
        st.write("**Column Names:**", list(df.columns))

    st.divider()

    # ─── AI Question Section ───────────────────────────────────
    st.header("💬 Step 2: Ask Your Question")

    # Some example questions
    st.markdown("**💡 Example questions you can ask:**")
    examples = [
        "How many rows are in this dataset?",
        "What is the average value of each column?",
        "Which row has the highest value?",
        "Show me the summary statistics",
        "What are the column names and their data types?"
    ]
    for ex in examples:
        st.markdown(f"- *{ex}*")

    # Question input box
    question = st.text_input(
        "Type your question here:",
        placeholder="e.g. What is the total sales amount?"
    )

    if st.button("🔍 Ask StatBot", type="primary"):
        if question.strip() == "":
            st.warning("⚠️ Please type a question first!")
        else:
            with st.spinner("🤖 StatBot is thinking..."):
                # Create the agent
                agent = create_agent(df)
                # Get the answer
                answer = ask_agent(agent, question)

            st.success("✅ Answer ready!")
            st.markdown("### 🤖 StatBot's Answer:")
            st.info(answer)

    st.divider()

    # ─── Chart Section ────────────────────────────────────────
    st.header("📈 Step 3: Generate a Chart (Optional)")

    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    all_cols = df.columns.tolist()

    if len(numeric_cols) == 0:
        st.warning("⚠️ No numeric columns found for charting.")
    else:
        col1, col2, col3 = st.columns(3)

        with col1:
            x_col = st.selectbox("X Axis (Category)", all_cols)
        with col2:
            y_col = st.selectbox("Y Axis (Number)", numeric_cols)
        with col3:
            chart_type = st.selectbox("Chart Type", ["bar", "line", "scatter"])

        if st.button("📊 Generate Chart", type="secondary"):
            with st.spinner("Generating chart..."):
                fig = generate_chart(df, x_col, y_col, chart_type)

            if fig:
                st.pyplot(fig)
                st.success("✅ Chart generated!")
            else:
                st.error("❌ Could not generate chart. Try different columns.")

else:
    # Show when no file is uploaded yet
    st.info("👆 Please upload a CSV file to get started!")
    st.markdown("""
    ### What can StatBot Pro do?
    - 📂 **Read any CSV file** you upload
    - 🤖 **Answer questions** about your data in plain English
    - 📊 **Generate charts** from your data
    - 🧠 **Powered by OpenAI GPT** — no coding needed!
    """)