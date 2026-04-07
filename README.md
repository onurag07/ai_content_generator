# ✍️ AI Content Generator (Research-First Pipeline)

A professional, multi-stage content generation engine that goes beyond simple LLM prompts. This tool uses **web research**, **structured outlining**, and **Map-Reduce drafting** to create high-quality, fact-checked, and long-form content.

---

## 🚀 Why This is Better Than ChatGPT

While ChatGPT is a great general-purpose chatbot, this specialized pipeline offers significant advantages for professional content creators:

1.  **Fact-Driven (Zero Hallucination)**: Unlike standard LLMs that rely on training data (which might be outdated), this tool starts every task by **browsing the live web** via Tavily. It finds real statistics, current news, and cited URLs before writing a single word.
2.  **Structural Integrity**: ChatGPT often rambles or loses track of long articles. This tool enforces a **3-stage structural process**: *Research → Detailed Outline → Section-by-Section Drafting*. This ensures the final piece is logical and coherent.
3.  **Parallel Long-Form (Map-Reduce)**: For long articles, this tool uses a **Map-Reduce architecture**. It expands each section of the outline independently and then merges them. This prevents the "memory fade" common in long ChatGPT sessions.
4.  **Autonomous Quality Scoring**: The pipeline includes a **self-evaluation agent** that scores the content against your requested tone, keyword density, and word count, providing a "Tip for Improvement" before finalizing.
5.  **Local History**: All generated content is saved as structured JSON in a local `history/` folder, allowing you to build a content library without losing old drafts.

---

## 🛠️ Features

*   🔍 **Live Web Research**: Powered by Tavily for real-time facts.
*   📐 **Structured Outlining**: Generates a professional H1/H2 markdown structure.
*   🏗️ **Parallel Drafting**: Uses Map-Reduce to expand sections without losing context.
*   ✍️ **Professional Refining**: Adjusts tone (Casual, Professional, Humorous) and word count.
*   📊 **Quality Evaluation**: Provides scores for Tone, Relevance, and Keywords.
*   💻 **Clean UI**: Built with Streamlit for a seamless desktop/mobile experience.

---

## 📦 Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd ai_content_generator
```

### 2. Set up virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirement.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add your API keys:
```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```
*   Get a Google API Key: [Google AI Studio](https://aistudio.google.com/)
*   Get a Tavily API Key: [Tavily AI](https://tavily.com/)

---

## 🏃 How to Run

Launch the Streamlit app:
```bash
streamlit run frontend/streamlit_app.py
```
Then open `http://localhost:8501` in your browser.

---

## 🧪 Testing

The project uses `pytest` for unit testing. All tests are located in the `tests/` directory and use **mocks**, so you can run the full test suite without needing real API keys.

To run all tests:
```bash
pytest tests/ -v
```

This covers:
- Outline parsing logic and edge cases.
- Research agent fallback mechanisms.
- Evaluation agent JSON parsing and error handling.

---

## 📂 Project Structure

*   `app/agents.py`: Web research and search logic.
*   `app/chains.py`: Core LCEL chains for Outlining, Drafting, and Refining.
*   `app/generator.py`: The orchestrator that runs the 5-stage pipeline.
*   `app/prompts.py`: Optimized system prompts for each stage.
*   `frontend/streamlit_app.py`: The interactive user interface.
*   `history/`: Local storage for all generated artifacts.

---

## 👨‍💻 Author & Details

**Anurag Kumar Yadav**  
*Backend Developer transitioning into AI Engineering.*  
Passionate about building intelligent, agentic systems, automating workflows, and multi-agent architectures using modern tech stacks.

🔗 **Connect with me on LinkedIn**: [Anurag Kumar Yadav](https://www.linkedin.com/in/anurag-kumar-yadav-b3b861125)

---

## 📜 License
MIT License. Created with ❤️ for content strategists.
