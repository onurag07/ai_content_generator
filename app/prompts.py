from langchain_core.prompts import PromptTemplate

OUTLINE_PROMPTS = PromptTemplate(
    input_variables=["topic", "audience", "content_type", "context"],
    template="""
    You are an expert content strategist.

Topic: {topic}
Content type: {content_type}
Target audience: {audience}

Recent research and facts:
{context}

Create a detailed outline with:
- One compelling H1 title (use # prefix)
- 4-5 H2 section headings (use ## prefix)
- 2-3 bullet points per section
- A conclusion heading

Format using markdown headings (# and ##).
Outline:""",
)


SECTION_EXTEND_PROMPTS = PromptTemplate(
    input_variables=[
        "section",
        "tone",
        "audience",
    ],
    template="""Expand this outline section into 1-2 well-written paragraphs.

Section:
{section}

Requirements:
- Tone: {tone}
- Written for: {audience}
- Use specific examples and actionable insights
- Do NOT add an introduction or conclusion - just expand this section

Expanded section:""",
)

MERGE_PROMPT = PromptTemplate(
    input_variables=["content_type", "summaries"],
    template="""You are an expert editor. Combine these sections into a cohesive {content_type}.

Sections:
{summaries}

Instructions:
- Add smooth transitions between sections
- Ensure consistent voice throughout
- Add a strong opening hook at the start
- Add a clear call-to-action at the end
- Keep all key information from each section

Final {content_type}:""",
)


REFINE_PROMPT = PromptTemplate(
    input_variables=[
        "tone",
        "content_type",
        "word_count",
        "keywords",
        "prev_response",
        "context",
    ],
    template="""You are a professional editor. Refine this {content_type}.

Current draft:
{prev_response}

Additional context:
{context}

Apply these improvements:
- Use a {tone} tone throughout
- Target word count: {word_count} words (within 20 percent)
- Include these keywords naturally: {keywords}
- Fix awkward transitions
- Make the opening hook stronger

Refined version:""",
)


EVAL_PROMPT = PromptTemplate(
    input_variables=["content", "topic", "tone", "word_count", "keywords"],
    template="""Evaluate this content. Return ONLY a valid JSON object. No other text, no markdown.

Content:
{content}

Criteria:
- Topic: {topic}
- Requested tone: {tone}
- Target word count: {word_count}
- Keywords required: {keywords}

Return this exact JSON structure:
{{"tone_score": 0, "relevance_score": 0, "engagement_score": 0, "keyword_score": 0, "overall_score": 0, "word_count_actual": 0, "tip": "one improvement tip here"}}

Scores are 0-10. Replace the 0s with your actual scores. Return ONLY the JSON:""",
)
