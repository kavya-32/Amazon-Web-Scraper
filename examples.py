#!/usr/bin/env python3
"""
Example usage scripts for Amazon Scraper.
Run these examples to see the scraper in action.
"""

import sys
from amazon_scraper import AmazonScraper
from data_exporter import DataExporter
from logger import logger


def example_1_simple_search():
    """Example 1: Simple search for one page."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Simple Search (1 Page)")
    print("="*60)
    
    scraper = AmazonScraper()
    
    try:
        # Search for "laptop"
        products = scraper.scrape_search_results("laptop", pages=1)
        
        if products:
            # Export to CSV
            DataExporter.export_to_csv(products, "example_1_laptop.csv")
            
            # Print summary
            print(f"\nUnique Products: {len(DataExporter.clean_data(products))}")
            if products:
                print(f"First product: {products[0]['Product Title'][:50]}...")
    finally:
        scraper.close()


def example_2_multi_page_search():
    """Example 2: Search across multiple pages."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Multi-Page Search (3 Pages)")
    print("="*60)
    
    scraper = AmazonScraper()
    
    try:
        # Search for "headphones" across 3 pages
        products = scraper.scrape_search_results("headphones", pages=3)
        
        if products:
            # Clean and export
            products = DataExporter.clean_data(products)
            DataExporter.export_to_csv(products, "example_2_headphones.csv")
            
            # Get statistics
            stats = DataExporter.get_export_stats(products)
            DataExporter.print_export_summary(products, stats)
    finally:
        scraper.close()


def example_3_single_product():
    """Example 3: Scrape a single product URL."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Single Product URL")
    print("="*60)
    
    scraper = AmazonScraper()
    
    try:
        # You can replace this with an actual Amazon product URL
        product_url = "https://www.amazon.com/dp/B089XFHQZB"
        
        product = scraper.scrape_product_url(product_url)
        
        if product:
            print("\nScraped Product Details:")
            print(f"Title: {product['Product Title']}")
            print(f"Price: {product['Price']}")
            print(f"Rating: {product['Rating']}")
            print(f"Reviews: {product['Reviews Count']}")
            print(f"Availability: {product['Availability']}")
            
            # Export single product
            DataExporter.export_to_csv([product], "example_3_single_product.csv")
    finally:
        scraper.close()


def example_4_multiple_queries():
    """Example 4: Scrape multiple search queries."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Multiple Search Queries")
    print("="*60)
    
    queries = ["monitor", "keyboard", "mouse"]
    all_products = []
    
    for query in queries:
        print(f"\nSearching for: {query}")
        
        scraper = AmazonScraper()
        
        try:
            products = scraper.scrape_search_results(query, pages=1)
            all_products.extend(products)
            print(f"Found {len(products)} products")
        finally:
            scraper.close()
    
    # Combine and export all results
    if all_products:
        all_products = DataExporter.clean_data(all_products)
        DataExporter.export_to_csv(all_products, "example_4_all_queries.csv")
        
        print(f"\nTotal products extracted: {len(all_products)}")


def example_5_json_export():
    """Example 5: Export data to JSON format."""
    print("\n" + "="*60)
    print("EXAMPLE 5: JSON Export")
    print("="*60)
    
    scraper = AmazonScraper()
    
    try:
        products = scraper.scrape_search_results("tablet", pages=1)
        
        if products:
            # Export to JSON
            DataExporter.export_to_json(products, "example_5_tablets.json")
            
            print(f"Exported {len(products)} products to JSON")
    finally:
        scraper.close()


def example_6_data_analysis():
    """Example 6: Analyze scraped data."""
    print("\n" + "="*60)
    print("EXAMPLE 6: Data Analysis")
    print("="*60)
    
    scraper = AmazonScraper()
    
    try:
        # Scrape data
        products = scraper.scrape_search_results("camera", pages=2)
        
        if products:
            # Clean data
            products = DataExporter.clean_data(products)
            
            # Get statistics
            stats = DataExporter.get_export_stats(products)
            
            print(f"\nStatistics:")
            print(f"Total Products: {stats['total_products']}")
            print(f"In Stock: {stats['in_stock']}")
            print(f"Out of Stock: {stats['out_of_stock']}")
            print(f"Availability Unknown: {stats['availability_unknown']}")
            
            # Try pandas analysis if available
            try:
                import pandas as pd
                df = pd.DataFrame(products)
                
                if 'Rating' in df.columns:
                    print(f"\nRating Statistics:")
                    print(f"Average Rating: {df['Rating'].str.replace('out of 5', '', regex=True).str.strip().astype(float).mean():.2f}")
            except Exception as e:
                logger.debug(f"Pandas analysis skipped: {str(e)}")
    finally:
        scraper.close()


if __name__ == "__main__":
    print("\n" + "="*60)
    print("AMAZON SCRAPER - USAGE EXAMPLES")
    print("="*60)
    
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        example_num = int(sys.argv[1])
        examples = {
            1: example_1_simple_search,
            2: example_2_multi_page_search,
            3: example_3_single_product,
            4: example_4_multiple_queries,
            5: example_5_json_export,
            6: example_6_data_analysis
        }
        
        if example_num in examples:
            examples[example_num]()
        else:
            print(f"Example {example_num} not found.")
            print("Available examples: 1, 2, 3, 4, 5, 6")
    else:
        print("\nUsage: python examples.py [example_number]")
        print("\nAvailable Examples:")
        print("  1 - Simple search (1 page)")
        print("  2 - Multi-page search (3 pages)")
        print("  3 - Single product URL")
        print("  4 - Multiple search queries")
        print("  5 - JSON export")
        print("  6 - Data analysis")
        print("\nExample: python examples.py 1")
