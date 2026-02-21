# Amazon Web Scraper - Production Ready

A robust web scraper that extracts product information (Title, Price, Rating, Reviews, Availability) from Amazon and exports to CSV.

## ✨ Features

- ✅ Extract: Product Title, Price, Rating, Reviews, Availability Status
- 🔄 Auto-retry with exponential backoff
- ⏱️ Rate limiting (1-5 second delays between requests)
- 📝 Comprehensive logging system
- 📊 CSV/JSON export options
- 🧹 Data cleaning & validation
- 🐳 Docker support
- ✓ 10+ unit tests included
- 📚 Full documentation with examples

## � Core Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| beautifulsoup4 | 4.12.2 | HTML parsing |
| requests | 2.31.0 | HTTP requests |
| lxml | 4.9.3 | Fast XML parsing |
| pandas | 2.1.3 | Data export to CSV |
| python-dotenv | 1.0.0 | Environment variables |
| selenium | 4.15.2 | JavaScript rendering (optional) |
| fake-useragent | 1.4.0 | User agent rotation |
| cloudscraper | 1.2.71 | Anti-bot bypass (optional) |

**Install:** `pip install -r requirements.txt`

## 🖥️ System Requirements

- **Python**: 3.8+ (3.10+ recommended)
- **OS**: Windows 7+, macOS 10.9+, Linux
- **RAM**: 512 MB minimum, 2 GB recommended
- **Internet**: Required for scraping

## 🚀 Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run scraper
python main.py -q "laptop"

# 4. Check output
# Amazon_Data.csv now contains product data
```

## 📥 Usage

| Command | Description |
|---------|-------------|
| `python main.py -q "laptop"` | Search 1 page for "laptop" |
| `python main.py -q "laptop" -p 3` | Search 3 pages |
| `python main.py -u "https://amazon.com/dp/..."` | Scrape single product |
| `python main.py -q "monitor" -o data.csv` | Custom output file |
| `python main.py -q "keyboard" --format json` | JSON export format |
| `python main.py --help` | Show all options |

## � Output Format

**CSV Columns:** Product Title | Price | Rating | Reviews Count | Availability | Product URL | Source URL

**Example:**
```csv
Dell Inspiron 15,₹45999,4.5,2847,In Stock,https://amazon.com/dp/B089XFHQZB,https://amazon.com/s?k=laptop
ASUS VivoBook 14,₹42500,4.3,1523,In Stock,https://amazon.com/dp/B08FXYZ123,https://amazon.com/s?k=laptop
HP Pavilion 15,₹48000,4.2,3201,Out of Stock,https://amazon.com/dp/B088QWER456,https://amazon.com/s?k=laptop
```

## ⚙️ Configuration

Edit `config.py` to customize scraping behavior:

```python
REQUEST_TIMEOUT = 10           # HTTP timeout (seconds)
MAX_RETRIES = 3                # Retry attempts
RANDOM_DELAY = (1, 5)          # Delay between requests (seconds)
OUTPUT_FILENAME = 'Amazon_Data.csv'

# CSS Selectors (update if Amazon HTML changes)
PRODUCT_CONTAINER_SELECTOR = 'div[data-component-type="s-search-result"]'
TITLE_SELECTOR = 'h2 a span'
PRICE_SELECTOR = 'span.a-price-whole'
RATING_SELECTOR = 'span.a-icon-star-small span'
```

## 📂 File Structure

```
06/
├── main.py              # CLI entry point
├── amazon_scraper.py    # Core scraper logic
├── data_exporter.py     # CSV/JSON export
├── config.py            # Configuration
├── logger.py            # Logging setup
├── tests.py             # Unit tests
├── examples.py          # Usage examples
├── requirements.txt     # Dependencies
├── Dockerfile           # Docker build
├── docker-compose.yml   # Docker Compose
└── logs/                # Log files (auto-created)
```

## 🧪 Testing & Examples

```bash
# Run unit tests
python tests.py

# Run with pytest
pytest tests.py -v

# Run examples
python examples.py 1    # Simple search
python examples.py 2    # Multi-page
python examples.py 6    # Data analysis
```

## 📋 Command Line Arguments

| Arg | Short | Type | Default | Purpose |
|-----|-------|------|---------|---------|
| `--query` | `-q` | string | - | Search query |
| `--pages` | `-p` | integer | 1 | Pages to scrape |
| `--url` | `-u` | string | - | Product URL |
| `--output` | `-o` | string | Amazon_Data.csv | Output file |
| `--format` | - | csv/json | csv | Format |

**Note:** Require either `-q` or `-u`, not both.

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'requests'` | Run: `pip install -r requirements.txt` |
| SSL Certificate Error | Run: `pip install --upgrade certifi` |
| No products found (empty CSV) | Check internet, try simpler query, review logs in `logs/` |
| Connection timeout | Increase `REQUEST_TIMEOUT` in `config.py` to 20-30 |
| HTTP 403 Forbidden | Amazon blocked you. Increase `RANDOM_DELAY` to (5,15), wait 15 min |
| File permission error | Close file if open in Excel, run as Administrator |
| Out of Memory | Reduce pages: `python main.py -q "laptop" -p 1` |
| Wrong Python | Activate venv first or use full path: `.venv\Scripts\python.exe` |

**For detailed info**, check `logs/amazon_scraper_*.log`

## 🚀 Docker Usage

```bash
# Build
docker build -t amazon-scraper .

# Run
docker run amazon-scraper -q "laptop" -p 2

# With volume (save locally)
docker run -v C:\data:/app/data amazon-scraper -q "laptop" -o /app/data/products.csv

# Docker Compose
docker-compose up --build
```

## 📈 Data Analysis

```python
import pandas as pd

df = pd.read_csv('Amazon_Data.csv')

# Basic stats
print(f"Total: {len(df)} products")
print(f"Avg Rating: {df['Rating'].astype(float).mean():.2f}/5")
print(f"In Stock: {len(df[df['Availability'] == 'In Stock'])}")

# Filter
high_rated = df[df['Rating'].astype(float) >= 4.5]
in_stock = df[df['Availability'] == 'In Stock']

# Export
high_rated.to_csv('highly_rated.csv', index=False)
```

## ⚠️ Important Notes

1. **Legal**: Check Amazon's Terms of Service and `robots.txt`
2. **Rate Limiting**: Respect built-in delays
3. **Educational Use**: For learning only, not commercial
4. **Responsible**: Use for personal/research, not commercial reselling
5. **Compliance**: Follow Amazon's ToS and rate limits

## 📞 Quick Help

```bash
# Check Python version
python --version

# Verify internet
ping www.amazon.com

# Run tests
python tests.py

# Check latest log
type logs\amazon_scraper_*.log | tail -50  # Windows
tail -f logs/amazon_scraper_*.log          # Linux/macOS

# Test scrape
python main.py -q "test" -p 1
```

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute quick start
- **[MANIFEST.md](MANIFEST.md)** - Detailed project info
- **[examples.py](examples.py)** - 6 usage examples
- **[config.py](config.py)** - All settings

## 🎯 Next Steps

1. Run: `python main.py -q "laptop"`
2. Check: `Amazon_Data.csv`
3. Customize: Edit `config.py`
4. Explore: See `examples.py`

## Version

**v1.0.0** - Production Ready (Feb 21, 2026)  
**Python**: 3.8+ | **Status**: ✅ Tested & Documented

---

**Last Updated**: February 21, 2026  
**OS Support**: Windows, macOS, Linux
