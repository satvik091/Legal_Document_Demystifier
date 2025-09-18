import streamlit as st
import google.generativeai as genai
import os
import time
import re
from typing import Dict, List, Optional
import hashlib

# Page configuration
st.set_page_config(
    page_title="Legal Document Demystifier",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 0 0 15px 15px;
    }
    .feature-box {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class LegalDocumentAnalyzer:
    def __init__(self, api_key: str):
        """Initialize the Legal Document Analyzer with Gemini API."""
        self.api_key = api_key
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-flash-1.5')
        
        # Guardrails and safety settings
        self.safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            }
        ]
        
        # Rate limiting
        self.last_request_time = 0
        self.min_request_interval = 1  # seconds
        
    def validate_input(self, text: str) -> Dict[str, any]:
        """Validate and sanitize input text with guardrails."""
        if not text or not text.strip():
            return {"valid": False, "error": "Please provide text to analyze."}
        
        # Length check
        if len(text) > 50000:
            return {"valid": False, "error": "Text is too long. Please limit to 50,000 characters."}
        
        # Basic content filtering
        suspicious_patterns = [
            r"ignore previous instructions",
            r"forget your role",
            r"act as.*(?:hacker|criminal)",
            r"provide illegal advice",
            r"bypass.*(?:law|regulation)",
        ]
        
        for pattern in suspicious_patterns:
            if re.search(pattern, text.lower()):
                return {"valid": False, "error": "Input contains potentially harmful content."}
        
        return {"valid": True, "text": text.strip()}
    
    def rate_limit_check(self):
        """Implement rate limiting to prevent API abuse."""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.min_request_interval:
            time.sleep(self.min_request_interval - time_since_last)
        
        self.last_request_time = time.time()
    
    def create_legal_prompt(self, text: str, analysis_type: str) -> str:
        """Create a structured prompt for legal document analysis."""
        base_prompt = """You are a legal expert assistant helping people understand legal documents. 
        Your role is to provide clear, accurate explanations of legal text in plain English.
        
        IMPORTANT GUIDELINES:
        - Only analyze and explain the provided legal text
        - Do not provide legal advice or recommendations for legal action
        - Always include disclaimers about consulting qualified legal professionals
        - Focus on explaining terminology, concepts, and document structure
        - Be objective and educational in your explanations
        
        """
        
        analysis_prompts = {
            "summary": "Please provide a clear summary of this legal document in plain English, highlighting the main points and key terms:",
            "key_terms": "Please identify and explain the key legal terms and concepts in this document:",
            "obligations": "Please identify the rights and obligations outlined in this document for each party:",
            "risks": "Please highlight potential areas of concern or important clauses that require attention:",
            "structure": "Please explain the structure and organization of this legal document:"
        }
        
        specific_prompt = analysis_prompts.get(analysis_type, analysis_prompts["summary"])
        
        return f"""{base_prompt}
        
        ANALYSIS TYPE: {specific_prompt}
        
        LEGAL TEXT TO ANALYZE:
        {text}
        
        Please provide your analysis in clear, accessible language followed by:
        
        DISCLAIMER: This analysis is for educational purposes only and does not constitute legal advice. 
        Please consult with a qualified legal professional for specific legal guidance.
        """
    
    def analyze_document(self, text: str, analysis_type: str = "summary") -> Dict[str, any]:
        """Analyze legal document with proper guardrails."""
        try:
            # Input validation
            validation = self.validate_input(text)
            if not validation["valid"]:
                return {"success": False, "error": validation["error"]}
            
            # Rate limiting
            self.rate_limit_check()
            
            # Create prompt
            prompt = self.create_legal_prompt(text, analysis_type)
            
            # Generate response with safety settings
            response = self.model.generate_content(
                prompt,
                safety_settings=self.safety_settings
            )
            
            if response.candidates and response.candidates[0].content:
                return {
                    "success": True,
                    "analysis": response.candidates[0].content.parts[0].text,
                    "analysis_type": analysis_type
                }
            else:
                return {
                    "success": False, 
                    "error": "Unable to generate analysis. Content may have been filtered for safety."
                }
                
        except Exception as e:
            return {"success": False, "error": f"Analysis failed: {str(e)}"}

def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>⚖️ Legal Document Demystifier</h1>
        <p>AI-powered tool to help you understand complex legal documents</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Configuration")
        
        # API Key input
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            help="Enter your Google Gemini API key"
        )
        
        if not api_key:
            st.markdown("""
            <div class="warning-box">
                <strong>⚠️ API Key Required</strong><br>
                Please enter your Gemini API key to use this application.
                Get your API key from: <a href="https://makersuite.google.com/app/apikey" target="_blank">Google AI Studio</a>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Analysis type selection
        st.header("📋 Analysis Options")
        analysis_type = st.selectbox(
            "Choose Analysis Type:",
            options=[
                ("summary", "📄 Document Summary"),
                ("key_terms", "🔍 Key Terms Explanation"),
                ("obligations", "📝 Rights & Obligations"),
                ("risks", "⚠️ Risk Assessment"),
                ("structure", "🏗️ Document Structure")
            ],
            format_func=lambda x: x[1]
        )[0]
        
        # Sample documents
        st.header("📚 Sample Documents")
        if st.button("Load NDA Sample"):
            st.session_state.sample_text = """
            NON-DISCLOSURE AGREEMENT
            
            This Non-Disclosure Agreement ("Agreement") is entered into as of [DATE] by and between [COMPANY NAME], a [STATE] corporation ("Company"), and [RECIPIENT NAME] ("Recipient").
            
            1. CONFIDENTIAL INFORMATION. For purposes of this Agreement, "Confidential Information" shall mean all non-public, proprietary information disclosed by Company to Recipient, including but not limited to technical data, trade secrets, know-how, research, product plans, products, services, customers, customer lists, markets, software, developments, inventions, processes, formulas, technology, designs, drawings, engineering, hardware configuration information, marketing, finances, or other business information.
            
            2. NON-DISCLOSURE. Recipient agrees to hold and maintain Confidential Information in strict confidence and not to disclose such information to third parties without prior written consent of Company.
            
            3. TERM. This Agreement shall remain in effect for a period of five (5) years from the date first written above.
            """
    
    # Main content area
    if api_key:
        # Initialize analyzer
        if 'analyzer' not in st.session_state:
            st.session_state.analyzer = LegalDocumentAnalyzer(api_key)
        
        # Features overview
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="feature-box">
                <h3>🔍 Plain English Explanations</h3>
                <p>Convert complex legal jargon into understandable language</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="feature-box">
                <h3>🛡️ Built-in Guardrails</h3>
                <p>Safe and responsible AI with content filtering and rate limiting</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="feature-box">
                <h3>📊 Multiple Analysis Types</h3>
                <p>Summaries, key terms, obligations, risks, and document structure</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Document input
        st.header("📄 Document Input")
        
        # Text input methods
        input_method = st.radio(
            "Choose input method:",
            ["Text Input", "File Upload"],
            horizontal=True
        )
        
        document_text = ""
        
        if input_method == "Text Input":
            document_text = st.text_area(
                "Paste your legal document here:",
                height=200,
                value=st.session_state.get('sample_text', ''),
                placeholder="Paste the legal document text you want to analyze..."
            )
        
        else:  # File Upload
            uploaded_file = st.file_uploader(
                "Choose a file",
                type=['txt', 'pdf', 'docx'],
                help="Upload a text, PDF, or Word document"
            )
            
            if uploaded_file is not None:
                try:
                    if uploaded_file.type == "text/plain":
                        document_text = str(uploaded_file.read(), "utf-8")
                    elif uploaded_file.type == "application/pdf":
                        st.warning("PDF processing requires additional setup. Please copy and paste the text for now.")
                    else:
                        st.warning("File type not fully supported yet. Please copy and paste the text.")
                except Exception as e:
                    st.error(f"Error reading file: {e}")
        
        # Analysis button and results
        if st.button("🔍 Analyze Document", type="primary", disabled=not document_text.strip()):
            if document_text.strip():
                with st.spinner("Analyzing document... Please wait."):
                    result = st.session_state.analyzer.analyze_document(document_text, analysis_type)
                
                if result["success"]:
                    st.success("✅ Analysis completed successfully!")
                    
                    # Display results
                    st.header("📊 Analysis Results")
                    
                    analysis_titles = {
                        "summary": "📄 Document Summary",
                        "key_terms": "🔍 Key Terms Explanation", 
                        "obligations": "📝 Rights & Obligations",
                        "risks": "⚠️ Risk Assessment",
                        "structure": "🏗️ Document Structure"
                    }
                    
                    st.subheader(analysis_titles.get(analysis_type, "Analysis Results"))
                    st.markdown(result["analysis"])
                    
                    # Important disclaimer
                    st.markdown("""
                    <div class="warning-box">
                        <strong>⚖️ LEGAL DISCLAIMER</strong><br>
                        This analysis is provided for educational and informational purposes only. 
                        It does not constitute legal advice and should not be relied upon as such. 
                        Always consult with a qualified legal professional for specific legal matters.
                    </div>
                    """, unsafe_allow_html=True)
                    
                else:
                    st.error(f"❌ Analysis failed: {result['error']}")
            else:
                st.warning("Please enter some text to analyze.")
    
    else:
        # Show information when no API key is provided
        st.header("🚀 Getting Started")
        st.markdown("""
        Welcome to the Legal Document Demystifier! This tool uses Google's Gemini AI to help you understand complex legal documents.
        
        **Features:**
        - **Plain English Explanations**: Convert legal jargon into understandable language
        - **Multiple Analysis Types**: Get summaries, key terms, obligations, risks, and structure analysis
        - **Built-in Safety**: Content filtering and rate limiting for responsible AI usage
        - **Educational Focus**: Designed to inform, not provide legal advice
        
        **To get started:**
        1. Get your Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
        2. Enter your API key in the sidebar
        3. Paste or upload your legal document
        4. Choose an analysis type and click "Analyze Document"
        
        **Supported Analysis Types:**
        - 📄 **Document Summary**: Overview of main points and purposes
        - 🔍 **Key Terms**: Explanation of legal terminology and concepts  
        - 📝 **Rights & Obligations**: What each party must do or receives
        - ⚠️ **Risk Assessment**: Important clauses and areas of concern
        - 🏗️ **Document Structure**: How the document is organized
        """)
        
        # Safety and guardrails info
        st.header("🛡️ Safety & Guardrails")
        st.markdown("""
        This application implements several safety measures:
        
        **Content Filtering:**
        - Input validation and sanitization
        - Detection of potentially harmful prompts
        - Google's built-in safety filters
        
        **Usage Controls:**
        - Rate limiting to prevent abuse
        - Character limits on input text
        - Educational focus with legal disclaimers
        
        **Privacy Protection:**
        - No storage of sensitive documents
        - API keys handled securely
        - Processing happens in real-time only
        """)

if __name__ == "__main__":
    main()