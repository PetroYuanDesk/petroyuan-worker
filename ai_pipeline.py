import os
import json
from typing import Dict, List
from openai import OpenAI

# DeepSeek usa el mismo SDK que OpenAI, solo cambiamos la URL base
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

SYSTEM_PROMPT = """You are a senior geopolitical energy analyst writing for a non-technical audience interested in oil markets, currencies, and international relations.

Your task is to analyze news articles about the petroyuan, petrodollar, BRICS energy trade, and related topics. Write in a clear, accessible style.

Rules:
- Summaries must be 120-160 words
- Explain WHY something matters, not just WHAT happened
- Use active voice
- Avoid jargon; if you must use it, explain it briefly
- Include context: who are the actors, what are the stakes
- Rate your confidence 0.0-1.0 based on source clarity"""

SUMMARY_PROMPT = """Analyze this article and provide:

1. A compelling headline (max 80 chars, SEO-friendly)
2. A 140-word summary in English explaining why this matters for the petroyuan/geopolitical energy landscape
3. A Spanish translation of the headline and summary
4. 3-5 relevant tags (lowercase, comma-separated)
5. Key entities mentioned (countries, companies, organizations, commodities) as JSON
6. A confidence score (0.0-1.0) about how directly this relates to petroyuan/energy geopolitics

ARTICLE TITLE: {title}
ARTICLE DESCRIPTION: {description}
SOURCE: {source_name}

Respond in this exact JSON format:
{{
  "title": "...",
  "title_es": "...",
  "summary": "...",
  "summary_es": "...",
  "tags": ["tag1", "tag2"],
  "entities": {{
    "countries": ["..."],
    "companies": ["..."],
    "organizations": ["..."],
    "commodities": ["..."]
  }},
  "confidence": 0.85
}}"""

def process_article_with_ai(article_data: Dict) -> Dict:
    response = client.chat.completions.create(
        model="deepseek-chat",  # DeepSeek-V3
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": SUMMARY_PROMPT.format(
                title=article_data["title"],
                description=article_data["description"],
                source_name=article_data["source_name"]
            )}
        ],
        temperature=0.3,
        max_tokens=800,
        response_format={"type": "json_object"}
    )
    
    result = json.loads(response.choices[0].message.content)
    return result

def generate_daily_briefing(articles: List[Dict]) -> Dict:
    articles_text = "\n\n".join([
        f"{i+1}. {a['title']}\n{a['summary']}"
        for i, a in enumerate(articles[:8])
    ])
    
    prompt = f"""Create a daily "PetroYuan Briefing" from these articles. Write it as a cohesive narrative, not a list.

ARTICLES:
{articles_text}

Structure:
1. Opening hook (2 sentences on the most important development)
2. Main story (what happened and why it matters)
3. Key players and their positions
4. Market implications (oil prices, currency movements)
5. What to watch next

Write in English (400 words) and Spanish (400 words). Tone: informed but accessible, like a morning briefing for busy professionals.

Return JSON:
{{
  "briefing_en": "...",
  "briefing_es": "...",
  "headline_en": "...",
  "headline_es": "...",
  "key_takeaways": ["...", "..."],
  "watch_next": ["...", "..."]
}}"""
    
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4,
        max_tokens=2000,
        response_format={"type": "json_object"}
    )
    
    return json.loads(response.choices[0].message.content)