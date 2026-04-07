import json, os
from datetime import datetime
from app.agents import research_topic
from app.chains import (
    generate_outline,
    generate_draft_mapreduce,
    refine_draft,
    evaluate_content,
)


def generate_content(
    topic: str,
    content_type: str = "Blog",
    tone: str = "Professional",
    word_count: int = 600,
    audience: str = "General",
    keywords: str = "",
    language: str = "English",
    save_history: bool = True,
) -> dict:
    """
    MASTER FUNCTION: runs all 5 stages and returns the complete result.

    Stage 1 - Research:  research_topic()           -> context string
    Stage 2 - Outline:   generate_outline()          -> outline text
    Stage 3 - Draft:     generate_draft_mapreduce()  -> raw article string
    Stage 4 - Refine:    refine_draft()              -> polished article string
    Stage 5 - Evaluate:  evaluate_content()          -> scores dict

    Returns dict with: content, outline, research, scores, metadata
    """
    print(f"\nGenerating: '{topic}' | {content_type} | {tone} | {word_count}w")

    # Stage 1
    print("[1/5] Researching...")
    research = research_topic(topic)

    # Stage 2
    print("[2/5] Generating outline...")
    outline = generate_outline(topic, audience, content_type, research)

    # Stage 3
    print("[3/5]  Drafting with Map-Reduce...")
    draft = generate_draft_mapreduce(outline, tone, audience, content_type)

    # Stage 4
    print("[4/5] Refining...")
    final = refine_draft(draft, tone, content_type, word_count, keywords)

    # Stage 5
    print("[5/5] Evaluating quality...")
    scores = evaluate_content(final, topic, tone, word_count, keywords)

    result = {
        "content": final,
        "outline": outline,
        "research": research,
        "scores": scores,
        "metadata": {
            "topic": topic,
            "tone": tone,
            "content_type": content_type,
            "word_count_target": word_count,
            "audience": audience,
            "keywords": keywords,
            "language": language,
            "timestamp": datetime.now().isoformat(),
        },
    }

    if save_history:
        os.makedirs("history", exist_ok=True)
        ts = datetime.now().strftime("%H%M%S")
        slug = topic[:30].replace(" ", "_")
        with open(f"history/{slug}_{ts}.json", "w") as f:
            json.dump(result, f, indent=2)

    print(f" Done! {len(final.split())} words generated.")
    return result
