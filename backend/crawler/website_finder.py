"""
Website Finder Module using DuckDuckGo HTML Search
Finds official websites for businesses without requiring an API key
"""
import requests
from bs4 import BeautifulSoup
import time
import re
from typing import Optional, Dict
from urllib.parse import quote_plus, urlparse, unquote


class WebsiteFinderError(Exception):
    """Custom exception for website finder errors"""
    pass


def construct_likely_urls(business_name: str) -> list:
    """
    Construct likely URLs for a business based on its name.
    
    Args:
        business_name: Name of the business
    
    Returns:
        List of probable URLs to try
    """
    # Clean business name
    name = business_name.lower()
    name = re.sub(r'[^\w\s]', '', name)  # Remove special chars
    name = name.replace(' ', '')
    
    # Common domain patterns
    extensions = ['.com', '.co.in', '.in', '.net']
    urls = []
    
    for ext in extensions:
        urls.append(f"https://www.{name}{ext}")
        urls.append(f"https://{name}{ext}")
    
    return urls


def verify_url(url: str, timeout: int = 5) -> bool:
    """
    Check if a URL is valid and accessible.
    
    Args:
        url: URL to verify
        timeout: Request timeout in seconds
    
    Returns:
        True if URL is accessible, False otherwise
    """
    try:
        response = requests.head(url, timeout=timeout, allow_redirects=True,
                                headers={'User-Agent': 'Mozilla/5.0'})
        return response.status_code == 200
    except:
        try:
            # Try GET if HEAD fails
            response = requests.get(url, timeout=timeout, allow_redirects=True,
                                   headers={'User-Agent': 'Mozilla/5.0'})
            return response.status_code == 200
        except:
            return False


def verify_website_content(url: str, business_name: str, location: str, business_type: str = None) -> bool:
    """
    Verify if website content actually matches the business.
    Checks for business name, location, and business type keywords.
    
    Args:
        url: Website URL to verify
        business_name: Expected business name
        location: Expected location (city/area)
        business_type: Optional business type (e.g., 'restaurant', 'hotel')
    
    Returns:
        True if website content matches business context, False otherwise
    """
    try:
        response = requests.get(url, timeout=10, allow_redirects=True,
                              headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        
        if response.status_code != 200:
            return False
        
        # Get page content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract text from common locations
        text_content = ""
        
        # Title
        if soup.title:
            text_content += soup.title.string.lower() if soup.title.string else ""
        
        # Meta description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc and meta_desc.get('content'):
            text_content += " " + meta_desc.get('content').lower()
        
        # Headers (h1, h2)
        for header in soup.find_all(['h1', 'h2'], limit=10):
            text_content += " " + header.get_text().lower()
        
        # Main content (first 2000 chars)
        body_text = soup.get_text()[:2000].lower()
        text_content += " " + body_text
        
        # Clean business name for matching
        business_words = re.sub(r'[^\w\s]', '', business_name.lower()).split()
        location_clean = location.lower()
        
        # Scoring system
        score = 0
        
        # Check business name (at least 50% of words should match)
        matching_words = sum(1 for word in business_words if len(word) > 2 and word in text_content)
        if len(business_words) > 0:
            name_match_ratio = matching_words / len(business_words)
            if name_match_ratio >= 0.5:
                score += 3
            elif matching_words > 0:
                score += 1
        
        # Check location
        if location_clean in text_content:
            score += 2
        
        # Check business type if provided
        if business_type:
            business_keywords = {
                'restaurant': ['restaurant', 'food', 'menu', 'cuisine', 'dining', 'breakfast', 'lunch', 'dinner'],
                'hotel': ['hotel', 'rooms', 'booking', 'accommodation', 'stay', 'check-in'],
                'cafe': ['cafe', 'coffee', 'espresso', 'latte', 'beverages'],
                'bakery': ['bakery', 'cake', 'pastry', 'bread', 'baked']
            }
            
            keywords = business_keywords.get(business_type.lower(), [])
            keyword_matches = sum(1 for kw in keywords if kw in text_content)
            if keyword_matches >= 2:
                score += 2
            elif keyword_matches > 0:
                score += 1
        
        # Negative signals (website is definitely wrong)
        wrong_signals = [
            'software development', 'web design', 'consulting firm',
            'byron bay', 'australia', 'cloud infrastructure',
            'portfolio', 'case studies', 'our projects'
        ]
        
        wrong_count = sum(1 for signal in wrong_signals if signal in text_content)
        if wrong_count >= 2:
            return False
        
        # Need at least score of 3 to consider it a match
        return score >= 3
        
    except Exception as e:
        # If we can't verify, assume it's wrong
        return False


def find_website(business_name: str, location: str, business_type: str = None, max_retries: int = 3) -> Optional[str]:
    """
    Find the official website of a business using multiple strategies.
    Verifies that the website content actually matches the business.
    
    Args:
        business_name: Name of the business (e.g., "Dominos Pizza")
        location: Location of the business (e.g., "Coimbatore")
        business_type: Type of business (e.g., "restaurant", "hotel")
        max_retries: Maximum number of retry attempts
    
    Returns:
        Website URL as string, or None if not found or doesn't match
    
    Example:
        >>> url = find_website("Dominos Pizza", "Coimbatore", "restaurant")
        >>> print(url)
        https://www.dominos.co.in
    """
    print(f"🔍 Finding website for: {business_name} in {location}")
    
    # Strategy 1: Try constructed URLs first (fastest)
    likely_urls = construct_likely_urls(business_name)
    for url in likely_urls:
        if verify_url(url):
            # Verify content matches business
            if verify_website_content(url, business_name, location, business_type):
                print(f"✅ Found and verified: {url}")
                return url
            else:
                print(f"❌ URL accessible but content doesn't match: {url}")
    
    # Strategy 2: Use Google search (more reliable than DuckDuckGo)
    try:
        result = _search_google(business_name, location)
        if result:
            # Verify content matches business
            if verify_website_content(result, business_name, location, business_type):
                print(f"✅ Found via Google and verified: {result}")
                return result
            else:
                print(f"❌ Google result doesn't match business: {result}")
    except Exception as e:
        pass
    
    # Strategy 3: Try DuckDuckGo as fallback
    try:
        result = _search_duckduckgo(business_name, location)
        if result:
            # Verify content matches business
            if verify_website_content(result, business_name, location, business_type):
                print(f"✅ Found via DuckDuckGo and verified: {result}")
                return result
            else:
                print(f"❌ DuckDuckGo result doesn't match business: {result}")
    except Exception as e:
        pass
    
    print(f"⚠️ No verified website found for {business_name}")
    return None


def _search_google(business_name: str, location: str) -> Optional[str]:
    """Search Google for business website."""
    query = f"{business_name} official website"
    encoded_query = quote_plus(query)
    search_url = f"https://www.google.com/search?q={encoded_query}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find search result links
        # Google uses various div classes for results
        for div in soup.find_all('div', class_='g'):
            link = div.find('a', href=True)
            if link:
                href = link['href']
                if href.startswith('http'):
                    parsed = urlparse(href)
                    
                    # Skip common non-official sites
                    skip_domains = ['google.com', 'facebook.com', 'twitter.com', 
                                  'instagram.com', 'youtube.com', 'wikipedia.org', 
                                  'linkedin.com', 'tripadvisor.', 'yelp.', 'zomato.']
                    
                    if not any(domain in parsed.netloc.lower() for domain in skip_domains):
                        return href
        
        # Alternative: Look for cite tags (Google often shows URLs in cite tags)
        for cite in soup.find_all('cite'):
            url_text = cite.get_text()
            if url_text:
                # Clean and construct full URL
                url_text = url_text.split(' ›')[0]  # Remove breadcrumb
                if not url_text.startswith('http'):
                    url_text = 'https://' + url_text
                
                parsed = urlparse(url_text)
                if parsed.netloc:
                    return url_text
        
    except Exception as e:
        pass
    
    return None


def _search_duckduckgo(business_name: str, location: str) -> Optional[str]:
    """Search DuckDuckGo for business website."""
    query = f"{business_name} official website"
    encoded_query = quote_plus(query)
    search_url = f"https://lite.duckduckgo.com/lite/?q={encoded_query}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        links = soup.find_all('a', href=True)
        
        for link in links:
            href = link.get('href', '')
            
            # Skip internal links
            if any(x in href for x in ['duckduckgo.com', 'javascript:', 'mailto:', '?q=']):
                continue
            
            if href.startswith('http'):
                parsed = urlparse(href)
                
                # Skip common non-official sites
                skip_domains = ['facebook.com', 'twitter.com', 'instagram.com',
                              'youtube.com', 'wikipedia.org', 'linkedin.com']
                
                if not any(domain in parsed.netloc.lower() for domain in skip_domains):
                    return href
        
    except Exception as e:
        pass
    
    return None


def find_website_with_details(business_name: str, location: str) -> Dict[str, Optional[str]]:
    """
    Find the official website and return detailed information.
    
    Args:
        business_name: Name of the business
        location: Location of the business
    
    Returns:
        Dictionary with business name and website URL
    
    Example:
        >>> result = find_website_with_details("Dominos Pizza", "Coimbatore")
        >>> print(result)
        {"name": "Dominos Pizza", "website": "https://www.dominos.co.in"}
    """
    website = find_website(business_name, location)
    
    return {
        "name": business_name,
        "website": website
    }


def batch_find_websites(competitors: list, location: str, delay: float = 2.0) -> list:
    """
    Find websites for multiple competitors.
    
    Args:
        competitors: List of competitor names or dictionaries with 'name' key
        location: Location for all competitors
        delay: Delay between requests to avoid rate limiting (seconds)
    
    Returns:
        List of dictionaries with name and website
    
    Example:
        >>> competitors = ["Dominos Pizza", "Pizza Hut", "KFC"]
        >>> results = batch_find_websites(competitors, "Coimbatore")
    """
    results = []
    
    for i, competitor in enumerate(competitors):
        # Extract business name if competitor is a dict
        if isinstance(competitor, dict):
            business_name = competitor.get('name', str(competitor))
        else:
            business_name = str(competitor)
        
        print(f"[{i+1}/{len(competitors)}] Searching website for: {business_name}")
        
        try:
            result = find_website_with_details(business_name, location)
            results.append(result)
            
            if result['website']:
                print(f"  ✓ Found: {result['website']}")
            else:
                print(f"  ✗ No website found")
        
        except WebsiteFinderError as e:
            print(f"  ✗ Error: {e}")
            results.append({
                "name": business_name,
                "website": None,
                "error": str(e)
            })
        
        # Delay between requests to be respectful
        if i < len(competitors) - 1:
            time.sleep(delay)
    
    return results


if __name__ == "__main__":
    # Quick test
    print("Testing Website Finder...")
    print("=" * 60)
    
    # Test single business
    test_cases = [
        ("Dominos Pizza", "Coimbatore"),
        ("Pizza Hut", "Coimbatore"),
        ("Starbucks", "Coimbatore")
    ]
    
    for business, location in test_cases:
        print(f"\nSearching for: {business} in {location}")
        try:
            result = find_website_with_details(business, location)
            print(f"Result: {result}")
        except WebsiteFinderError as e:
            print(f"Error: {e}")
        
        time.sleep(2)  # Delay between tests
