# Amazon Scraper Configuration

# Scraper Settings
REQUEST_TIMEOUT = 10  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds
RANDOM_DELAY = (1, 5)  # seconds range between requests

# Headers and User-Agent
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# Output Settings
OUTPUT_FILENAME = 'Amazon_Data.csv'
OUTPUT_ENCODING = 'utf-8-sig'  # UTF-8 with BOM for Excel compatibility

# Amazon URLs
AMAZON_BASE_URL = 'https://www.amazon.com'
AMAZON_SEARCH_URL = 'https://www.amazon.com/s'

# Selectors
PRODUCT_CONTAINER_SELECTOR = 'div[data-component-type="s-search-result"]'
TITLE_SELECTOR = 'h2 a span'
PRICE_SELECTOR = 'span.a-price-whole'
RATING_SELECTOR = 'span.a-icon-star-small span'
REVIEWS_SELECTOR = 'span[aria-label*="rating"]'
AVAILABILITY_SELECTOR = 'span.a-size-base-plus.a-color-base'

# Proxy settings (optional)
USE_PROXY = False
PROXY_LIST = []

# Logging
LOG_LEVEL = 'INFO'
