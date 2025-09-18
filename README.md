# ⚖️ Legal Document Demystifier

An AI-powered Streamlit application that helps users understand complex legal documents using Google's Gemini API. This tool converts legal jargon into plain English while maintaining strict safety guardrails and ethical boundaries.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-v1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Purpose

Legal documents are often filled with complex terminology that can be difficult for non-lawyers to understand. This application democratizes access to legal document comprehension by providing:

- **Plain English explanations** of complex legal text
- **Multiple analysis perspectives** (summaries, key terms, obligations, etc.)
- **Educational insights** without providing legal advice
- **Safe AI interactions** with built-in guardrails

## ✨ Features

### 🔍 Analysis Types
- **📄 Document Summary**: Clear overview of main points and document purpose
- **🔍 Key Terms Explanation**: Definitions of legal terminology and concepts
- **📝 Rights & Obligations**: Breakdown of what each party must do or receives
- **⚠️ Risk Assessment**: Identification of important clauses and areas of concern
- **🏗️ Document Structure**: Explanation of how the document is organized

### 🛡️ Safety & Guardrails
- **Content filtering** to prevent harmful or inappropriate use
- **Rate limiting** to prevent API abuse
- **Input validation** and sanitization
- **Anti-jailbreaking** measures to maintain AI safety
- **Educational disclaimers** to prevent misuse as legal advice

### 💻 User Interface
- **Modern responsive design** with intuitive navigation
- **Multiple input methods** (text paste or file upload)
- **Sample documents** for testing and demonstration
- **Real-time analysis** with progress indicators
- **Clear error handling** and user feedback

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/legal-document-demystifier.git
   cd legal-document-demystifier
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - Navigate to `http://localhost:8501`
   - Enter your Gemini API key in the sidebar
   - Start analyzing legal documents!

### Requirements File

Create a `requirements.txt` file with:

```text
streamlit>=1.28.0
google-generativeai>=0.3.0
python-docx>=0.8.11
PyPDF2>=3.0.0
```

## 📖 How to Use

### Step 1: API Setup
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey) to get your Gemini API key
2. Enter the API key in the sidebar (stored securely for your session only)

### Step 2: Input Your Document

**Method 1: Text Input**
- Paste your legal document text directly into the text area
- Use the "Load NDA Sample" button to try with example text

**Method 2: File Upload**
- Upload `.txt`, `.pdf`, or `.docx` files
- The app will extract and process the text content

### Step 3: Choose Analysis Type

Select from the dropdown menu:
- **Summary**: Get a general overview of the document
- **Key Terms**: Understand legal vocabulary and concepts
- **Obligations**: See rights and responsibilities of each party
- **Risks**: Identify important clauses and potential concerns
- **Structure**: Understand how the document is organized

### Step 4: Analyze

Click "🔍 Analyze Document" and wait for the AI to process your text. The analysis will appear below with appropriate disclaimers.

## 🔒 Safety & Security

### Built-in Guardrails

- **Input Validation**: Checks for suspicious content and prompt injection attempts
- **Content Filtering**: Uses Google's safety settings to block harmful content
- **Rate Limiting**: Prevents API abuse with request throttling (1 second minimum between requests)
- **Length Limits**: Maximum 50,000 characters per analysis
- **Pattern Detection**: Identifies and blocks potential jailbreaking attempts

### Ethical AI Usage

- **Educational Purpose**: Designed to inform and educate, not provide legal advice
- **Clear Disclaimers**: Consistently reminds users to consult legal professionals
- **No Data Storage**: Documents are processed in real-time and not saved
- **Privacy Protection**: API keys are handled securely and not stored
- **Transparent Limitations**: Clearly communicates what the tool can and cannot do

### Anti-Jailbreaking Measures

The app includes protection against:
- Instruction injection attacks ("ignore previous instructions")
- Role confusion attempts ("act as a lawyer")
- Prompt manipulation techniques
- Attempts to bypass safety guidelines
- Requests for illegal advice or assistance

## 📋 Supported Document Types

### Input Formats
- **Text files** (.txt) - Direct text processing
- **PDF documents** (.pdf) - Text extraction (requires setup)
- **Word documents** (.docx) - Content extraction
- **Direct text paste** (recommended for best results)

### Document Categories

Works effectively with:
- Non-disclosure agreements (NDAs)
- Employment contracts and agreements
- Service and consulting agreements
- Terms of service and privacy policies
- Lease and rental agreements
- Purchase and sales agreements
- Partnership and collaboration agreements
- Licensing agreements
- Independent contractor agreements

## ⚙️ Configuration

### Environment Variables (Optional)

You can set your API key as an environment variable:

```bash
export GEMINI_API_KEY="your_api_key_here"
```

Then modify the app to read from environment:

```python
import os
api_key = os.getenv('GEMINI_API_KEY', '')
```

### Customization Options

- **Analysis Depth**: Modify prompts in the `create_legal_prompt()` method
- **Safety Settings**: Adjust content filtering levels in the safety_settings
- **Rate Limits**: Change request intervals in min_request_interval
- **UI Styling**: Modify CSS styles in the st.markdown sections
- **Character Limits**: Adjust maximum input length validation

## 🧪 Testing

### Sample Documents

The app includes a built-in NDA sample for testing. You can also test with:

1. **Simple Contracts**: Start with basic agreements
2. **Terms of Service**: Website or app terms
3. **Employment Agreements**: Job contracts and offers
4. **Privacy Policies**: Data handling policies

### Test Cases

Verify the app handles:
- ✅ Valid legal documents of various types
- ✅ Long documents (up to character limit)
- ✅ Documents with complex legal terminolog
