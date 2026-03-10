"""
Website Crawler Module using Playwright
Extracts promotional content from competitor websites
"""
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
from bs4 import BeautifulSoup
import re
from typing import Dict, List, Optional
import time


class WebsiteCrawlerError(Exception):
    """Custom exception for website crawler errors"""
    pass


# Keywords to identify promotional content (strict filtering)
PROMO_KEYWORDS = [
    'offer', 'discount', 'deal', 'buy', 'free', 'combo', 
    'special', 'sale', 'save', 'off', '₹', '%',
    'limited', 'exclusive', 'bonus', 'coupon', 'promo'
]

# Negative keywords to filter out non-promotions
NEGATIVE_KEYWORDS = [
    'service', 'consulting', 'software', 'portfolio', 'about us',
    'contact', 'login', 'sign up', 'subscribe', 'newsletter',
    'privacy', 'terms', 'cookie', 'copyright', 'careers'
]


def clean_text(text: str) -> str:
    """
    Clean and normalize extracted text.
    
    Args:
        text: Raw text string
    
    Returns:
        Cleaned text
    """
    if not text:
        return ""
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove special characters but keep currency symbols
    text = re.sub(r'[^\w\s₹$€£¥.,!?%-]', '', text)
    
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()


def contains_promo_keyword(text: str, keywords: List[str] = PROMO_KEYWORDS) -> bool:
    """
    Check if text contains any promotional keywords and no negative keywords.
    
    Args:
        text: Text to check
        keywords: List of keywords to search for
    
    Returns:
        True if text contains at least one promo keyword and no negative keywords
    """
    text_lower = text.lower()
    
    # Must have at least one promo keyword
    has_promo = any(keyword in text_lower for keyword in keywords)
    if not has_promo:
        return False
    
    # Must NOT have negative keywords
    has_negative = any(neg in text_lower for neg in NEGATIVE_KEYWORDS)
    if has_negative:
        return False
    
    # Should have price indicators or strong promo words
    strong_indicators = ['₹', '$', '%', 'off', 'free', 'discount', 'deal', 'buy']
    has_strong = any(ind in text_lower for ind in strong_indicators)
    
    return has_strong


def extract_promotional_text(html_content: str, max_promotions: int = 3) -> List[str]:
    """
    Extract promotional text from HTML content with strict filtering.
    
    Args:
        html_content: HTML content as string
        max_promotions: Maximum number of promotions to return (default: 3)
    
    Returns:
        List of promotional text snippets
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Remove script and style elements
    for script in soup(['script', 'style', 'nav', 'footer', 'header']):
        script.decompose()
    
    promotions = []
    seen_texts = set()  # Avoid duplicates
    
    # Strategy 1: Look for common promotional HTML elements
    promo_selectors = [
        'div[class*="promo"]',
        'div[class*="offer"]',
        'div[class*="deal"]',
        'div[class*="banner"]',
        'section[class*="promo"]',
        'section[class*="offer"]',
        'a[class*="offer"]',
        'span[class*="discount"]',
        '.promotion',
        '.special-offer',
        '.deal',
        '[data-promo]',
        '[data-offer]'
    ]
    
    for selector in promo_selectors:
        try:
            elements = soup.select(selector)
            for element in elements:
                text = clean_text(element.get_text())
                if text and len(text) > 10 and len(text) < 200:  # Reasonable length
                    if text not in seen_texts:
                        if contains_promo_keyword(text):
                            promotions.append(text)
                            seen_texts.add(text)
                            if len(promotions) >= max_promotions:
                                return promotions
        except:
            continue
    
    # Strategy 2: Extract from headings and paragraphs
    for tag in ['h1', 'h2', 'h3', 'h4', 'p', 'li', 'span', 'div']:
        elements = soup.find_all(tag)
        for element in elements:
            text = clean_text(element.get_text())
            
            # Skip very short or very long text
            if not text or len(text) < 15 or len(text) > 200:
                continue
            
            # Skip if already seen
            if text in seen_texts:
                continue
            
            # Check if contains promotional keywords (strict filtering)
            if contains_promo_keyword(text):
                promotions.append(text)
                seen_texts.add(text)
                
                if len(promotions) >= max_promotions:
                    return promotions
    
    return promotions


def extract_recent_update(html_content: str) -> Optional[str]:
    """
    Extract recent update or announcement if no promotions found.
    Fallback to show latest content from website.
    
    Args:
        html_content: HTML content as string
    
    Returns:
        Recent update text or None
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Remove noise
    for script in soup(['script', 'style', 'nav', 'footer', 'header']):
        script.decompose()
    
    # Look for recent content in headings or first paragraphs
    for tag in ['h1', 'h2', 'h3', 'p']:
        elements = soup.find_all(tag, limit=10)
        for element in elements:
            text = clean_text(element.get_text())
            
            # Good length and meaningful
            if text and 20 <= len(text) <= 150:
                # Avoid navigation/generic text
                lower = text.lower()
                skip_words = ['home', 'about', 'contact', 'login', 'menu', 'search']
                if not any(word == lower for word in skip_words):
                    return text
    
    return None


def crawl_website_fallback(website_url: str, timeout: int = 10) -> Optional[str]:
    """
    Fallback method using requests library for simple sites.
    
    Args:
        website_url: URL to crawl
        timeout: Request timeout in seconds
    
    Returns:
        HTML content or None
    """
    import requests
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
        
        response = requests.get(website_url, headers=headers, timeout=timeout, allow_redirects=True)
        response.raise_for_status()
        
        return response.text
    except:
        return None


def crawl_website(competitor_info: Dict, timeout: int = 2000, headless: bool = True, use_fallback: bool = True) -> Dict:
    """
    Crawl a competitor website and extract promotional content.
    Optimized for speed - 2 second timeout per site.
    
    Args:
        competitor_info: Dictionary with 'name' and 'website' keys
        timeout: Page load timeout in milliseconds (default: 2000ms = 2 seconds)
        headless: Run browser in headless mode
        use_fallback: Try requests fallback if Playwright fails
    
    Returns:
        Dictionary with competitor name, website, and promotions list
    
    Example:
        >>> data = crawl_website({"name": "Pizza Hut", "website": "https://www.pizzahut.com"})
        >>> print(data)
        {
            "competitor": "Pizza Hut",
            "website": "https://www.pizzahut.com",
            "promotions": ["Buy 1 Get 1 Free on Large Pizzas"]
        }
    
    Raises:
        WebsiteCrawlerError: If crawling fails
    """
    competitor_name = competitor_info.get('name', 'Unknown')
    website_url = competitor_info.get('website')
    
    if not website_url:
        raise WebsiteCrawlerError(f"No website URL provided for {competitor_name}")
    
    print(f"Crawling: {competitor_name} - {website_url}")
    
    result = {
        "competitor": competitor_name,
        "website": website_url,
        "promotions": [],
        "status": "failed",
        "error": None
    }
    
    html_content = None
    playwright_failed = False
    
    # Try Playwright first
    try:
        with sync_playwright() as p:
            # Launch browser with better anti-detection
            browser = p.chromium.launch(
                headless=headless,
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--disable-dev-shm-usage',
                    '--no-sandbox'
                ]
            )
            
            context = browser.new_context(
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
                viewport={'width': 1920, 'height': 1080},
                locale='en-US',
                timezone_id='America/New_York'
            )
            
            # Add extra headers
            context.set_extra_http_headers({
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
            })
            
            page = context.new_page()
            
            # Mask automation
            page.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """)
            
            # Set timeout
            page.set_default_timeout(timeout)
            
            try:
                # Navigate to website with less strict waiting
                response = page.goto(website_url, wait_until='domcontentloaded', timeout=timeout)
                
                if not response or response.status >= 400:
                    raise Exception(f"HTTP {response.status if response else 'No response'}")
                
                # Minimal wait for dynamic content (500ms)
                page.wait_for_timeout(500)
                
                # Get page content
                html_content = page.content()
                
            except PlaywrightTimeoutError:
                playwright_failed = True
                result['error'] = 'Page load timeout'
                result['status'] = 'timeout'
                print(f"  ⚠ Playwright timeout")
            
            except Exception as e:
                playwright_failed = True
                result['error'] = str(e)
                result['status'] = 'error'
                print(f"  ⚠ Playwright error: {str(e)[:50]}")
            
            finally:
                # Cleanup
                try:
                    page.close()
                    context.close()
                    browser.close()
                except:
                    pass
    
    except Exception as e:
        playwright_failed = True
        result['error'] = f"Browser launch error: {str(e)}"
        print(f"  ⚠ Playwright failed")
    
    # Try fallback if Playwright failed
    if playwright_failed and use_fallback:
        print(f"  → Trying fallback method...")
        html_content = crawl_website_fallback(website_url, timeout=2)
        
        if html_content:
            result['error'] = None
            result['status'] = 'success_fallback'
            print(f"  ✓ Fallback successful")
        else:
            print(f"  ✗ Fallback also failed")
    
    # Extract promotions if we have content
    if html_content:
        try:
            promotions = extract_promotional_text(html_content, max_promotions=3)
            result['promotions'] = promotions
            
            # If no promotions found, try to extract recent update
            if len(promotions) == 0:
                recent_update = extract_recent_update(html_content)
                if recent_update:
                    result['promotions'] = [f"Recent Update: {recent_update}"]
                    print(f"  ℹ️  No clear promotions, extracted recent update")
                else:
                    print(f"  ℹ️  No promotions or updates found")
            else:
                print(f"  ✓ Found {len(promotions)} promotions")
            
            if result['status'] != 'success_fallback':
                result['status'] = 'success'
        
        except Exception as e:
            result['error'] = f"Extraction error: {str(e)}"
            print(f"  ✗ Extraction failed: {str(e)}")
    
    return result


def batch_crawl_websites(competitors: List[Dict], delay: float = 2.0, max_workers: int = 1) -> List[Dict]:
    """
    Crawl multiple competitor websites.
    
    Args:
        competitors: List of competitor dictionaries with 'name' and 'website'
        delay: Delay between crawls in seconds
        max_workers: Number of concurrent crawlers (default: 1 for sequential)
    
    Returns:
        List of crawl results
    
    Example:
        >>> competitors = [
        ...     {"name": "Pizza Hut", "website": "https://pizzahut.com"},
        ...     {"name": "Dominos", "website": "https://dominos.com"}
        ... ]
        >>> results = batch_crawl_websites(competitors)
    """
    results = []
    
    print(f"\n{'='*70}")
    print(f"CRAWLING {len(competitors)} COMPETITOR WEBSITES")
    print(f"{'='*70}\n")
    
    for i, competitor in enumerate(competitors, 1):
        print(f"[{i}/{len(competitors)}] ", end="")
        
        try:
            result = crawl_website(competitor)
            results.append(result)
        
        except WebsiteCrawlerError as e:
            print(f"  ✗ Crawler error: {e}")
            results.append({
                "competitor": competitor.get('name', 'Unknown'),
                "website": competitor.get('website', 'N/A'),
                "promotions": [],
                "status": "error",
                "error": str(e)
            })
        
        except Exception as e:
            print(f"  ✗ Unexpected error: {e}")
            results.append({
                "competitor": competitor.get('name', 'Unknown'),
                "website": competitor.get('website', 'N/A'),
                "promotions": [],
                "status": "error",
                "error": str(e)
            })
        
        # Delay between requests
        if i < len(competitors):
            time.sleep(delay)
    
    # Summary
    successful = len([r for r in results if r['status'] == 'success'])
    total_promos = sum(len(r['promotions']) for r in results)
    
    print(f"\n{'='*70}")
    print(f"CRAWL SUMMARY")
    print(f"{'='*70}")
    print(f"Total websites: {len(competitors)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(competitors) - successful}")
    print(f"Total promotions found: {total_promos}")
    print(f"{'='*70}\n")
    
    return results


if __name__ == "__main__":
    # Quick test
    print("Testing Website Crawler...\n")
    
    test_competitor = {
        "name": "Pizza Hut",
        "website": "https://www.pizzahut.com"
    }
    
    try:
        result = crawl_website(test_competitor)
        
        print("\n" + "="*70)
        print("CRAWL RESULT")
        print("="*70)
        print(f"Competitor: {result['competitor']}")
        print(f"Website: {result['website']}")
        print(f"Status: {result['status']}")
        
        if result['error']:
            print(f"Error: {result['error']}")
        
        print(f"\nPromotions found: {len(result['promotions'])}")
        if result['promotions']:
            print("\nPromotional Content:")
            for i, promo in enumerate(result['promotions'], 1):
                print(f"  {i}. {promo}")
        else:
            print("\nNo promotions found.")
    
    except Exception as e:
        print(f"Test failed: {e}")
