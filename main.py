#!/usr/bin/env python3
"""
Amazon Scraper - Production Ready
Extracts product information from Amazon search results and exports to CSV.

Features:
- Product Title, Price, Rating, Reviews Count, Availability Status
- Production-ready error handling and logging
- CSV export with clean formatting
- Retry logic with exponential backoff
- Rate limiting to avoid detection
"""

import sys
import argparse
from amazon_scraper import AmazonScraper
from data_exporter import DataExporter
from logger import logger


def main():
    """Main entry point for the scraper."""
    
    parser = argparse.ArgumentParser(
        description='Amazon Web Scraper - Extract product information',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python main.py -q "laptop" -p 2
  python main.py -u "https://www.amazon.com/dp/B089XFHQZB"
  python main.py -q "headphones" -o products.csv
        '''
    )
    
    parser.add_argument(
        '-q', '--query',
        type=str,
        help='Search query for Amazon products'
    )
    
    parser.add_argument(
        '-p', '--pages',
        type=int,
        default=1,
        help='Number of pages to scrape (default: 1)'
    )
    
    parser.add_argument(
        '-u', '--url',
        type=str,
        help='Direct product URL to scrape'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output CSV filename'
    )
    
    parser.add_argument(
        '--format',
        type=str,
        choices=['csv', 'json'],
        default='csv',
        help='Output format (default: csv)'
    )
    
    args = parser.parse_args()
    
    # Validate input
    if not args.query and not args.url:
        parser.print_help()
        logger.error("Please provide either a search query (-q) or a product URL (-u)")
        sys.exit(1)
    
    scraper = None
    data = []
    
    try:
        scraper = AmazonScraper()
        
        if args.query:
            logger.info(f"Starting search scrape: '{args.query}'")
            data = scraper.scrape_search_results(args.query, pages=args.pages)
        
        elif args.url:
            logger.info(f"Starting product URL scrape: {args.url}")
            product_data = scraper.scrape_product_url(args.url)
            if product_data:
                data = [product_data]
        
        # Process and export data
        if data:
            logger.info(f"Processing {len(data)} products...")
            
            # Clean data
            data = DataExporter.clean_data(data)
            
            # Export data
            output_file = args.output or None
            
            if args.format == 'csv':
                success = DataExporter.export_to_csv(data, output_file)
            else:
                json_file = (output_file or 'Amazon_Data.json').replace('.csv', '.json')
                success = DataExporter.export_to_json(data, json_file)
            
            if success:
                # Print summary
                stats = DataExporter.get_export_stats(data)
                DataExporter.print_export_summary(data, stats)
                logger.info("Scraping completed successfully!")
            else:
                logger.error("Failed to export data")
                sys.exit(1)
        else:
            logger.warning("No products were scraped")
            sys.exit(1)
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        sys.exit(1)
    
    finally:
        if scraper:
            scraper.close()


if __name__ == "__main__":
    main()
