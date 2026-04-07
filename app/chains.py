import json
import textstat
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document


from app.prompts import (
    OUTLINE_PROMPTS,
    SECTION_EXTEND_PROMPTS,
    MERGE_PROMPT,
    REFINE_PROMPT,
    EVAL_PROMPT,
)

load_dotenv()


def get_llm(temperature: float = 0.7) -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-tts",
        temperature=temperature,
    )


def generate_outline(
    topic: str, audience: str, content_type: str, research_context: str
) -> str:

    # Use LCEL RunnableSequence: prompt | llm | parser
    chain = OUTLINE_PROMPTS | get_llm(0.5) | StrOutputParser()

    outline = chain.invoke(
        {
            "topic": topic,
            "audience": audience,
            "content_type": content_type,
            "context": research_context,
        }
    )

    print(f"Outline: {len(outline.splitlines())} lines")

    return outline


def parse_outline_to_sections(outline: str) -> list[Document]:
    sections = []
    current = []

    for line in outline.splitlines():
        if line.startswith("##") and current:
            sections.append(Document(page_content="\n".join(current)))
            current = [line]
        else:
            current.append(line)

    if current:
        sections.append(Document(page_content="\n".join(current)))

    if not sections:
        sections = [Document(page_content=outline)]

    print(f"Parsed {len(sections)} sections for Map-Reduce")
    return sections


def generate_draft_mapreduce(
    outline_text: str, tone: str, audience: str, content_type: str
) -> str:
    sections = parse_outline_to_sections(outline_text)
    llm = get_llm(0.7)

    # Use LCEL RunnableSequence
    map_chain = SECTION_EXTEND_PROMPTS | llm | StrOutputParser()
    reduce_chain = MERGE_PROMPT | llm | StrOutputParser()

    # 1. Map: Expand each section in parallel
    print(f"Running Map-Reduce (expanding {len(sections)} sections in parallel)...")

    # Prepare inputs for each section
    map_inputs = [
        {
            "section": doc.page_content,
            "tone": tone,
            "audience": audience,
        }
        for doc in sections
    ]

    # Run maps in parallel using .batch()
    expanded_sections = map_chain.batch(map_inputs)

    # 2. Reduce: Combine all sections into a single draft
    print("Combining sections...")
    draft = reduce_chain.invoke(
        {
            "content_type": content_type,
            "summaries": "\n\n".join(expanded_sections),
        }
    )
    print(f"✅ Draft: {len(draft.split())} words")
    return draft


def refine_draft(
    draft: str, tone: str, content_type: str, word_count: int, keywords: str
) -> str:

    llm = get_llm(0.4)  # Lower temp = more precise edits, less randomness
    chain = REFINE_PROMPT | llm | StrOutputParser()

    # Split draft into two chunks for refine pattern demonstration
    mid = len(draft) // 2
    chunks = [draft[:mid], draft[mid:]]

    current_response = "N/A - Initial draft section"

    print("Refining draft (tone, style, word count)...")

    for i, chunk_text in enumerate(chunks):
        current_response = chain.invoke(
            {
                "context": chunk_text,
                "prev_response": current_response,
                "tone": tone,
                "content_type": content_type,
                "word_count": word_count,
                "keywords": keywords or "none specified",
            }
        )

    refined = current_response
    print(f"Refined: {len(refined.split())} words")
    return refined


def evaluate_content(
    content: str, topic: str, tone: str, word_count: int, keywords: str
) -> dict:

    llm = get_llm(0.0)
    eval_chain = EVAL_PROMPT | llm | StrOutputParser()

    try:
        result = eval_chain.invoke(
            {
                "content": content[:2000],  # truncate to avoid token limits
                "topic": topic,
                "tone": tone,
                "word_count": word_count,
                "keywords": keywords or "none",
            }
        )

        # result is already a string from StrOutputParser
        raw = result.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        scores = json.loads(raw)

    except Exception as e:
        # JSON parse failed - use safe fallback so pipeline does not crash
        print(f"Eval parse failed ({e}). Using fallback scores.")
        scores = {
            "tone_score": 7,
            "relevance_score": 7,
            "engagement_score": 7,
            "keyword_score": 7,
            "overall_score": 7,
            "word_count_actual": len(content.split()),
            "tip": "Review manually — auto-scoring unavailable",
        }

    # Add textstat readability (pure Python, no API call)
    scores["reading_ease"] = textstat.flesch_reading_ease(content)
    scores["reading_grade"] = textstat.flesch_kincaid_grade(content)
    scores["word_count_actual"] = len(content.split())

    print(f"Evaluation done. Overall: {scores.get('overall_score', '?')}/10")
    return scores
