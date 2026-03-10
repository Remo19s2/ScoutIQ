"""
Strategist Agent - Marketing Strategy & Content Generation
Generates business strategies and marketing content based on competitive intelligence
"""
from typing import Dict, List, Any, Optional
from datetime import datetime
import re


class StrategistAgent:
    """
    Strategist Agent for generating competitive response strategies and marketing content.
    Uses rule-based logic to create actionable recommendations.
    """
    
    # Strategy templates by threat level
    STRATEGY_TEMPLATES = {
        'HIGH': [
            "Launch counter-promotion with {offer_type} to compete directly",
            "Introduce aggressive {product} bundles to retain market share",
            "Match competitor pricing with enhanced value proposition",
            "Create limited-time flash deals to drive urgency",
            "Deploy loyalty rewards program to strengthen customer retention",
            "Launch weekend-only special pricing to compete on value"
        ],
        'MEDIUM': [
            "Highlight product quality and unique selling points",
            "Launch targeted promotional campaign emphasizing brand value",
            "Introduce limited-time value bundles",
            "Enhance customer experience with service improvements",
            "Create awareness campaign around product differentiation",
            "Monitor competitor actions and prepare response tactics"
        ],
        'LOW': [
            "Continue monitoring competitor promotional activities",
            "Maintain current pricing and promotional strategy",
            "Focus on product quality and customer satisfaction",
            "Build brand loyalty through consistent messaging",
            "Track market trends for early threat detection"
        ]
    }
    
    # Marketing content templates
    INSTAGRAM_TEMPLATES = {
        'bogo': [
            "🎉 Buy 1 Get 1 FREE! Double the joy, double the savings! {product} lovers, this one's for you! 💯 #BOGO #DealAlert",
            "🔥 BOGO ALERT! Grab your favorite {product} and get another FREE! Limited time only! ⏰ #BuyOneGetOne #Savings",
            "✨ Why choose when you can have both? BOGO on {product}! Tag your foodie friend! 👥 #BOGODeal #FoodieLife"
        ],
        'discount': [
            "💥 {discount}% OFF! Your favorite {product} at unbeatable prices! Don't miss out! 🛒 #Discount #SaveBig",
            "🎊 MEGA SAVINGS! Get {discount}% off on {product} - because you deserve the best! ❤️ #Sale #Deals",
            "⚡ Flash Sale Alert! {discount}% discount on delicious {product}! Order now! 📱 #FlashSale #LimitedOffer"
        ],
        'combo': [
            "🍽️ Ultimate Combo Deal! Complete meals starting at just ₹{price}! Satisfaction guaranteed! 😋 #ComboMeal #ValueDeal",
            "🎁 Perfect Combo Alert! Mix & match your favorites at amazing prices! 🤩 #ComboDeal #FoodCombo",
            "🌟 Family Feast Combo! More food, more happiness, more savings! Order the {product} combo now! 👨‍👩‍👧‍👦 #FamilyMeal"
        ],
        'general': [
            "🔥 Exclusive Offer! Enjoy premium {product} with special deals just for you! 💎 #ExclusiveOffer #Premium",
            "✨ Something special is here! Check out our latest {product} offers! You'll love it! 🎉 #NewOffer #Delicious",
            "💫 Great taste, great prices! Discover our {product} specials today! 🎯 #SpecialOffer #QualityFood"
        ]
    }
    
    SMS_TEMPLATES = {
        'bogo': [
            "BOGO Alert! Buy 1 {product}, Get 1 FREE! Limited time. Order now: {link}",
            "2 for the price of 1! Get your favorite {product} BOGO deal today!",
            "Double delight! BOGO on {product}. Hurry, ends soon!"
        ],
        'discount': [
            "{discount}% OFF on {product}! Use code: SAVE{discount}. Order now!",
            "Flash Sale! {discount}% discount on all {product}. Don't miss out!",
            "Mega savings! Get {discount}% off. Limited time offer!"
        ],
        'combo': [
            "Combo Deal Alert! Complete meal at ₹{price}. Order now!",
            "{product} combo starting at ₹{price}. Best value guaranteed!",
            "Family combo special! ₹{price} only. Order today!"
        ],
        'general': [
            "Special offer on {product}! Limited time only. Order now!",
            "Exclusive deal just for you! Check out our {product} offers today!",
            "Don't miss out! Special {product} promotion available now!"
        ]
    }
    
    TAGLINE_TEMPLATES = [
        "Better taste. Better value.",
        "Quality you can taste. Prices you'll love.",
        "Where flavor meets value.",
        "Premium quality. Unbeatable prices.",
        "Your satisfaction, our priority.",
        "Great food. Greater savings.",
        "Taste the difference. Feel the value.",
        "Excellence in every bite.",
        "More flavor. More value. More joy.",
        "Simply delicious. Simply affordable."
    ]
    
    def __init__(self):
        self.strategy_history = []
    
    def _extract_key_info(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract key information from analysis for strategy generation.
        
        Args:
            analysis: Analysis result from Analyst Agent
        
        Returns:
            Dictionary with extracted key information
        """
        original_signal = analysis.get('original_signal', {})
        
        return {
            'competitor': analysis.get('competitor', 'Competitor'),
            'threat_level': analysis.get('threat_level', 'MEDIUM'),
            'impact_score': analysis.get('impact_score', 5),
            'offer_type': original_signal.get('offer_type', 'general'),
            'product': original_signal.get('product', 'products'),
            'price': original_signal.get('price'),
            'discount': original_signal.get('discount_percentage'),
            'insight': analysis.get('insight', '')
        }
    
    def _select_strategy(self, threat_level: str, info: Dict[str, Any]) -> str:
        """
        Select appropriate strategy based on threat level and signal info.
        
        Args:
            threat_level: Threat level (HIGH/MEDIUM/LOW)
            info: Extracted key information
        
        Returns:
            Strategy recommendation
        """
        templates = self.STRATEGY_TEMPLATES.get(threat_level, self.STRATEGY_TEMPLATES['MEDIUM'])
        
        # Select strategy based on offer type and customize
        if threat_level == 'HIGH':
            if info['offer_type'] in ['bogo', 'discount']:
                strategy = templates[0]  # Counter-promotion
            elif info['offer_type'] == 'combo':
                strategy = templates[1]  # Bundles
            elif info.get('price') and info['price'] < 350:
                strategy = templates[2]  # Price matching
            else:
                strategy = templates[3]  # Flash deals
        elif threat_level == 'MEDIUM':
            if info['impact_score'] >= 5:
                strategy = templates[1]  # Promotional campaign
            else:
                strategy = templates[0]  # Quality focus
        else:
            strategy = templates[0]  # Monitoring
        
        # Customize with actual values
        strategy = strategy.format(
            offer_type=info.get('offer_type', 'promotional offer'),
            product=info.get('product', 'products')
        )
        
        return strategy
    
    def _generate_instagram_content(self, info: Dict[str, Any]) -> str:
        """
        Generate Instagram post content.
        
        Args:
            info: Extracted key information
        
        Returns:
            Instagram post text
        """
        offer_type = info.get('offer_type', 'general')
        templates = self.INSTAGRAM_TEMPLATES.get(offer_type, self.INSTAGRAM_TEMPLATES['general'])
        
        # Select template (use first one for consistency, could randomize)
        template = templates[0]
        
        # Customize with actual values
        content = template.format(
            product=info.get('product', 'items'),
            price=info.get('price', '299'),
            discount=info.get('discount', '30')
        )
        
        return content
    
    def _generate_sms_content(self, info: Dict[str, Any]) -> str:
        """
        Generate SMS promotion content.
        
        Args:
            info: Extracted key information
        
        Returns:
            SMS text (under 160 chars ideally)
        """
        offer_type = info.get('offer_type', 'general')
        templates = self.SMS_TEMPLATES.get(offer_type, self.SMS_TEMPLATES['general'])
        
        # Select template
        template = templates[0]
        
        # Customize with actual values
        content = template.format(
            product=info.get('product', 'items'),
            price=info.get('price', '299'),
            discount=info.get('discount', '30'),
            link='[URL]'
        )
        
        return content
    
    def _generate_tagline(self, threat_level: str, impact_score: int) -> str:
        """
        Generate advertising tagline.
        
        Args:
            threat_level: Threat level
            impact_score: Impact score
        
        Returns:
            Tagline text
        """
        # Select tagline based on threat level
        if threat_level == 'HIGH':
            # Aggressive, value-focused taglines
            index = impact_score % 3  # 0-2 range
        elif threat_level == 'MEDIUM':
            # Balanced taglines
            index = 3 + (impact_score % 3)  # 3-5 range
        else:
            # Quality-focused taglines
            index = 6 + (impact_score % 4)  # 6-9 range
        
        return self.TAGLINE_TEMPLATES[index]
    
    def generate_strategy(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate comprehensive strategy for a single competitor threat.
        
        Args:
            analysis: Analysis result from Analyst Agent
        
        Returns:
            Strategy with recommendations and marketing content
        """
        # Extract key information
        info = self._extract_key_info(analysis)
        
        # Generate strategy
        strategy = self._select_strategy(info['threat_level'], info)
        
        # Generate marketing content
        instagram = self._generate_instagram_content(info)
        sms = self._generate_sms_content(info)
        tagline = self._generate_tagline(info['threat_level'], info['impact_score'])
        
        # Build strategy response
        strategy_response = {
            'competitor': info['competitor'],
            'threat_level': info['threat_level'],
            'impact_score': info['impact_score'],
            'recommended_strategy': strategy,
            'marketing_content': {
                'instagram': instagram,
                'sms': sms,
                'tagline': tagline
            },
            'action_priority': self._determine_priority(info['threat_level'], info['impact_score']),
            'estimated_timeline': self._estimate_timeline(info['threat_level']),
            'timestamp': datetime.now().isoformat()
        }
        
        # Track strategy
        self.strategy_history.append(strategy_response)
        
        return strategy_response
    
    def _determine_priority(self, threat_level: str, impact_score: int) -> str:
        """
        Determine action priority.
        
        Args:
            threat_level: Threat level
            impact_score: Impact score
        
        Returns:
            Priority level (IMMEDIATE/URGENT/NORMAL/LOW)
        """
        if threat_level == 'HIGH' and impact_score >= 8:
            return 'IMMEDIATE'
        elif threat_level == 'HIGH':
            return 'URGENT'
        elif threat_level == 'MEDIUM' and impact_score >= 6:
            return 'URGENT'
        elif threat_level == 'MEDIUM':
            return 'NORMAL'
        else:
            return 'LOW'
    
    def _estimate_timeline(self, threat_level: str) -> str:
        """
        Estimate implementation timeline.
        
        Args:
            threat_level: Threat level
        
        Returns:
            Timeline description
        """
        if threat_level == 'HIGH':
            return '24-48 hours'
        elif threat_level == 'MEDIUM':
            return '3-7 days'
        else:
            return '1-2 weeks'
    
    def generate_strategies(self, analyses: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate strategies for multiple competitor threats.
        
        Args:
            analyses: List of analysis results from Analyst Agent
        
        Returns:
            List of strategy responses
        """
        strategies = []
        
        for analysis in analyses:
            strategy = self.generate_strategy(analysis)
            strategies.append(strategy)
        
        return strategies
    
    def generate_action_plan(self, strategies: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate comprehensive action plan from strategies.
        
        Args:
            strategies: List of generated strategies
        
        Returns:
            Action plan with prioritized tasks
        """
        if not strategies:
            return {'status': 'no_strategies', 'message': 'No strategies to plan'}
        
        # Group by priority
        immediate = [s for s in strategies if s['action_priority'] == 'IMMEDIATE']
        urgent = [s for s in strategies if s['action_priority'] == 'URGENT']
        normal = [s for s in strategies if s['action_priority'] == 'NORMAL']
        low = [s for s in strategies if s['action_priority'] == 'LOW']
        
        # Create action plan
        action_plan = {
            'summary': {
                'total_strategies': len(strategies),
                'immediate_actions': len(immediate),
                'urgent_actions': len(urgent),
                'normal_actions': len(normal),
                'low_priority': len(low)
            },
            'immediate_actions': [
                {
                    'competitor': s['competitor'],
                    'strategy': s['recommended_strategy'],
                    'timeline': s['estimated_timeline'],
                    'marketing_ready': True
                }
                for s in immediate
            ],
            'urgent_actions': [
                {
                    'competitor': s['competitor'],
                    'strategy': s['recommended_strategy'],
                    'timeline': s['estimated_timeline']
                }
                for s in urgent
            ],
            'marketing_campaigns': [
                {
                    'target_competitor': s['competitor'],
                    'channels': {
                        'instagram': s['marketing_content']['instagram'],
                        'sms': s['marketing_content']['sms']
                    },
                    'tagline': s['marketing_content']['tagline']
                }
                for s in strategies if s['action_priority'] in ['IMMEDIATE', 'URGENT']
            ],
            'monitoring_required': [
                {'competitor': s['competitor'], 'reason': s['recommended_strategy']}
                for s in low
            ],
            'timestamp': datetime.now().isoformat()
        }
        
        return action_plan
    
    def get_strategy_summary(self) -> Dict[str, Any]:
        """
        Get summary of all generated strategies.
        
        Returns:
            Strategy summary statistics
        """
        if not self.strategy_history:
            return {'total_strategies': 0, 'message': 'No strategies generated yet'}
        
        return {
            'total_strategies': len(self.strategy_history),
            'by_threat_level': {
                'HIGH': len([s for s in self.strategy_history if s['threat_level'] == 'HIGH']),
                'MEDIUM': len([s for s in self.strategy_history if s['threat_level'] == 'MEDIUM']),
                'LOW': len([s for s in self.strategy_history if s['threat_level'] == 'LOW'])
            },
            'by_priority': {
                'IMMEDIATE': len([s for s in self.strategy_history if s['action_priority'] == 'IMMEDIATE']),
                'URGENT': len([s for s in self.strategy_history if s['action_priority'] == 'URGENT']),
                'NORMAL': len([s for s in self.strategy_history if s['action_priority'] == 'NORMAL']),
                'LOW': len([s for s in self.strategy_history if s['action_priority'] == 'LOW'])
            },
            'competitors_addressed': len(set(s['competitor'] for s in self.strategy_history))
        }


# Convenience function for direct import
def generate_strategies(analyses: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Generate strategies from analyst results.
    
    Args:
        analyses: List of analysis results from Analyst Agent
    
    Returns:
        List of strategy responses
    
    Example:
        >>> analyses = [{"competitor": "Pizza Hut", "threat_level": "HIGH", ...}]
        >>> strategies = generate_strategies(analyses)
    """
    agent = StrategistAgent()
    return agent.generate_strategies(analyses)


if __name__ == "__main__":
    # Quick test
    import sys
    import io
    
    # Fix Unicode encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    
    print("=" * 80)
    print("STRATEGIST AGENT TEST")
    print("=" * 80)
    
    # Test analyses (simulating Analyst Agent output)
    test_analyses = [
        {
            'competitor': 'Pizza Hut',
            'impact_score': 9,
            'threat_level': 'HIGH',
            'insight': 'Aggressive BOGO campaign on Large Pizza',
            'original_signal': {
                'offer_type': 'bogo',
                'product': 'Large Pizza',
                'price': 299,
                'confidence': 0.9
            }
        },
        {
            'competitor': 'Dominos',
            'impact_score': 8,
            'threat_level': 'HIGH',
            'insight': 'Steep 50% discount promotion',
            'original_signal': {
                'offer_type': 'discount',
                'product': 'Pizza',
                'discount_percentage': 50,
                'confidence': 0.85
            }
        },
        {
            'competitor': 'Subway',
            'impact_score': 5,
            'threat_level': 'MEDIUM',
            'insight': 'Combo deals at competitive pricing',
            'original_signal': {
                'offer_type': 'combo',
                'product': 'Meal',
                'price': 249,
                'confidence': 0.8
            }
        }
    ]
    
    # Generate strategies
    agent = StrategistAgent()
    strategies = agent.generate_strategies(test_analyses)
    
    print(f"\nGenerated {len(strategies)} strategies:\n")
    
    for i, strategy in enumerate(strategies, 1):
        print(f"Strategy {i}:")
        print(f"  Competitor: {strategy['competitor']}")
        print(f"  Threat Level: {strategy['threat_level']}")
        print(f"  Priority: {strategy['action_priority']}")
        print(f"  Timeline: {strategy['estimated_timeline']}")
        print(f"  Strategy: {strategy['recommended_strategy']}")
        print(f"\n  Marketing Content:")
        print(f"    Instagram: {strategy['marketing_content']['instagram'][:80]}...")
        print(f"    SMS: {strategy['marketing_content']['sms']}")
        print(f"    Tagline: {strategy['marketing_content']['tagline']}")
        print()
    
    # Generate action plan
    action_plan = agent.generate_action_plan(strategies)
    
    print("=" * 80)
    print("ACTION PLAN")
    print("=" * 80)
    print(f"\nSummary:")
    print(f"  Total Strategies: {action_plan['summary']['total_strategies']}")
    print(f"  Immediate Actions: {action_plan['summary']['immediate_actions']}")
    print(f"  Urgent Actions: {action_plan['summary']['urgent_actions']}")
    
    if action_plan['immediate_actions']:
        print(f"\nImmediate Actions Required:")
        for action in action_plan['immediate_actions']:
            print(f"  • {action['competitor']}: {action['strategy']}")
            print(f"    Timeline: {action['timeline']}")
    
    print("\n" + "=" * 80)
    print("✓ Strategist Agent is operational!")
    print("=" * 80)
