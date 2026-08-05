RSS_SOURCES = [
    {
        "name": "Financial Times",
        "feed_url": "https://www.ft.com/?format=rss",
        "category": "energy",
        "priority": 1,
        "keywords": ["oil", "petroleum", "OPEC", "yuan", "renminbi", "China", "BRICS", "dedollarization", "sanctions", "Iran", "Russia", "Saudi"]
    },
    {
        "name": "Bloomberg",
        "feed_url": "https://feeds.bloomberg.com/markets/news.rss",
        "category": "commodities",
        "priority": 1,
        "keywords": ["oil", "commodity", "yuan", "China trade", "petroyuan"]
    },
    {
        "name": "Reuters",
        "feed_url": "https://www.reutersagency.com/feed/?taxonomy=markets&post_type=reuters-best",
        "category": "energy",
        "priority": 1,
        "keywords": ["oil", "energy", "yuan", "China", "OPEC", "Russia"]
    },
    {
        "name": "SCMP Economy",
        "feed_url": "https://www.scmp.com/rss/economy",
        "category": "economy",
        "priority": 2,
        "keywords": ["yuan", "renminbi", "oil", "trade", "BRICS", "dedollarization"]
    },
    {
        "name": "TASS",
        "feed_url": "https://tass.com/rss/v2.xml",
        "category": "geopolitics",
        "priority": 2,
        "keywords": ["yuan", "oil", "energy", "BRICS", "trade"]
    },
    {
        "name": "OilPrice.com",
        "feed_url": "https://oilprice.com/rss/main",
        "category": "energy",
        "priority": 1,
        "keywords": ["oil", "petroleum", "OPEC", "China", "yuan", "price"]
    },
    {
        "name": "ZeroHedge",
        "feed_url": "https://feeds.feedburner.com/zerohedge/commodities",
        "category": "commodities",
        "priority": 3,
        "keywords": ["oil", "yuan", "gold", "BRICS", "dedollarization"]
    },
    {
        "name": "The Diplomat",
        "feed_url": "https://thediplomat.com/feed/",
        "category": "geopolitics",
        "priority": 2,
        "keywords": ["China", "yuan", "trade", "energy", "Asia"]
    },
    {
        "name": "El Pais Economia",
        "feed_url": "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/section/economia/portada",
        "category": "economy",
        "language": "es",
        "priority": 2,
        "keywords": ["petroleo", "yuan", "China", "BRICS", "desdolarizacion"]
    },
    {
        "name": "Infobae Economia",
        "feed_url": "https://www.infobae.com/arc/outboundfeeds/rss/economia/",
        "category": "economy",
        "language": "es",
        "priority": 2,
        "keywords": ["petroleo", "yuan", "China", "BRICS", "Latinoamerica"]
    }
]

GLOBAL_KEYWORDS = [
    "petroyuan", "petro-yuan", "yuan oil", "yuan crude", "renminbi oil",
    "china oil trade", "china energy", "brics currency", "brics oil",
    "dedollarization", "de-dollarization", "dollar hegemony",
    "sanctions oil", "iran oil", "russia oil yuan", "saudi arabia yuan",
    "shanghai crude", "ine futures", "yuan internationalization",
    "digital yuan", "e-cny oil", "opec yuan", "commodity yuan",
    "desdolarizacion", "china petroleo yuan"
]

CATEGORY_MAP = {
    "oil": "energy", "petroleum": "energy", "crude": "energy", "OPEC": "energy",
    "yuan": "currency", "renminbi": "currency", "currency": "currency",
    "BRICS": "geopolitics", "sanctions": "geopolitics", "China": "geopolitics",
    "Russia": "geopolitics", "Iran": "geopolitics", "Saudi": "geopolitics",
    "trade": "economy", "market": "markets", "price": "markets", "gold": "commodities"
}