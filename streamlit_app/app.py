"""Streamlit UI for LawMind AI 2.0"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator import LawMindOrchestrator
from loguru import logger
import json

# Page config
st.set_page_config(
    page_title="LawMind AI 2.0",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = LawMindOrchestrator()
    st.session_state.chat_history = []
    st.session_state.session_id = "default"

# Sidebar
with st.sidebar:
    st.title("⚖️ LawMind AI 2.0")
    st.markdown("---")
    
    # Role selector
    role = st.selectbox(
        "Select Your Role",
        ["public", "student", "lawyer", "police", "judge"],
        help="Choose your role for tailored explanations"
    )
    
    st.markdown("---")
    
    # Document upload
    st.subheader("📄 Upload Document")
    uploaded_file = st.file_uploader(
        "Upload Legal PDF",
        type=["pdf"],
        help="Upload FIR, Judgment, Act, or other legal document"
    )
    
    if uploaded_file and st.button("Process Document"):
        with st.spinner("Processing document..."):
            # Save uploaded file
            save_path = Path("data/uploads") / uploaded_file.name
            save_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Process document
            result = st.session_state.orchestrator.process_document(
                str(save_path),
                uploaded_file.name
            )
            
            if result["status"] == "success":
                st.success(f"✅ Document processed: {result['document_type']}")
                st.json(result)
            else:
                st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
    
    st.markdown("---")
    
    # Workflow selector
    st.subheader("🔄 Quick Workflows")
    workflow = st.selectbox(
        "Select Workflow",
        ["analyze_fir", "prepare_bail_argument", "irac_breakdown", "compare_sections", "police_procedure"]
    )
    
    st.markdown("---")
    
    # Metrics
    if st.button("📊 Show Metrics"):
        metrics = st.session_state.orchestrator.get_metrics()
        st.json(metrics)

# Main content
st.title("⚖️ LawMind AI 2.0 - Legal Intelligence System")
st.markdown("Ask legal questions, analyze documents, and get role-based explanations")

# Chat interface
st.subheader("💬 Chat Interface")

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask a legal question..."):
    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Process query
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = st.session_state.orchestrator.query(
                query=prompt,
                role=role,
                session_id=st.session_state.session_id,
                use_memory=True
            )
            
            if result["status"] == "success":
                response = result["explanation"]
                st.markdown(response)
                
                # Show analysis in expander
                with st.expander("🔍 Detailed Analysis"):
                    st.json(result["analysis"])
                
                # Add assistant message
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response
                })
            else:
                error_msg = f"❌ Error: {result.get('error', 'Unknown error')}"
                st.error(error_msg)
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_msg
                })

# Tabs for additional features
tab1, tab2, tab3 = st.tabs(["📚 Knowledge Graph", "📊 Analytics", "ℹ️ About"])

with tab1:
    st.subheader("Knowledge Graph")
    st.info("Knowledge graph visualization coming soon...")
    
    if st.button("Show Session Context"):
        context = st.session_state.orchestrator.get_session_context(
            st.session_state.session_id
        )
        st.json(context)

with tab2:
    st.subheader("System Analytics")
    metrics = st.session_state.orchestrator.get_metrics()
    
    if metrics["status"] == "success":
        m = metrics["metrics"]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Requests", m["total_requests"])
        with col2:
            st.metric("Successful", m["successful_requests"])
        with col3:
            st.metric("Failed", m["failed_requests"])
        
        st.subheader("Agent Calls")
        st.json(m["agent_calls"])

with tab3:
    st.subheader("About LawMind AI 2.0")
    st.markdown("""
    ### 🎯 Features
    - **Multi-Agent Architecture**: 8 specialized agents working together
    - **Document Intelligence**: PDF processing, OCR, entity extraction
    - **Legal Retrieval**: Semantic search with re-ranking
    - **Case Law Linking**: Citation detection and precedent matching
    - **Reasoning & Analysis**: IRAC method, statutory interpretation
    - **Role-Based Explanations**: Tailored for different users
    - **Memory Graph**: Conversational continuity
    - **Workflow Automation**: Pre-defined legal workflows
    
    ### 🤖 Agents
    1. Document Intelligence Agent
    2. Legal Retrieval Agent
    3. Case Law Linking Agent
    4. Reasoning & Analysis Agent
    5. Explanation Agent
    6. Memory Graph Agent
    7. Workflow Agent
    8. Observability Agent
    
    ### 🔧 Technology Stack
    - Google Gemini 2.0 Flash & Flash Thinking
    - ChromaDB for vector storage
    - Streamlit for UI
    - Python 3.10+
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Google ADK and Gemini 2.0")
