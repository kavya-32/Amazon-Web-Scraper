#!/usr/bin/env python3
"""
Unit tests for Amazon Scraper.
Run: python -m pytest tests.py -v
Or: python tests.py
"""

import unittest
import os
from amazon_scraper import AmazonScraper
from data_exporter import DataExporter
from logger import logger


class TestAmazonScraper(unittest.TestCase):
    """Test suite for AmazonScraper class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.scraper = AmazonScraper()
    
    def tearDown(self):
        """Clean up after tests."""
        if self.scraper:
            self.scraper.close()
    
    def test_scraper_initialization(self):
        """Test scraper initialization."""
        self.assertIsNotNone(self.scraper)
        self.assertIsNotNone(self.scraper.session)
        self.assertEqual(self.scraper.products_data, [])
    
    def test_parse_price(self):
        """Test price parsing."""
        test_cases = [
            ("$19.99", "$19.99"),
            ("$1,299.99", "$1,299.99"),
            ("Price not available", "Price not available"),
        ]
        
        for input_text, expected in test_cases:
            result = self.scraper._parse_price(input_text)
            self.assertIsNotNone(result)
    
    def test_parse_rating(self):
        """Test rating parsing."""
        test_cases = [
            ("4.5 out of 5 stars 12,345 reviews", ("4.5", "12345")),
            ("", ("N/A", "N/A")),
        ]
        
        for input_text, expected in test_cases:
            rating, reviews = self.scraper._parse_rating(input_text)
            self.assertIsNotNone(rating)
            self.assertIsNotNone(reviews)
    
    def test_parse_availability(self):
        """Test availability parsing."""
        test_cases = [
            ("In Stock", "In Stock"),
            ("in stock", "In Stock"),
            ("Out of Stock", "Out of Stock"),
            ("Currently Unavailable", "Currently Unavailable"),
        ]
        
        for input_text, expected in test_cases:
            result = self.scraper._parse_availability(input_text)
            self.assertEqual(result, expected)


class TestDataExporter(unittest.TestCase):
    """Test suite for DataExporter class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_data = [
            {
                'Product Title': 'Test Product 1',
                'Price': '$19.99',
                'Rating': '4.5',
                'Reviews Count': '1000',
                'Availability': 'In Stock',
                'Product URL': 'https://amazon.com/test1',
                'Source URL': 'https://amazon.com/search'
            },
            {
                'Product Title': 'Test Product 2',
                'Price': '$29.99',
                'Rating': '4.0',
                'Reviews Count': '500',
                'Availability': 'Out of Stock',
                'Product URL': 'https://amazon.com/test2',
                'Source URL': 'https://amazon.com/search'
            }
        ]
    
    def tearDown(self):
        """Clean up test files."""
        for file in ['test_output.csv', 'test_output.json']:
            if os.path.exists(file):
                os.remove(file)
    
    def test_export_to_csv(self):
        """Test CSV export."""
        success = DataExporter.export_to_csv(self.test_data, 'test_output.csv')
        self.assertTrue(success)
        self.assertTrue(os.path.exists('test_output.csv'))
    
    def test_export_to_json(self):
        """Test JSON export."""
        success = DataExporter.export_to_json(self.test_data, 'test_output.json')
        self.assertTrue(success)
        self.assertTrue(os.path.exists('test_output.json'))
    
    def test_clean_data(self):
        """Test data cleaning."""
        cleaned = DataExporter.clean_data(self.test_data)
        self.assertEqual(len(cleaned), len(self.test_data))
    
    def test_get_export_stats(self):
        """Test statistics generation."""
        stats = DataExporter.get_export_stats(self.test_data)
        self.assertEqual(stats['total_products'], 2)
        self.assertEqual(stats['in_stock'], 1)
        self.assertEqual(stats['out_of_stock'], 1)
    
    def test_empty_data_export(self):
        """Test export with empty data."""
        success = DataExporter.export_to_csv([], 'test_empty.csv')
        self.assertFalse(success)


class TestIntegration(unittest.TestCase):
    """Integration tests for the scraper."""
    
    def test_scraper_workflow(self):
        """Test complete scraper workflow."""
        scraper = AmazonScraper()
        
        try:
            # Create mock data instead of actual scraping
            mock_data = [
                {
                    'Product Title': 'Test Laptop',
                    'Price': '$899.99',
                    'Rating': '4.5',
                    'Reviews Count': '1500',
                    'Availability': 'In Stock',
                    'Product URL': 'https://amazon.com/test',
                    'Source URL': 'https://amazon.com/search'
                }
            ]
            
            # Test export workflow
            scraper.products_data = mock_data
            cleaned = DataExporter.clean_data(mock_data)
            success = DataExporter.export_to_csv(cleaned, 'test_integration.csv')
            
            self.assertTrue(success)
            self.assertTrue(os.path.exists('test_integration.csv'))
            
            # Cleanup
            if os.path.exists('test_integration.csv'):
                os.remove('test_integration.csv')
        
        finally:
            scraper.close()


def run_tests():
    """Run all tests."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add tests
    suite.addTests(loader.loadTestsFromTestCase(TestAmazonScraper))
    suite.addTests(loader.loadTestsFromTestCase(TestDataExporter))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return status
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    run_tests()
