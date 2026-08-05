import feedparser
import hashlib
import re
from datetime import datetime, timezone
from typing import List, Dict, Optional
from urllib.parse import urlparse
import html

from config import RSS_SOURCES, GLOBAL_KEYWORDS, CATEGORY_MAP
from database import Article, get_db_session
from ai_pipeline import process_article_with_ai
from utils import clean_text, extract_image, generate_slug

class PetroyuanAggregator:
    def __init__(self):
        self.session = get_db_session()
        self.processed_urls = set()
        
    def fetch_feed(self, source: Dict) -> List[Dict]:
        try:
            feed = feedparser.parse(
                source["feed_url"],
                agent="PetroyuanBot/1.0 (https://petroyuan.com)"
            )
            
            articles = []
            for entry in feed.entries[:20]:
                article = self._parse_entry(entry, source)
                if article and self._is_relevant(article):
                    articles.append(article)
                    
            return articles
        except Exception as e:
            print(f"Error fetching {source['name']}: {e}")
            return []
    
    def _parse_entry(self, entry, source: Dict) -> Optional[Dict]:
        try:
            title = html.unescape(entry.get("title", "")).strip()
            link = entry.get("link", "")
            
            if not title or not link:
                return None
                
            url_hash = hashlib.sha256(link.encode()).hexdigest()[:16]
            if url_hash in self.processed_urls:
                return None
            self.processed_urls.add(url_hash)
            
            description = ""
            if "summary" in entry:
                description = entry.summary
            elif "description" in entry:
                description = entry.description
            description = clean_text(description)
            
            published = datetime.now(timezone.utc)
            if "published_parsed" in entry and entry.published_parsed:
                published = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
            elif "updated_parsed" in entry and entry.updated_parsed:
                published = datetime(*entry.updated_parsed[:6], tzinfo=timezone.utc)
            
            if (datetime.now(timezone.utc) - published).days > 7:
                return None
            
            image_url = extract_image(entry)
            
            return {
                "title": title,
                "source_url": link,
                "source_name": source["name"],
                "source_favicon": self._get_favicon(link),
                "description": description,
                "published_at": published,
                "image_url": image_url,
                "raw_content": entry.get("content", [{}])[0].get("value", description) if "content" in entry else description,
                "source_config": source
            }
        except Exception as e:
            print(f"Error parsing entry: {e}")
            return None
    
    def _is_relevant(self, article: Dict) -> bool:
        text = f"{article['title']} {article['description']}".lower()
        
        for keyword in GLOBAL_KEYWORDS:
            if keyword.lower() in text:
                return True
        
        source_keywords = article["source_config"].get("keywords", [])
        matches = sum(1 for kw in source_keywords if kw.lower() in text)
        return matches >= 2
    
    def _get_favicon(self, url: str) -> str:
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}/favicon.ico"
    
    def _auto_categorize(self, text: str) -> str:
        text_lower = text.lower()
        scores = {}
        
        for keyword, category in CATEGORY_MAP.items():
            if keyword.lower() in text_lower:
                scores[category] = scores.get(category, 0) + 1
        
        if scores:
            return max(scores, key=scores.get)
        return "general"
    
    def process_source(self, source: Dict):
        print(f"\nProcessing: {source['name']}")
        articles = self.fetch_feed(source)
        print(f"   Found {len(articles)} relevant articles")
        
        for article_data in articles:
            try:
                existing = self.session.query(Article).filter_by(
                    source_url=article_data["source_url"]
                ).first()
                
                if existing:
                    continue
                
                category = self._auto_categorize(
                    article_data["title"] + " " + article_data["description"]
                )
                article_data["category"] = category
                
                ai_result = process_article_with_ai(article_data)
                
                article = Article(
                    title=ai_result["title"],
                    title_es=ai_result.get("title_es"),
                    slug=generate_slug(ai_result["title"]),
                    summary=ai_result["summary"],
                    summary_es=ai_result.get("summary_es"),
                    content=ai_result.get("content", article_data["description"]),
                    content_es=ai_result.get("content_es"),
                    source_url=article_data["source_url"],
                    source_name=article_data["source_name"],
                    source_favicon=article_data["source_favicon"],
                    image_url=article_data["image_url"],
                    published_at=article_data["published_at"],
                    category=category,
                    tags=ai_result.get("tags", []),
                    entities=ai_result.get("entities", {}),
                    language="en",
                    ai_confidence_score=ai_result.get("confidence", 0.8)
                )
                
                self.session.add(article)
                self.session.commit()
                
                print(f"   Published: {article.title[:80]}...")
                
            except Exception as e:
                print(f"   Error: {e}")
                self.session.rollback()
                continue
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"PETROYUAN AGGREGATOR - {datetime.now()}")
        print(f"{'='*60}")
        
        sources = sorted(RSS_SOURCES, key=lambda x: x.get("priority", 5))
        
        for source in sources:
            self.process_source(source)
        
        print(f"\nAggregation complete!")
        print(f"{'='*60}\n")

if __name__ == "__main__":
    aggregator = PetroyuanAggregator()
    aggregator.run()