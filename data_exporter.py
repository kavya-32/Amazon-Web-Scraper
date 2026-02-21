import csv
import os
from typing import List, Dict
from datetime import datetime
import pandas as pd
from logger import logger
import config


class DataExporter:
    """Handle data export to CSV and other formats."""

    @staticmethod
    def export_to_csv(data: List[Dict], filename: str = None) -> bool:
        """
        Export product data to CSV file.
        
        Args:
            data: List of product dictionaries
            filename: Output filename (uses default from config if not specified)
            
        Returns:
            True if successful, False otherwise
        """
        if not data:
            logger.warning("No data to export")
            return False
        
        filename = filename or config.OUTPUT_FILENAME
        
        try:
            # Convert to DataFrame for better handling
            df = pd.DataFrame(data)
            
            # Save to CSV
            df.to_csv(
                filename,
                index=False,
                encoding=config.OUTPUT_ENCODING,
                quoting=csv.QUOTE_ALL
            )
            
            logger.info(f"Successfully exported {len(data)} products to '{filename}'")
            logger.info(f"File size: {os.path.getsize(filename) / 1024:.2f} KB")
            
            return True
        
        except Exception as e:
            logger.error(f"Error exporting to CSV: {str(e)}")
            return False

    @staticmethod
    def export_to_json(data: List[Dict], filename: str = None) -> bool:
        """
        Export product data to JSON file.
        
        Args:
            data: List of product dictionaries
            filename: Output filename
            
        Returns:
            True if successful, False otherwise
        """
        if not data:
            logger.warning("No data to export")
            return False
        
        filename = filename or "Amazon_Data.json"
        
        try:
            import json
            
            with open(filename, 'w', encoding=config.OUTPUT_ENCODING) as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Successfully exported {len(data)} products to '{filename}'")
            return True
        
        except Exception as e:
            logger.error(f"Error exporting to JSON: {str(e)}")
            return False

    @staticmethod
    def clean_data(data: List[Dict]) -> List[Dict]:
        """
        Clean and validate product data.
        
        Args:
            data: Raw product data
            
        Returns:
            Cleaned product data
        """
        cleaned = []
        
        for item in data:
            try:
                # Remove duplicates
                if item not in cleaned:
                    cleaned.append(item)
            except Exception as e:
                logger.warning(f"Error cleaning item: {str(e)}")
                continue
        
        logger.info(f"Cleaned data: {len(cleaned)} unique products out of {len(data)}")
        return cleaned

    @staticmethod
    def get_export_stats(data: List[Dict]) -> Dict:
        """
        Generate statistics about the exported data.
        
        Args:
            data: Product data
            
        Returns:
            Dictionary with statistics
        """
        stats = {
            'total_products': len(data),
            'export_time': datetime.now().isoformat(),
            'in_stock': 0,
            'out_of_stock': 0,
            'availability_unknown': 0
        }
        
        for item in data:
            availability = item.get('Availability', 'Unknown').lower()
            if 'in stock' in availability:
                stats['in_stock'] += 1
            elif 'out of stock' in availability:
                stats['out_of_stock'] += 1
            else:
                stats['availability_unknown'] += 1
        
        return stats

    @staticmethod
    def print_export_summary(data: List[Dict], stats: Dict = None):
        """
        Print summary of exported data.
        
        Args:
            data: Product data
            stats: Statistics dictionary
        """
        stats = stats or DataExporter.get_export_stats(data)
        
        print("\n" + "="*60)
        print("EXPORT SUMMARY")
        print("="*60)
        print(f"Total Products Extracted: {stats['total_products']}")
        print(f"In Stock: {stats['in_stock']}")
        print(f"Out of Stock: {stats['out_of_stock']}")
        print(f"Availability Unknown: {stats['availability_unknown']}")
        print(f"Export Time: {stats['export_time']}")
        print(f"Output File: {config.OUTPUT_FILENAME}")
        print("="*60 + "\n")
