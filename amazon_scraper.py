import requests
from bs4 import BeautifulSoup
import time
import random
from typing import List, Dict, Optional
from urllib.parse import urljoin
from logger import logger
import config


class AmazonScraper:
    """Production-ready Amazon web scraper for extracting product information."""

    def __init__(self):
        """Initialize the scraper with configuration and session setup."""
        self.session = requests.Session()
        self.session.headers.update(config.HEADERS)
        self.products_data = []
        self.session.timeout = config.REQUEST_TIMEOUT

    def _get_random_delay(self) -> float:
        """Get a random delay to avoid detection."""
        return random.uniform(config.RANDOM_DELAY[0], config.RANDOM_DELAY[1])

    def _fetch_page(self, url: str, retries: int = config.MAX_RETRIES) -> Optional[str]:
        """
        Fetch a page with retry logic.
        
        Args:
            url: URL to fetch
            retries: Number of retries on failure
            
        Returns:
            HTML content or None if failed
        """
        for attempt in range(retries):
            try:
                logger.info(f"Fetching URL: {url} (Attempt {attempt + 1}/{retries})")
                response = self.session.get(url, timeout=config.REQUEST_TIMEOUT)
                response.raise_for_status()
                logger.info(f"Successfully fetched: {url}")
                return response.text
            except requests.exceptions.RequestException as e:
                logger.warning(f"Error fetching {url}: {str(e)}")
                if attempt < retries - 1:
                    wait_time = config.RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    logger.info(f"Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    logger.error(f"Failed to fetch {url} after {retries} attempts")
                    return None

    def _parse_price(self, price_text: str) -> str:
        """
        Parse price from text.
        
        Args:
            price_text: Raw price text
            
        Returns:
            Cleaned price string
        """
        return price_text.strip() if price_text else "N/A"

    def _parse_rating(self, rating_text: str) -> tuple[str, str]:
        """
        Parse rating and review count.
        
        Args:
            rating_text: Raw rating text
            
        Returns:
            Tuple of (rating, review_count)
        """
        if not rating_text:
            return "N/A", "N/A"
        
        try:
            # Extract rating (first part before "out of")
            parts = rating_text.split()
            rating = parts[0] if parts else "N/A"
            
            # Extract review count (look for number followed by "reviews")
            review_count = "N/A"
            for i, part in enumerate(parts):
                if "reviews" in part.lower() and i > 0:
                    review_count = parts[i - 1].replace(",", "")
                    break
            
            return rating, review_count
        except Exception as e:
            logger.warning(f"Error parsing rating: {str(e)}")
            return "N/A", "N/A"

    def _parse_availability(self, availability_text: str) -> str:
        """
        Parse availability status.
        
        Args:
            availability_text: Raw availability text
            
        Returns:
            Availability status
        """
        if not availability_text:
            return "Unknown"
        
        availability_text = availability_text.lower().strip()
        
        if "in stock" in availability_text:
            return "In Stock"
        elif "out of stock" in availability_text:
            return "Out of Stock"
        elif "currently unavailable" in availability_text:
            return "Currently Unavailable"
        else:
            return availability_text.capitalize()

    def _extract_products_from_page(self, html: str, url: str) -> List[Dict]:
        """
        Extract product information from the HTML page.
        
        Args:
            html: HTML content of the page
            url: URL of the page
            
        Returns:
            List of dictionaries containing product data
        """
        products = []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            product_containers = soup.select(config.PRODUCT_CONTAINER_SELECTOR)
            
            logger.info(f"Found {len(product_containers)} products on page")
            
            for container in product_containers:
                try:
                    # Extract title
                    title_elem = container.select_one(config.TITLE_SELECTOR)
                    title = title_elem.get_text(strip=True) if title_elem else "N/A"
                    
                    # Extract price
                    price_elem = container.select_one(config.PRICE_SELECTOR)
                    price = self._parse_price(price_elem.get_text(strip=True) if price_elem else "N/A")
                    
                    # Extract rating and reviews
                    rating_elem = container.select_one(config.RATING_SELECTOR)
                    rating_text = rating_elem.get_text(strip=True) if rating_elem else ""
                    rating, reviews = self._parse_rating(rating_text)
                    
                    # Extract availability - improved selector
                    availability = "N/A"
                    availability_elements = container.find_all(string=True)
                    for elem in availability_elements:
                        text = elem.strip().lower()
                        if "in stock" in text or "out of stock" in text or "unavailable" in text:
                            availability = self._parse_availability(elem.strip())
                            break
                    
                    # Get product URL
                    product_link_elem = container.find('a', class_='a-link-normal')
                    product_url = urljoin(config.AMAZON_BASE_URL, product_link_elem['href']) if product_link_elem else "N/A"
                    
                    product_data = {
                        'Product Title': title,
                        'Price': price,
                        'Rating': rating,
                        'Reviews Count': reviews,
                        'Availability': availability,
                        'Product URL': product_url,
                        'Source URL': url
                    }
                    
                    products.append(product_data)
                    logger.debug(f"Extracted product: {title}")
                    
                except Exception as e:
                    logger.warning(f"Error extracting product data: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"Error parsing HTML: {str(e)}")
        
        return products

    def scrape_search_results(self, search_query: str, pages: int = 1) -> List[Dict]:
        """
        Scrape Amazon search results for a given query.
        
        Args:
            search_query: Search query string
            pages: Number of pages to scrape
            
        Returns:
            List of product dictionaries
        """
        self.products_data = []
        logger.info(f"Starting scrape for query: '{search_query}' ({pages} page(s))")
        
        for page in range(1, pages + 1):
            # Add delay between requests
            if page > 1:
                delay = self._get_random_delay()
                logger.info(f"Waiting {delay:.2f} seconds before next request...")
                time.sleep(delay)
            
            # Build URL for the specific page
            url = f"{config.AMAZON_SEARCH_URL}?k={search_query}&page={page}"
            
            # Fetch page
            html = self._fetch_page(url)
            if not html:
                logger.warning(f"Skipping page {page} due to fetch failure")
                continue
            
            # Extract products
            page_products = self._extract_products_from_page(html, url)
            self.products_data.extend(page_products)
            
            logger.info(f"Page {page}: Extracted {len(page_products)} products (Total: {len(self.products_data)})")
        
        logger.info(f"Scraping completed. Total products: {len(self.products_data)}")
        return self.products_data

    def scrape_product_url(self, product_url: str) -> Optional[Dict]:
        """
        Scrape detailed information from a single product URL.
        
        Args:
            product_url: Direct URL to a product page
            
        Returns:
            Product data dictionary or None
        """
        logger.info(f"Scraping product: {product_url}")
        
        html = self._fetch_page(product_url)
        if not html:
            logger.error(f"Failed to fetch product page: {product_url}")
            return None
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # Extract title (usually in h1 tag on product page)
            title_elem = soup.select_one('h1 span')
            title = title_elem.get_text(strip=True) if title_elem else "N/A"
            
            # Extract price
            price_elem = soup.select_one('span.a-price-whole')
            price = self._parse_price(price_elem.get_text(strip=True) if price_elem else "N/A")
            
            # Extract rating
            rating_elem = soup.select_one('span.a-icon-star-small span')
            rating_text = rating_elem.get_text(strip=True) if rating_elem else ""
            rating, reviews = self._parse_rating(rating_text)
            
            # Extract availability
            availability = "N/A"
            availability_elem = soup.find(string=lambda text: text and ("in stock" in text.lower() or "out of stock" in text.lower()))
            if availability_elem:
                availability = self._parse_availability(availability_elem.strip())
            
            product_data = {
                'Product Title': title,
                'Price': price,
                'Rating': rating,
                'Reviews Count': reviews,
                'Availability': availability,
                'Product URL': product_url
            }
            
            logger.info(f"Successfully extracted product: {title}")
            return product_data
        
        except Exception as e:
            logger.error(f"Error extracting product details: {str(e)}")
            return None

    def close(self):
        """Close the session."""
        self.session.close()
        logger.info("Session closed")
