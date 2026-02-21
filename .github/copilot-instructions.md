<!-- Amazon Web Scraper - Production Ready Project Instructions -->

This is a production-ready Amazon web scraper that extracts:
- ✅ Product Title
- ✅ Price
- ✅ Rating + Reviews Count
- ✅ Availability Status
- ✅ Output: Amazon_Data.csv

## Project Overview

The scraper is built with Python and includes:
- Robust error handling and retry logic
- Logging system for debugging
- Rate limiting to avoid detection
- CSV and JSON export options
- Data validation and cleaning
- Comprehensive documentation
- Unit tests and examples
- Docker support for containerized deployment

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Run scraper: `python main.py -q "laptop"`
3. Check results: `Amazon_Data.csv`

## Project Structure

```
├── main.py                 # Entry point
├── amazon_scraper.py       # Core scraper class
├── data_exporter.py        # CSV/JSON export
├── logger.py               # Logging setup
├── config.py               # Configuration
├── examples.py             # Usage examples
├── tests.py                # Unit tests
├── requirements.txt        # Dependencies
├── README.md              # Full documentation
└── QUICKSTART.md          # Quick start guide
```

## Key Features

- **Multi-page scraping**: Scrape multiple search result pages
- **Single product scraping**: Scrape specific product URLs
- **Error recovery**: Automatic retry with exponential backoff
- **Rate limiting**: Configurable delays between requests
- **Data validation**: Clean and validate extracted data
- **Production logging**: Detailed logs for debugging
- **Multiple formats**: Export to CSV or JSON
- **Statistics**: Get summary statistics of scraped data

## Configuration

Edit `config.py` to customize:
- Request timeout
- Retry attempts
- Random delays
- CSS selectors
- Output format

## Usage Examples

```bash
# Simple search
python main.py -q "laptop"

# Multi-page search
python main.py -q "headphones" -p 3

# Single product
python main.py -u "https://www.amazon.com/dp/..."

# Custom output
python main.py -q "monitor" -o products.csv

# JSON format
python main.py -q "keyboard" --format json
```

## Testing

Run unit tests:
```bash
python tests.py
```

Or with pytest:
```bash
pytest tests.py -v
```

## Docker Support

Build and run with Docker:
```bash
docker build -t amazon-scraper .
docker run amazon-scraper -q "laptop"
```

Or with Docker Compose:
```bash
docker-compose up --build
```

## Output Format

The CSV file contains:
- Product Title
- Price
- Rating
- Reviews Count
- Availability
- Product URL
- Source URL

## Best Practices

1. **Respect rate limits**: Use configured delays
2. **Check Terms of Service**: Verify Amazon's ToS
3. **Monitor logs**: Check logs for issues
4. **Use specific queries**: Better results with detailed queries
5. **Legal use**: Use for research/personal purposes only

## Troubleshooting

See README.md for detailed troubleshooting guide.

## Next Steps

1. Read QUICKSTART.md for 5-minute setup
2. Check examples.py for usage patterns
3. Review README.md for advanced features
4. Customize config.py for your needs

---
**Status**: ✅ Production Ready
**Version**: 1.0.0
**Last Updated**: February 21, 2026
