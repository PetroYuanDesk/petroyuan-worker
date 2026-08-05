import re
import html
import hashlib
from datetime import datetime
from typing import Optional

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_image(entry) -> Optional[str]:
    if 'media_content' in entry:
        for media in entry.media_content:
            if media.get('type', '').startswith('image'):
                return media.get('url')
    if 'enclosures' in entry:
        for enc in entry.enclosures:
            if enc.get('type', '').startswith('image'):
                return enc.get('href')
    if 'summary' in entry:
        match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', entry.summary)
        if match:
            return match.group(1)
    return None

def generate_slug(title: str) -> str:
    slug = re.sub(r'[^\w\s-]', '', title.lower())
    slug = re.sub(r'[-\s]+', '-', slug)
    slug = slug[:80].strip('-')
    date_prefix = datetime.now().strftime("%Y%m%d")
    return f"{date_prefix}-{slug}"

def hash_url(url: str) -> str:
    return hashlib.sha256(url.encode()).hexdigest()[:16]