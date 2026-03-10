"""
Analyst Agent - Market Intelligence Analysis
Analyzes structured competitor signals and generates actionable insights
"""
from typing import Dict, List, Any, Optional
from collections import defaultdict
from datetime import datetime


class AnalystAgent:
    """
    Analyst Agent for processing market signals and generating competitive intelligence.
    Uses rule-based analysis to calculate impact scores and threat levels.
    """
    
    # Base impact scores by event type
    EVENT_TYPE_SCORES = {
        'promotion': 3,
        'discount': 4,
        'new_product': 2,
        'advertisement': 1,
        'deal': 3,
        'offer': 3
    }
    
    # Offer type modifiers
    OFFER_TYPE_SCORES = {
        'bogo': 3,      # Buy One Get One
        'discount': 2,
        'combo': 2,
        'limited': 1,
        'free': 2,
        'deal': 1
    }
    
    # Price thresholds (in base currency)
    PRICE_THRESHOLDS = {
        'low': 350,      # Below this is considered aggressive pricing
        'medium': 700,    # Medium price range
        'high': 1000      # Premium pricing
    }
    
    # Discount percentage thresholds
    DISCOUNT_THRESHOLDS = {
        'aggressive': 40,  # >= 40% is aggressive
        'moderate': 20,    # 20-39% is moderate
        'mild': 10         # 10-19% is mild
    }
    
    def __init__(self):
        self.trend_data = defaultdict(lambda: {
            'promotion_count': 0,
            'price_points': [],
            'offer_types': [],
            'avg_confidence': 0.0,
            'last_seen': None
        })
    
    def calculate_impact_score(self, signal: Dict[str, Any]) -> int:
        """
        Calculate impact score for a competitor signal.
        
        Args:
            signal: Structured signal from Scout Agent
        
        Returns:
            Impact score (1-10)
        """
        score = 0
        
        # Base score from event type
        event_type = signal.get('event_type', '').lower()
        score += self.EVENT_TYPE_SCORES.get(event_type, 1)
        
        # Offer type modifier
        offer_type = signal.get('offer_type', '').lower()
        score += self.OFFER_TYPE_SCORES.get(offer_type, 0)
        
        # Price-based scoring
        price = signal.get('price')
        if price is not None:
            if price < self.PRICE_THRESHOLDS['low']:
                score += 2  # Aggressive pricing
            elif price < self.PRICE_THRESHOLDS['medium']:
                score += 1  # Competitive pricing
        
        # Discount percentage modifier
        discount_pct = signal.get('discount_percentage')
        if discount_pct is not None:
            if discount_pct >= self.DISCOUNT_THRESHOLDS['aggressive']:
                score += 3  # Very aggressive discount
            elif discount_pct >= self.DISCOUNT_THRESHOLDS['moderate']:
                score += 2  # Moderate discount
            elif discount_pct >= self.DISCOUNT_THRESHOLDS['mild']:
                score += 1  # Mild discount
        
        # Confidence modifier (high confidence signals get slight boost)
        confidence = signal.get('confidence', 0.5)
        if confidence >= 0.8:
            score += 1
        
        # Cap at 10
        return min(score, 10)
    
    def determine_threat_level(self, impact_score: int) -> str:
        """
        Determine threat level based on impact score.
        
        Args:
            impact_score: Calculated impact score
        
        Returns:
            Threat level string (HIGH/MEDIUM/LOW)
        """
        if impact_score >= 7:
            return 'HIGH'
        elif impact_score >= 4:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def generate_insight(self, signal: Dict[str, Any], impact_score: int, 
                        threat_level: str) -> str:
        """
        Generate human-readable insight from signal analysis.
        
        Args:
            signal: Structured signal
            impact_score: Calculated impact score
            threat_level: Determined threat level
        
        Returns:
            Insight text
        """
        competitor = signal.get('competitor', 'Competitor')
        offer_type = signal.get('offer_type', 'offer')
        product = signal.get('product', 'product')
        price = signal.get('price')
        discount_pct = signal.get('discount_percentage')
        
        # Build insight based on signal characteristics
        insights = []
        
        # Threat level prefix
        if threat_level == 'HIGH':
            insights.append("⚠️ High priority:")
        elif threat_level == 'MEDIUM':
            insights.append("⚡ Moderate priority:")
        else:
            insights.append("ℹ️ Low priority:")
        
        # Main message based on offer type
        if offer_type == 'bogo':
            insights.append(f"{competitor} running aggressive BOGO campaign")
            if product:
                insights.append(f"on {product}")
        
        elif offer_type == 'discount' or discount_pct:
            if discount_pct and discount_pct >= self.DISCOUNT_THRESHOLDS['aggressive']:
                insights.append(f"{competitor} offering steep {discount_pct}% discount")
            elif discount_pct:
                insights.append(f"{competitor} offering {discount_pct}% discount")
            else:
                insights.append(f"{competitor} running discount promotion")
        
        elif offer_type == 'combo':
            insights.append(f"{competitor} promoting combo deals")
            if price:
                insights.append(f"priced at ₹{price}")
        
        elif offer_type == 'limited':
            insights.append(f"{competitor} running limited-time offer")
            insights.append("- creates urgency")
        
        elif offer_type == 'free':
            insights.append(f"{competitor} offering free items/delivery")
            insights.append("- removes friction")
        
        else:
            insights.append(f"{competitor} active with {offer_type} promotion")
        
        # Add price context if available
        if price and price < self.PRICE_THRESHOLDS['low']:
            insights.append(f"at aggressive price point (₹{price})")
        
        # Add strategic implication
        if threat_level == 'HIGH':
            insights.append("- likely to attract price-sensitive customers")
        elif threat_level == 'MEDIUM':
            insights.append("- may impact market share")
        
        return ' '.join(insights)
    
    def update_trends(self, signal: Dict[str, Any]):
        """
        Update trend tracking data for competitor.
        
        Args:
            signal: Structured signal
        """
        competitor = signal.get('competitor', 'Unknown')
        
        # Update promotion count
        self.trend_data[competitor]['promotion_count'] += 1
        
        # Track price points
        price = signal.get('price')
        if price is not None:
            self.trend_data[competitor]['price_points'].append(price)
        
        # Track offer types
        offer_type = signal.get('offer_type')
        if offer_type:
            self.trend_data[competitor]['offer_types'].append(offer_type)
        
        # Update average confidence
        confidence = signal.get('confidence', 0.0)
        current_avg = self.trend_data[competitor]['avg_confidence']
        count = self.trend_data[competitor]['promotion_count']
        self.trend_data[competitor]['avg_confidence'] = (
            (current_avg * (count - 1) + confidence) / count
        )
        
        # Update timestamp
        self.trend_data[competitor]['last_seen'] = datetime.now().isoformat()
    
    def analyze_signal(self, signal: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze a single signal and generate insights.
        
        Args:
            signal: Structured signal from Scout Agent
        
        Returns:
            Analysis result with impact score, threat level, and insights
        """
        # Calculate metrics
        impact_score = self.calculate_impact_score(signal)
        threat_level = self.determine_threat_level(impact_score)
        insight = self.generate_insight(signal, impact_score, threat_level)
        
        # Update trend tracking
        self.update_trends(signal)
        
        # Build analysis result
        analysis = {
            'competitor': signal.get('competitor'),
            'original_signal': signal,
            'impact_score': impact_score,
            'threat_level': threat_level,
            'insight': insight,
            'timestamp': datetime.now().isoformat()
        }
        
        return analysis
    
    def analyze_signals(self, signals: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Analyze multiple signals and generate insights.
        
        Args:
            signals: List of structured signals from Scout Agent
        
        Returns:
            List of analysis results
        """
        analyses = []
        
        for signal in signals:
            analysis = self.analyze_signal(signal)
            analyses.append(analysis)
        
        return analyses
    
    def get_trend_summary(self) -> Dict[str, Any]:
        """
        Get summary of tracked trends across all competitors.
        
        Returns:
            Dictionary with trend data for each competitor
        """
        summary = {}
        
        for competitor, data in self.trend_data.items():
            # Calculate average price if available
            avg_price = None
            if data['price_points']:
                avg_price = sum(data['price_points']) / len(data['price_points'])
            
            # Get most common offer types
            offer_type_counts = defaultdict(int)
            for offer in data['offer_types']:
                offer_type_counts[offer] += 1
            
            most_common_offers = sorted(
                offer_type_counts.items(), 
                key=lambda x: x[1], 
                reverse=True
            )[:3]
            
            summary[competitor] = {
                'total_promotions': data['promotion_count'],
                'average_price': avg_price,
                'price_range': {
                    'min': min(data['price_points']) if data['price_points'] else None,
                    'max': max(data['price_points']) if data['price_points'] else None
                },
                'top_offer_types': [offer[0] for offer in most_common_offers],
                'average_confidence': data['avg_confidence'],
                'last_activity': data['last_seen']
            }
        
        return summary
    
    def generate_competitive_report(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate comprehensive competitive intelligence report.
        
        Args:
            analyses: List of analysis results
        
        Returns:
            Competitive intelligence report
        """
        if not analyses:
            return {'status': 'no_data', 'message': 'No signals to analyze'}
        
        # Aggregate metrics
        high_threats = [a for a in analyses if a['threat_level'] == 'HIGH']
        medium_threats = [a for a in analyses if a['threat_level'] == 'MEDIUM']
        low_threats = [a for a in analyses if a['threat_level'] == 'LOW']
        
        avg_impact = sum(a['impact_score'] for a in analyses) / len(analyses)
        
        # Group by competitor
        by_competitor = defaultdict(list)
        for analysis in analyses:
            by_competitor[analysis['competitor']].append(analysis)
        
        # Identify most aggressive competitor
        competitor_avg_scores = {
            comp: sum(a['impact_score'] for a in analyses_list) / len(analyses_list)
            for comp, analyses_list in by_competitor.items()
        }
        most_aggressive = max(competitor_avg_scores.items(), key=lambda x: x[1], default=(None, 0))
        
        report = {
            'summary': {
                'total_signals': len(analyses),
                'high_threats': len(high_threats),
                'medium_threats': len(medium_threats),
                'low_threats': len(low_threats),
                'average_impact_score': round(avg_impact, 2),
                'competitors_analyzed': len(by_competitor)
            },
            'most_aggressive_competitor': {
                'name': most_aggressive[0],
                'avg_impact_score': round(most_aggressive[1], 2)
            },
            'priority_alerts': [
                {
                    'competitor': a['competitor'],
                    'threat_level': a['threat_level'],
                    'impact_score': a['impact_score'],
                    'insight': a['insight']
                }
                for a in sorted(analyses, key=lambda x: x['impact_score'], reverse=True)[:5]
            ],
            'trends': self.get_trend_summary(),
            'timestamp': datetime.now().isoformat()
        }
        
        return report


# Convenience function for direct import
def analyze_signals(signals: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Analyze competitor signals and generate insights.
    
    Args:
        signals: List of structured signals from Scout Agent
    
    Returns:
        List of analysis results
    
    Example:
        >>> signals = [{"competitor": "Pizza Hut", "event_type": "promotion", ...}]
        >>> analyses = analyze_signals(signals)
    """
    agent = AnalystAgent()
    return agent.analyze_signals(signals)


if __name__ == "__main__":
    # Quick test
    import sys
    import io
    
    # Fix Unicode encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    
    print("=" * 80)
    print("ANALYST AGENT TEST")
    print("=" * 80)
    
    # Test signals
    test_signals = [
        {
            "competitor": "Pizza Hut",
            "event_type": "promotion",
            "offer_type": "bogo",
            "product": "Large Pizza",
            "price": 299,
            "confidence": 0.9
        },
        {
            "competitor": "Dominos",
            "event_type": "promotion",
            "offer_type": "discount",
            "product": "Pizza",
            "discount_percentage": 50,
            "confidence": 0.85
        },
        {
            "competitor": "Subway",
            "event_type": "promotion",
            "offer_type": "combo",
            "product": "Meal",
            "price": 199,
            "confidence": 0.95
        }
    ]
    
    # Analyze signals
    agent = AnalystAgent()
    analyses = agent.analyze_signals(test_signals)
    
    print(f"\nAnalyzed {len(analyses)} signals:\n")
    
    for i, analysis in enumerate(analyses, 1):
        print(f"Analysis {i}:")
        print(f"  Competitor: {analysis['competitor']}")
        print(f"  Impact Score: {analysis['impact_score']}/10")
        print(f"  Threat Level: {analysis['threat_level']}")
        print(f"  Insight: {analysis['insight']}")
        print()
    
    # Generate report
    report = agent.generate_competitive_report(analyses)
    
    print("=" * 80)
    print("COMPETITIVE INTELLIGENCE REPORT")
    print("=" * 80)
    print(f"\nSummary:")
    print(f"  Total Signals: {report['summary']['total_signals']}")
    print(f"  High Threats: {report['summary']['high_threats']}")
    print(f"  Medium Threats: {report['summary']['medium_threats']}")
    print(f"  Low Threats: {report['summary']['low_threats']}")
    print(f"  Average Impact: {report['summary']['average_impact_score']}/10")
    
    print(f"\nMost Aggressive Competitor:")
    print(f"  {report['most_aggressive_competitor']['name']}")
    print(f"  Avg Impact Score: {report['most_aggressive_competitor']['avg_impact_score']}/10")
    
    print("\n" + "=" * 80)
    print("✓ Analyst Agent is operational!")
    print("=" * 80)
