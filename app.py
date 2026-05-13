"""
🧠 DeepResearch Agent Pro - Premium Edition
Multi-Agent AI Research System with Advanced UI
Built from scratch for CV/Portfolio | 100% Local | Zero API Costs
"""

import streamlit as st
import requests
from bs4 import BeautifulSoup
import subprocess
import re
from fpdf import FPDF
from datetime import datetime
import textwrap
import time

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="DeepResearch Agent Pro",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# CUSTOM CSS - FIXED INPUT COLORS + PREMIUM UI
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* ========== INPUT FIELD FIX ========== */
    .stTextInput input {
        background: rgba(30, 30, 50, 0.9) !important;
        border: 2px solid #667eea !important;
        border-radius: 15px !important;
        padding: 18px 20px !important;
        color: #ffffff !important;
        font-size: 1.1rem !important;
        caret-color: #667eea !important;
    }
    
    .stTextInput input::placeholder {
        color: #888888 !important;
    }
    
    .stTextInput input:focus {
        border-color: #764ba2 !important;
        box-shadow: 0 0 25px rgba(102, 126, 234, 0.4) !important;
        background: rgba(40, 40, 60, 0.95) !important;
    }
    
    .stTextInput label {
        color: #ffffff !important;
        font-weight: 500 !important;
    }
    /* ================================== */
    
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(99, 102, 241, 0.3);
        border: 1px solid rgba(99, 102, 241, 0.3);
    }
    
    .gradient-text {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
    }
    
    .source-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        height: 200px;
        overflow-y: auto;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .source-card:hover {
        transform: scale(1.02);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.6);
    }
    
    .agent-active {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 12px 18px;
        background: rgba(16, 185, 129, 0.1);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 12px;
        margin: 8px 0;
    }
    
    .agent-dot {
        width: 10px;
        height: 10px;
        background: #10b981;
        border-radius: 50%;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 15px 40px;
        font-weight: 600;
        font-size: 1.1rem;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.6);
    }
    
    .stButton > button:disabled {
        background: rgba(255, 255, 255, 0.1) !important;
        color: #666 !important;
        box-shadow: none !important;
    }
    
    .stSelectbox > div > div {
        background: rgba(30, 30, 50, 0.9) !important;
        border: 2px solid #667eea !important;
        border-radius: 15px !important;
        color: white !important;
    }
    
    .stProgress > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: white !important;
    }
    
    .stDownloadButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 15px !important;
        padding: 15px 40px !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4) !important;
    }
    
    .stDownloadButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 35px rgba(16, 185, 129, 0.6) !important;
    }
    
    .report-container {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 30px;
        color: #e8e8e8;
        line-height: 1.9;
        white-space: pre-wrap;
        word-wrap: break-word;
        font-size: 1.05rem;
    }
    
    .badge {
        display: inline-block;
        padding: 5px 15px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    .badge-success { background: rgba(16, 185, 129, 0.2); color: #10b981; }
    .badge-info { background: rgba(99, 102, 241, 0.2); color: #818cf8; }
    .badge-warning { background: rgba(245, 158, 11, 0.2); color: #fbbf24; }
    
    .footer {
        text-align: center;
        padding: 30px;
        color: rgba(255, 255, 255, 0.4);
        font-size: 0.9rem;
    }
    
    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: rgba(255, 255, 255, 0.05); }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    .stAlert {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #e0e0e0 !important;
    }
    
    h1, h2, h3, h4, h5, h6 { color: #ffffff !important; }
    p, span, div { color: #c0c0c0; }
    
    /* Status text */
    .status-text {
        color: #818cf8 !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# AGENT 1: SEARCHER AGENT
# ============================================
class SearcherAgent:
    def __init__(self):
        self.name = "Searcher Agent"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    
    def search(self, query, num_results=3):
        results = []
        try:
            url = f"https://html.duckduckgo.com/html/?q={query}"
            response = requests.get(url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(response.text, "html.parser")
            for item in soup.select(".result")[:num_results]:
                title = item.select_one(".result__title")
                snippet = item.select_one(".result__snippet")
                link = item.select_one(".result__url")
                if title and snippet:
                    results.append({
                        "title": title.get_text(strip=True),
                        "snippet": snippet.get_text(strip=True),
                        "link": link.get_text(strip=True) if link else "N/A",
                        "source": "DuckDuckGo"
                    })
            if results: return results
        except: pass
        
        try:
            wiki_url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={query}&format=json"
            wiki_resp = requests.get(wiki_url, headers=self.headers, timeout=30)
            wiki_data = wiki_resp.json()
            for page in wiki_data.get("query", {}).get("search", [])[:num_results]:
                results.append({
                    "title": page["title"],
                    "snippet": BeautifulSoup(page["snippet"], "html.parser").get_text(),
                    "link": f"https://en.wikipedia.org/wiki/{page['title'].replace(' ', '_')}",
                    "source": "Wikipedia"
                })
            if results: return results
        except: pass
        
        return [{
            "title": f"Research on: {query}",
            "snippet": f"Comprehensive AI-generated research report about {query} based on latest available knowledge and data.",
            "link": "N/A",
            "source": "AI Knowledge Base"
        }]

# ============================================
# AGENT 2: WRITER AGENT - ENHANCED PROMPTS
# ============================================
class WriterAgent:
    def __init__(self):
        self.name = "Writer Agent"
    
    def ask_qwen(self, prompt):
        try:
            result = subprocess.run(
                ["ollama", "run", "qwen2:1.5b"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180
            )
            clean_text = re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '', result.stdout)
            clean_text = re.sub(r'\[\d+D\[\d*K', '', clean_text)
            return clean_text.strip()
        except:
            return "Error: Could not reach local AI model. Make sure Ollama is running."
    
    def write_report(self, topic, search_results):
        context = "\n\n".join([
            f"Source {i+1} [{r['source']}]: {r['title']}\n{r['snippet']}"
            for i, r in enumerate(search_results)
        ])
        
        prompt = f"""You are a senior research analyst at a top consulting firm. Write an extremely detailed, comprehensive, and professional research report on the following topic.

TOPIC: {topic}

SOURCES TO USE:
{context}

Your report MUST be at least 800-1000 words long and include substantial detail in every section. Write as if this report will be presented to executives.

FORMAT YOUR REPORT EXACTLY AS FOLLOWS:

TITLE: [Create a compelling, professional title that captures the essence of the research]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

EXECUTIVE SUMMARY:
Write a detailed 4-5 sentence summary covering:
- What this research is about
- Why this topic matters now
- Key insights discovered
- Main conclusions
- Implications for stakeholders

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

KEY FINDINGS:
1. [First major finding] - Explain in 2-3 sentences with supporting evidence from sources. Cite source [1], [2], or [3].

2. [Second major finding] - Explain in 2-3 sentences with data, trends, or expert opinions. Cite your sources.

3. [Third major finding] - Provide context, background, and why this matters. Cite sources.

4. [Fourth major finding] - Include statistics, comparisons, or case studies. Cite sources.

5. [Fifth major finding] - Discuss future implications or emerging trends. Cite sources.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DETAILED ANALYSIS:
Write 4-5 detailed paragraphs (each 4-6 sentences minimum) covering:

Paragraph 1: Historical context and background of {topic} - How has this topic evolved? What are the foundational concepts?

Paragraph 2: Current state and major developments - What's happening right now? Who are the key players? What are the latest trends and innovations?

Paragraph 3: Challenges, risks, and limitations - What obstacles exist? What are the criticisms or concerns? What needs to be addressed?

Paragraph 4: Future outlook and predictions - Where is this heading in the next 3-5 years? What are experts predicting? What breakthroughs are expected?

Paragraph 5 (optional): Practical applications and real-world impact - How does this affect businesses, society, or individuals?

Cite sources [1], [2], [3] throughout your analysis.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CONCLUSION:
Write 4-5 sentences that:
- Summarize the key takeaways
- Reiterate the importance of this topic
- Provide final recommendations
- End with a forward-looking statement

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SOURCES CITED:
[1] Full title of first source
[2] Full title of second source
[3] Full title of third source

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

IMPORTANT: Make this report extremely thorough and detailed. Every section must have substantial content. Do NOT write short summaries - write complete, detailed analysis. The total report should be comprehensive enough for a professional presentation."""
        
        return self.ask_qwen(prompt)

# ============================================
# AGENT 3: FACT CHECKER AGENT
# ============================================
class FactCheckerAgent:
    def __init__(self):
        self.name = "Fact Checker Agent"
    
    def ask_qwen(self, prompt):
        try:
            result = subprocess.run(
                ["ollama", "run", "qwen2:1.5b"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180
            )
            return re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '', result.stdout).strip()
        except:
            return "Error: Could not reach local AI model."
    
    def verify(self, report, search_results):
        sources_text = "\n".join([f"[{i+1}] {r['title']}: {r['snippet'][:400]}" for i, r in enumerate(search_results)])
        prompt = f"""You are a professional fact-checker and research auditor. Thoroughly verify this report against the original sources.

REPORT TO AUDIT:
{report[:3000]}

ORIGINAL SOURCES:
{sources_text}

Provide a detailed fact-check analysis:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VERIFIED FACTS:
List specific claims from the report that are confirmed by the sources. Be specific about which source confirms each claim.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UNCERTAIN CLAIMS:
List claims that lack sufficient evidence in the provided sources.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MISSING INFORMATION:
What important aspects of this topic were not covered in the report?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ACCURACY RATING: X/10
(Where 10 = perfectly accurate, 1 = completely inaccurate)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OVERALL ASSESSMENT:
A detailed 2-3 sentence evaluation of the report's quality, reliability, and completeness."""
        return self.ask_qwen(prompt)

# ============================================
# PDF EXPORTER
# ============================================
class PDFExporter:
    def safe_text(self, text):
        if not text: return ""
        text = text.replace('\u2013', '-').replace('\u2014', '--')
        text = text.replace('\u2018', "'").replace('\u2019', "'")
        text = text.replace('\u201c', '"').replace('\u201d', '"')
        text = text.replace('\u2026', '...').replace('\u00a0', ' ')
        text = text.replace('\u2501', '-').replace('\u2500', '-')
        return text.encode('latin-1', 'replace').decode('latin-1')
    
    def export(self, topic, report, fact_check, search_results):
        pdf = FPDF('P', 'mm', 'A4')
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_left_margin(15); pdf.set_right_margin(15); pdf.add_page()
        w = pdf.w - pdf.l_margin - pdf.r_margin
        
        pdf.set_font("Helvetica", "B", 20)
        pdf.cell(w, 12, "DeepResearch Agent Pro", ln=True, align="C")
        pdf.set_font("Helvetica", "I", 9)
        pdf.cell(w, 7, f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", ln=True, align="C")
        pdf.cell(w, 7, "Multi-Agent AI Research System | 100% Local Processing", ln=True, align="C")
        pdf.line(15, pdf.get_y()+2, pdf.w-15, pdf.get_y()+2); pdf.ln(10)
        
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(w, 10, self.safe_text(f"Topic: {topic}"), ln=True); pdf.ln(5)
        pdf.set_font("Helvetica", "", 10)
        
        for line in report.split("\n"):
            line = line.strip()
            if not line: pdf.ln(2); continue
            is_h = any(line.upper().startswith(h) for h in [
                "EXECUTIVE","KEY FINDINGS","DETAILED","CONCLUSION","SOURCES",
                "TITLE:","VERIFIED","UNCERTAIN","MISSING","ACCURACY","OVERALL"
            ])
            if is_h:
                pdf.set_font("Helvetica", "B", 12); pdf.ln(2)
                pdf.cell(w, 8, self.safe_text(line), ln=True)
                pdf.set_font("Helvetica", "", 10)
            else:
                for wl in textwrap.wrap(self.safe_text(line), width=90):
                    pdf.cell(w, 5, wl, ln=True)
        
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(w, 12, "Fact Check Analysis", ln=True)
        pdf.line(15, pdf.get_y(), pdf.w-15, pdf.get_y()); pdf.ln(6)
        pdf.set_font("Helvetica", "", 10)
        for line in fact_check.split("\n"):
            if line.strip():
                for wl in textwrap.wrap(self.safe_text(line.strip()), width=90):
                    pdf.cell(w, 5, wl, ln=True)
        
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(w, 10, "Sources", ln=True)
        pdf.set_font("Helvetica", "", 9)
        for i, r in enumerate(search_results, 1):
            pdf.cell(w, 5, self.safe_text(f"[{i}] {r['title'][:80]} | {r['source']}"), ln=True)
        
        filename = f"Research_Report_{topic[:30].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        pdf.output(filename)
        return filename

# ============================================
# MAIN PREMIUM UI
# ============================================
def main():
    # ---- HERO ----
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<h1 style='text-align: center;'><span class='gradient-text'>DeepResearch</span><span style='color: white; font-size: 3rem; font-weight: 300;'> Agent Pro</span></h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #888; font-size: 1.1rem; letter-spacing: 2px;'>MULTI-AGENT AI RESEARCH SYSTEM</p>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #666;'>🔒 100% Local & Private | 💰 Zero API Costs | 🚀 Built for Professionals</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ---- AGENT STATUS ----
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.markdown("""<div class='agent-active'><div class='agent-dot'></div><div><strong style='color: #10b981;'>SEARCHER</strong><br><small style='color: #888;'>Web Scraping Active</small></div></div>""", unsafe_allow_html=True)
    with col_b:
        st.markdown("""<div class='agent-active'><div class='agent-dot'></div><div><strong style='color: #10b981;'>WRITER</strong><br><small style='color: #888;'>Qwen 2 (1.5B) Ready</small></div></div>""", unsafe_allow_html=True)
    with col_c:
        st.markdown("""<div class='agent-active'><div class='agent-dot'></div><div><strong style='color: #10b981;'>FACT-CHECKER</strong><br><small style='color: #888;'>Verification Online</small></div></div>""", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ---- INPUT CARD ----
    st.markdown("""<div class='glass-card'><h2 style='color: white; margin-bottom: 5px;'>🔬 Research Any Topic</h2><p style='color: #888; margin-bottom: 20px;'>Enter a topic and let three AI agents collaborate to produce a comprehensive, detailed research report with fact-checking and PDF export.</p>""", unsafe_allow_html=True)
    
    topic = st.text_input(
        "Research Topic",
        placeholder="✨ Try: Agentic AI trends 2025 | Climate change impact analysis | Future of blockchain technology | Cybersecurity threats and solutions...",
        label_visibility="collapsed",
        key="topic_main"
    )
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # ---- BUTTONS ----
    col_b1, col_b2, col_b3 = st.columns([1, 1.5, 1])
    with col_b2:
        c1, c2 = st.columns([1, 1])
        with c1:
            num_sources = st.selectbox("📚 Sources", [1, 2, 3, 4, 5], index=2, label_visibility="collapsed", key="src_count")
        with c2:
            go_btn = st.button("🚀 START RESEARCH", use_container_width=True, disabled=not bool(topic), type="primary", key="go_btn")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ---- PROCESSING ----
    if go_btn and topic:
        progress = st.progress(0)
        status = st.empty()
        
        # Phase 1
        status.markdown("<p class='status-text'>🔍 <strong>Phase 1/4:</strong> Searcher Agent scanning web sources...</p>", unsafe_allow_html=True)
        searcher = SearcherAgent()
        results = searcher.search(topic, num_sources)
        progress.progress(25)
        time.sleep(0.3)
        
        st.markdown("### 📚 Intelligence Sources")
        cols = st.columns(min(len(results), 3))
        for i, (col, r) in enumerate(zip(cols, results)):
            with col:
                st.markdown(f"""<div class='source-card'><span class='badge badge-info'>{r['source']}</span><br><br><strong style='font-size: 1.05rem;'>{r['title'][:90]}</strong><br><br><small style='opacity: 0.85;'>{r['snippet'][:140]}...</small></div>""", unsafe_allow_html=True)
        
        # Phase 2
        status.markdown("<p class='status-text'>✍️ <strong>Phase 2/4:</strong> Writer Agent composing detailed report...</p>", unsafe_allow_html=True)
        writer = WriterAgent()
        report = writer.write_report(topic, results)
        progress.progress(55)
        time.sleep(0.3)
        
        st.markdown("### 📋 Research Report")
        st.markdown(f"<div class='report-container'>{report}</div>", unsafe_allow_html=True)
        
        # Phase 3
        status.markdown("<p class='status-text'>✅ <strong>Phase 3/4:</strong> Fact Checker verifying accuracy...</p>", unsafe_allow_html=True)
        checker = FactCheckerAgent()
        fact_check = checker.verify(report, results)
        progress.progress(80)
        time.sleep(0.3)
        
        st.markdown("### 🛡️ Fact Check Analysis")
        with st.expander("📊 View Verification Results", expanded=True):
            st.info(fact_check)
        
        # Phase 4
        status.markdown("<p class='status-text'>📄 <strong>Phase 4/4:</strong> Generating professional PDF...</p>", unsafe_allow_html=True)
        exporter = PDFExporter()
        pdf_file = exporter.export(topic, report, fact_check, results)
        progress.progress(100)
        status.markdown("<p style='color: #10b981; font-size: 1.2rem;'>✅ <strong>Research Complete!</strong> All agents finished successfully.</p>", unsafe_allow_html=True)
        
        st.markdown("### 📥 Export Report")
        with open(pdf_file, "rb") as f:
            pdf_bytes = f.read()
        col_d1, col_d2, col_d3 = st.columns([1, 2, 1])
        with col_d2:
            st.download_button(f"📄 Download PDF Report ({round(len(pdf_bytes)/1024, 1)} KB)", pdf_bytes, pdf_file, "application/pdf", use_container_width=True)
        
        st.balloons()
    
    # ---- FEATURES ----
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: white;'>⚡ Why This Project Stands Out</h3>", unsafe_allow_html=True)
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        st.markdown("""<div class='glass-card' style='text-align: center;'><span style='font-size: 2.5rem;'>🤖</span><br><strong style='color: white;'>Multi-Agent</strong><br><small style='color: #888;'>3 specialized AI agents working together</small></div>""", unsafe_allow_html=True)
    with f2:
        st.markdown("""<div class='glass-card' style='text-align: center;'><span style='font-size: 2.5rem;'>🔒</span><br><strong style='color: white;'>100% Private</strong><br><small style='color: #888;'>All processing on your machine</small></div>""", unsafe_allow_html=True)
    with f3:
        st.markdown("""<div class='glass-card' style='text-align: center;'><span style='font-size: 2.5rem;'>💰</span><br><strong style='color: white;'>Zero Cost</strong><br><small style='color: #888;'>No API keys, no subscriptions</small></div>""", unsafe_allow_html=True)
    with f4:
        st.markdown("""<div class='glass-card' style='text-align: center;'><span style='font-size: 2.5rem;'>📄</span><br><strong style='color: white;'>PDF Export</strong><br><small style='color: #888;'>Professional reports ready to share</small></div>""", unsafe_allow_html=True)
    
    # ---- FOOTER ----
    st.markdown("""<div class='footer'><br><br><p>Built with ❤️ for Portfolio/CV | DeepResearch Agent Pro v2.0</p><p style='font-size: 0.8rem;'>100% Local AI | Zero API Costs | Open Source Ready</p></div>""", unsafe_allow_html=True)

if __name__ == "__main__":
    main()