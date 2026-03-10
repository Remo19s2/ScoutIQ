"""
Scout Agent - Market Signal Extraction
Converts raw promotional text into structured market signals
"""
import re
from typing import Dict, List, Optional, Any
from datetime import datetime


class ScoutAgent:
    """
    Scout Agent for extracting structured signals from promotional text.
    Uses rule-based extraction with regex and keyword detection.
    """
    
    # Promotion type keywords
    PROMO_TYPES = {
        'bogo': ['buy 1 get 1', 'buy one get one', 'bogo', 'b1g1'],
        'discount': ['% off', 'percent off', 'discount', 'save', 'off'],
        'combo': ['combo', 'meal deal', 'bundle', 'package'],
        'free': ['free delivery', 'free shipping', 'no delivery charge'],
        'limited': ['limited time', 'today only', 'weekend', 'flash sale'],
        'coupon': ['coupon', 'promo code', 'code', 'voucher'],
        'deal': ['deal', 'offer', 'special', 'promotion']
    }
    
    # Product keywords
    PRODUCT_KEYWORDS = [
        'pizza', 'burger', 'sandwich', 'combo', 'meal', 'coffee', 'drink',
        'chicken', 'pasta', 'salad', 'dessert', 'side', 'appetizer',
        'large', 'medium', 'small', 'family', 'personal'
    ]
    
    # Irrelevant patterns to ignore
    IRRELEVANT_PATTERNS = [
        r'^login',
        r'^skip',
        r'^enter your',
        r'^view all',
        r'^delivery',
        r'^collect from',
        r'^\w{1,3}$',  # Very short text
        r'^find your',
        r'terms and conditions',
        r'privacy policy',
        r'copyright',
        r'all rights reserved'
    ]
    
    def __init__(self):
        self.currency_symbols = ['₹', '$', '€', '£', '¥', 'rs', 'inr', 'usd']
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        if not text:
            return ""
        
        # Convert to lowercase for processing
        text = text.strip()
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def is_relevant(self, text: str) -> bool:
        """Check if text is relevant for signal extraction."""
        text_lower = text.lower()
        
        # Skip very short or very long text
        if len(text) < 10 or len(text) > 300:
            return False
        
        # Check irrelevant patterns
        for pattern in self.IRRELEVANT_PATTERNS:
            if re.search(pattern, text_lower):
                return False
        
        return True
    
    def extract_price(self, text: str) -> Optional[float]:
        """
        Extract price from text.
        
        Returns:
            Price as float, or None if not found
        """
        text_lower = text.lower()
        
        # Pattern 1: Currency symbol followed by number (₹299, $19.99)
        pattern1 = r'[₹$€£¥]\s*(\d+(?:,\d+)*(?:\.\d{2})?)'
        matches = re.findall(pattern1, text)
        if matches:
            # Remove commas and convert to float
            price_str = matches[0].replace(',', '')
            try:
                return float(price_str)
            except:
                pass
        
        # Pattern 2: Number followed by currency (299rs, 19.99 USD)
        pattern2 = r'(\d+(?:,\d+)*(?:\.\d{2})?)\s*(?:rs|inr|usd|eur|gbp|₹|\$)'
        matches = re.findall(pattern2, text_lower)
        if matches:
            price_str = matches[0].replace(',', '')
            try:
                return float(price_str)
            except:
                pass
        
        # Pattern 3: Just numbers in promotional context
        if any(word in text_lower for word in ['deal', 'combo', 'offer', 'price', 'worth']):
            pattern3 = r'\b(\d{2,4})\b'
            matches = re.findall(pattern3, text)
            if matches:
                try:
                    return float(matches[0])
                except:
                    pass
        
        return None
    
    def extract_discount_percentage(self, text: str) -> Optional[int]:
        """Extract discount percentage from text."""
        # Pattern: XX% off, XX percent off
        pattern = r'(\d+)\s*(?:%|percent)\s*(?:off|discount)'
        matches = re.search(pattern, text.lower())
        
        if matches:
            try:
                return int(matches.group(1))
            except:
                pass
        
        return None
    
    def detect_offer_type(self, text: str) -> str:
        """
        Detect the type of offer/promotion.
        
        Returns:
            Offer type string
        """
        text_lower = text.lower()
        
        # Check each promo type
        for promo_type, keywords in self.PROMO_TYPES.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return promo_type
        
        return 'general'
    
    def extract_product(self, text: str) -> Optional[str]:
        """
        Extract product name from text.
        
        Returns:
            Product name or None
        """
        text_lower = text.lower()
        
        # Look for product keywords
        found_products = []
        for keyword in self.PRODUCT_KEYWORDS:
            if keyword in text_lower:
                found_products.append(keyword)
        
        if found_products:
            # Return the first found product, capitalized
            return found_products[0].capitalize()
        
        # Try to extract noun phrases (simple approach)
        # Look for words before "deal", "offer", "combo"
        pattern = r'(\w+(?:\s+\w+)?)\s+(?:deal|offer|combo|special|promotion)'
        matches = re.search(pattern, text_lower)
        if matches:
            product = matches.group(1).strip()
            if len(product) > 3:
                return product.title()
        
        return None
    
    def extract_signal(self, competitor: str, promotion_text: str) -> Optional[Dict[str, Any]]:
        """
        Extract a structured signal from a single promotion text.
        
        Args:
            competitor: Competitor name
            promotion_text: Promotional text
        
        Returns:
            Structured signal dictionary or None
        """
        # Clean text
        text = self.clean_text(promotion_text)
        
        # Check if relevant
        if not self.is_relevant(text):
            return None
        
        # Extract components
        price = self.extract_price(text)
        discount_pct = self.extract_discount_percentage(text)
        offer_type = self.detect_offer_type(text)
        product = self.extract_product(text)
        
        # Build signal
        signal = {
            'competitor': competitor,
            'event_type': 'promotion',
            'raw_text': text,
            'signal_text': text,
            'offer_type': offer_type,
            'product': product,
            'price': price,
            'discount_percentage': discount_pct,
            'timestamp': datetime.now().isoformat(),
            'confidence': self._calculate_confidence(text, price, product, offer_type),
            'impact_score': self._calculate_impact_score(text, discount_pct, offer_type, price)
        }
        
        return signal
    
    def _calculate_impact_score(self, text: str, discount_pct: Optional[float], 
                                 offer_type: str, price: Optional[float]) -> int:
        """
        Calculate impact score for a promotion (0-10 scale).
        
        Scoring rules:
        - 50%+ off = 9
        - BOGO = 8
        - 40%+ discount = 8
        - 30%+ discount = 7
        - Combo/deal with price = 6-7
        - 20%+ discount = 6
        - 10%+ discount = 5
        - General promotion = 3-4
        
        Args:
            text: Promotion text
            discount_pct: Discount percentage if found
            offer_type: Type of offer
            price: Price if found
        
        Returns:
            Impact score (0-10)
        """
        score = 3  # Base score
        text_lower = text.lower()
        
        # Discount percentage scoring
        if discount_pct:
            if discount_pct >= 50:
                score = 9
            elif discount_pct >= 40:
                score = 8
            elif discount_pct >= 30:
                score = 7
            elif discount_pct >= 20:
                score = 6
            elif discount_pct >= 10:
                score = 5
        
        # Offer type scoring (if no discount percentage)
        if not discount_pct:
            if offer_type == 'bogo':
                score = 8
            elif offer_type == 'combo' and price:
                score = 7
            elif offer_type == 'discount':
                score = 6
            elif 'festival' in text_lower or 'special' in text_lower:
                score = 6
            elif offer_type in ['deal', 'limited']:
                score = 5
        
        # Boost for strong keywords
        strong_keywords = ['buy 1 get 1', 'bogo', 'flash sale', 'limited time', 'festival']
        if any(kw in text_lower for kw in strong_keywords):
            score = min(score + 1, 10)
        
        # Reduce for vague/weak promotions
        weak_keywords = ['order now', 'available', 'explore', 'check out']
        if any(kw in text_lower for kw in weak_keywords) and score < 5:
            score = max(score - 1, 1)
        
        return score
    
    def _calculate_confidence(self, text: str, price: Optional[float], 
                             product: Optional[str], offer_type: str) -> float:
        """
        Calculate confidence score for the extracted signal.
        
        Returns:
            Confidence score between 0.0 and 1.0
        """
        score = 0.0
        
        # Base score
        score += 0.3
        
        # Has price
        if price is not None:
            score += 0.2
        
        # Has product
        if product is not None:
            score += 0.2
        
        # Specific offer type (not general)
        if offer_type != 'general':
            score += 0.2
        
        # Text quality (reasonable length)
        if 15 <= len(text) <= 100:
            score += 0.1
        
        return min(score, 1.0)
    
    def extract_signals(self, crawl_data: Dict) -> List[Dict[str, Any]]:
        """
        Extract structured signals from crawler data.
        
        Args:
            crawl_data: Dictionary with 'competitor' and 'promotions' keys
        
        Returns:
            List of structured signal dictionaries
        
        Example:
            >>> agent = ScoutAgent()
            >>> data = {
            ...     "competitor": "Pizza Hut",
            ...     "promotions": [
            ...         "Buy 1 Get 1 Free on Large Pizzas",
            ...         "Weekend Combo Deal ₹299"
            ...     ]
            ... }
            >>> signals = agent.extract_signals(data)
        """
        competitor = crawl_data.get('competitor', 'Unknown')
        promotions = crawl_data.get('promotions', [])
        
        signals = []
        
        for promotion_text in promotions:
            signal = self.extract_signal(competitor, promotion_text)
            if signal:
                signals.append(signal)
        
        return signals
    
    def batch_extract_signals(self, crawl_results: List[Dict]) -> List[Dict[str, Any]]:
        """
        Extract signals from multiple crawl results.
        
        Args:
            crawl_results: List of crawl result dictionaries
        
        Returns:
            List of all extracted signals
        """
        all_signals = []
        
        for crawl_data in crawl_results:
            signals = self.extract_signals(crawl_data)
            all_signals.extend(signals)
        
        return all_signals


# Convenience function for direct import
def extract_signals(crawl_data: Dict) -> List[Dict[str, Any]]:
    """
    Extract structured signals from crawler data.
    
    Args:
        crawl_data: Dictionary with 'competitor' and 'promotions' keys
    
    Returns:
        List of structured signal dictionaries
    
    Example:
        >>> data = {
        ...     "competitor": "Pizza Hut",
        ...     "promotions": ["Buy 1 Get 1 Free on Large Pizzas"]
        ... }
        >>> signals = extract_signals(data)
    """
    agent = ScoutAgent()
    return agent.extract_signals(crawl_data)


if __name__ == "__main__":
    # Quick test
    print("=" * 80)
    print("SCOUT AGENT TEST")
    print("=" * 80)
    
    # Test data
    test_data = {
        "competitor": "Pizza Hut",
        "promotions": [
            "Buy 1 Get 1 Free on Large Pizzas",
            "Weekend Combo Deal ₹299",
            "50% off on All Pizzas - Limited Time",
            "Free Delivery on Orders Above $20"
        ]
    }
    
    # Create agent and extract signals
    agent = ScoutAgent()
    signals = agent.extract_signals(test_data)
    
    print(f"\nInput Promotions: {len(test_data['promotions'])}")
    print(f"Extracted Signals: {len(signals)}\n")
    
    print("=" * 80)
    print("EXTRACTED SIGNALS")
    print("=" * 80)
    
    for i, signal in enumerate(signals, 1):
        print(f"\nSignal {i}:")
        print(f"  Competitor: {signal['competitor']}")
        print(f"  Event Type: {signal['event_type']}")
        print(f"  Offer Type: {signal['offer_type']}")
        print(f"  Product: {signal['product']}")
        print(f"  Price: {signal['price']}")
        print(f"  Discount: {signal['discount_percentage']}%")
        print(f"  Confidence: {signal['confidence']:.2f}")
        print(f"  Raw Text: {signal['raw_text']}")
    
    print("\n" + "=" * 80)
    print("✓ Scout Agent is operational!")
    print("=" * 80)
