import streamlit as st
from main import run_code_review  # Importing our logic from the backend

# Configure the Streamlit page layout
st.set_page_config(
    page_title="AI Code Reviewer", 
    page_icon="🐍", 
    layout="wide" # Using wide mode to show errors and fixed code side-by-side
)

# Header Section
st.title("🤖 AI Code Review Feedback Generator")
st.markdown("Automate your code reviews using LLMs and structured data parsing.")

# Input Section
st.subheader("📥 Input")
code_input = st.text_area(
    "Paste your Python code here:", 
    height=250, 
)

# Execution Logic
if st.button("🔍 Run Full Review"):
    if not code_input.strip():
        st.warning("Please provide some code to analyze.")
    else:
        # Spinner shows the user that the AI is thinking
        with st.spinner("Analyzing code structure and logic..."):
            
            # Call the backend function from main.py
            report = run_code_review(code_input)
            
            st.divider()
            
            # --- Results Display ---
            # Using columns to create a professional dashboard feel
            col_feedback, col_code = st.columns([1, 1.2])
            
            with col_feedback:
                st.subheader("❌ Identified Errors")
                # Loop through the list of errors provided by the Pydantic parser
                if report["detailed_errors"]:
                    for error in report["detailed_errors"]:
                        st.error(error)
                else:
                    st.success("No syntax or logic errors found! ✅")
                
                st.subheader("💡 Suggestions")
                for suggestion in report["improvement_suggestions"]:
                    st.info(suggestion)
            
            with col_code:
                st.subheader("✅ Corrected Code")
                # Display the fixed code in a syntax-highlighted block
                st.code(report["fixed_code"], language="python")
                
                # Metadata metrics
                st.metric("Overall Code Quality", report["code_quality_level"])
                st.markdown(f"**Summary:** {report['review_summary']}")

# Sidebar providing technical context to the user
with st.sidebar:
    st.header("Technical Overview")
    st.write("**Model:** Llama-3.1 via Groq")
    st.write("**Orchestration:** LangChain")
    st.write("**Parsing:** Pydantic Output Parser")
    st.markdown("---")
    st.caption("This tool uses **Zero-Shot** logic and **Role-Based** prompting to simulate a Senior Developer review.")