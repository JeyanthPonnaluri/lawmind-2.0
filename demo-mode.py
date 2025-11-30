"""Demo mode for LawMind AI when API quota is exceeded"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from services import PDFProcessor, LegalEntityExtractor, SemanticChunker
from vectorstore import ChromaVectorStore
from memory import MemoryGraph

# Page config
st.set_page_config(
    page_title="LawMind AI 2.0 - Demo Mode",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "demo_data" not in st.session_state:
    st.session_state.demo_data = {
        "processed_docs": [],
        "chat_history": []
    }

# Sidebar
with st.sidebar:
    st.title("⚖️ LawMind AI 2.0")
    st.markdown("**🔄 Demo Mode**")
    st.info("Running in demo mode due to API limits. Core features available!")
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
            
            # Process document without AI
            try:
                pdf_processor = PDFProcessor()
                entity_extractor = LegalEntityExtractor()
                chunker = SemanticChunker()
                
                # Extract text
                pdf_data = pdf_processor.extract_text(str(save_path))
                full_text = " ".join([page["text"] for page in pdf_data["pages"]])
                
                # Detect document type
                doc_type = pdf_processor.detect_document_type(full_text)
                
                # Extract entities
                entities = entity_extractor.extract_all_entities(full_text)
                
                # Create chunks
                chunks = chunker.chunk_by_structure(full_text, doc_type)
                
                # Store in session
                doc_info = {
                    "name": uploaded_file.name,
                    "type": doc_type,
                    "pages": pdf_data["total_pages"],
                    "chunks": len(chunks),
                    "entities": entities,
                    "text": full_text[:2000] + "..." if len(full_text) > 2000 else full_text
                }
                
                st.session_state.demo_data["processed_docs"].append(doc_info)
                
                st.success(f"✅ Document processed: {doc_type}")
                st.json({
                    "document_type": doc_type,
                    "total_pages": pdf_data["total_pages"],
                    "total_chunks": len(chunks),
                    "entities_found": {
                        "sections": len(entities["sections"]),
                        "acts": len(entities["acts"]),
                        "cases": len(entities["cases"])
                    }
                })
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Main content
st.title("⚖️ LawMind AI 2.0 - Demo Mode")
st.markdown("**Core document processing and entity extraction available**")

# Show processed documents
if st.session_state.demo_data["processed_docs"]:
    st.subheader("📚 Processed Documents")
    
    for i, doc in enumerate(st.session_state.demo_data["processed_docs"]):
        with st.expander(f"📄 {doc['name']} ({doc['type']})"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Pages", doc["pages"])
            with col2:
                st.metric("Chunks", doc["chunks"])
            with col3:
                st.metric("Entities", len(doc["entities"]["sections"]) + len(doc["entities"]["acts"]))
            
            st.subheader("🔍 Extracted Entities")
            
            if doc["entities"]["sections"]:
                st.write("**Sections:**")
                for section in doc["entities"]["sections"][:5]:
                    st.write(f"- Section {section['value']}")
            
            if doc["entities"]["acts"]:
                st.write("**Acts:**")
                for act in doc["entities"]["acts"][:5]:
                    st.write(f"- {act['value']}")
            
            if doc["entities"]["cases"]:
                st.write("**Cases:**")
                for case in doc["entities"]["cases"][:3]:
                    st.write(f"- {case['full_name']}")
            
            st.subheader("📝 Document Preview")
            st.text_area("Content Preview", doc["text"], height=200, disabled=True)

# Demo chat interface
st.subheader("💬 Demo Chat Interface")

# Predefined responses based on role
demo_responses = {
    "student": {
        "What is Section 420 IPC?": "Section 420 of the Indian Penal Code deals with cheating. In simple terms, it means dishonestly inducing someone to deliver property or do something they wouldn't normally do. The punishment can be imprisonment up to 7 years, or fine, or both.",
        "What is bail?": "Bail is when a court allows an accused person to be released from custody while their case is pending. Think of it as a promise to appear in court when required. The person or their family usually pays money as security.",
        "default": "This is a demo response for students. In full mode, I would provide detailed legal explanations tailored for law students."
    },
    "lawyer": {
        "What is Section 420 IPC?": "Section 420 IPC: Whoever cheats and thereby dishonestly induces the person deceived to deliver any property or to make, alter or destroy any valuable security shall be punished with imprisonment up to 7 years, or fine, or both. Key elements: dishonest intention, deception, inducement, delivery of property.",
        "What is bail?": "Bail under CrPC: Right to bail varies by offense type. Section 436-450 CrPC governs bail. Bailable vs non-bailable offenses. Factors: nature of offense, evidence strength, flight risk, tampering possibility. High Court/Sessions Court jurisdiction for non-bailable offenses.",
        "default": "This is a demo response for lawyers. In full mode, I would provide comprehensive legal analysis with case law citations and procedural details."
    },
    "public": {
        "What is Section 420 IPC?": "Section 420 is about cheating. If someone tricks you to give them money or property by lying or deceiving you, they can be charged under this section. It's a serious crime with up to 7 years in jail.",
        "What is bail?": "Bail means you can go home while your court case is going on, instead of staying in jail. You usually have to pay some money as guarantee that you'll come to court when called.",
        "default": "This is a demo response for the public. In full mode, I would explain legal concepts in simple, everyday language."
    },
    "police": {
        "What is Section 420 IPC?": "Section 420 IPC - Cheating: Cognizable, non-bailable, triable by Magistrate. Investigation procedure: Record complaint, examine witnesses, collect evidence of deception, establish dishonest intention, prove delivery of property. Document all communications, financial transactions.",
        "What is bail?": "Bail procedures: For bailable offenses - mandatory bail with/without surety. Non-bailable - court discretion. Arrest without warrant allowed for 420 IPC. Produce before magistrate within 24 hours. Maintain case diary, inform IO of bail status.",
        "default": "This is a demo response for police. In full mode, I would provide detailed procedural guidance and investigation steps."
    },
    "judge": {
        "What is Section 420 IPC?": "Section 420 IPC requires proof of: (1) Cheating as defined in S.415, (2) Dishonest inducement, (3) Delivery of property/valuable security. Judicial precedents: Distinguish from breach of contract, establish mens rea, consider victim's testimony reliability. Punishment: discretionary within statutory limits.",
        "What is bail?": "Bail considerations: Constitutional right under Article 21, presumption of innocence, triple test (flight risk, evidence tampering, offense repetition). Balance individual liberty vs public interest. Consider: case strength, accused background, social ties, economic status.",
        "default": "This is a demo response for judges. In full mode, I would provide judicial perspective with legal principles and precedent analysis."
    }
}

# Chat input
if prompt := st.chat_input("Ask a legal question..."):
    # Add user message
    st.session_state.demo_data["chat_history"].append({"role": "user", "content": prompt})
    
    # Generate demo response
    role_responses = demo_responses.get(role, demo_responses["public"])
    
    if prompt in role_responses:
        response = role_responses[prompt]
    else:
        response = role_responses["default"]
    
    # Add assistant message
    st.session_state.demo_data["chat_history"].append({"role": "assistant", "content": response})

# Display chat history
for message in st.session_state.demo_data["chat_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Information tabs
tab1, tab2, tab3 = st.tabs(["📊 Demo Features", "🔧 API Status", "ℹ️ About"])

with tab1:
    st.subheader("Available in Demo Mode")
    st.markdown("""
    ✅ **Document Processing**
    - PDF text extraction
    - Document type detection
    - Legal entity extraction
    - Semantic chunking
    
    ✅ **Entity Recognition**
    - Section references
    - Act references  
    - Case names
    - Party names
    
    ✅ **Role-Based Responses**
    - Predefined responses for common questions
    - Tailored for each role type
    
    ❌ **Requires API (Currently Limited)**
    - AI-powered legal reasoning
    - Dynamic question answering
    - Case law linking
    - IRAC analysis
    """)

with tab2:
    st.subheader("API Status")
    st.error("🚫 Gemini API quota exceeded")
    st.markdown("""
    **Current Issue**: Free tier API limits reached
    
    **Solutions**:
    1. **Wait**: Quotas reset periodically
    2. **Upgrade**: Get a paid Gemini API plan
    3. **Alternative**: Use demo mode for core features
    
    **Demo Mode Provides**:
    - Document processing without AI
    - Entity extraction
    - Predefined legal responses
    - Full system architecture
    """)

with tab3:
    st.subheader("About LawMind AI 2.0")
    st.markdown("""
    ### 🎯 Full System Features
    - **8 Specialized Agents**: Document Intelligence, Legal Retrieval, Case Law Linking, Reasoning & Analysis, Explanation, Memory Graph, Workflow, Observability
    - **Multi-Modal Processing**: PDF, OCR, text analysis
    - **Advanced AI**: Gemini 2.0 Flash & Flash Thinking
    - **Role-Based Explanations**: Student, Lawyer, Judge, Police, Public
    - **Workflows**: Analyze FIR, Prepare Bail Argument, IRAC Breakdown, etc.
    
    ### 🔧 Current Status
    - ✅ **System Architecture**: Fully implemented
    - ✅ **Core Services**: Working
    - ✅ **Document Processing**: Available
    - ⏳ **AI Features**: Limited by API quota
    
    ### 💡 Next Steps
    1. Upgrade to paid Gemini API plan
    2. All AI features will be available
    3. Full multi-agent system operational
    """)

# Footer
st.markdown("---")
st.markdown("**LawMind AI 2.0** - Demo Mode | Built with ❤️ using Google Gemini")