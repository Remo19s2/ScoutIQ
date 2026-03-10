"""
Quick Usage Example: Strategist Agent
Demonstrates how to use the strategist_agent module
"""
from strategist_agent import StrategistAgent, generate_strategies


# Example 1: Quick strategy generation using convenience function
print("=" * 80)
print("EXAMPLE 1: Quick Strategy Generation")
print("=" * 80)

# Simulating Analyst Agent output
analyses = [
    {
        'competitor': 'Pizza Hut',
        'impact_score': 9,
        'threat_level': 'HIGH',
        'insight': 'Aggressive BOGO campaign targeting price-sensitive customers',
        'original_signal': {
            'offer_type': 'bogo',
            'product': 'Large Pizza',
            'price': 299,
            'confidence': 0.9
        }
    },
    {
        'competitor': 'Dominos',
        'impact_score': 5,
        'threat_level': 'MEDIUM',
        'insight': 'Standard combo promotion',
        'original_signal': {
            'offer_type': 'combo',
            'product': 'Pizza Meal',
            'price': 449,
            'confidence': 0.8
        }
    }
]

# Generate strategies
strategies = generate_strategies(analyses)

for strategy in strategies:
    print(f"\n{strategy['competitor']} [{strategy['threat_level']}]")
    print(f"  Priority: {strategy['action_priority']}")
    print(f"  Strategy: {strategy['recommended_strategy']}")
    print(f"  Timeline: {strategy['estimated_timeline']}")
    print(f"\n  Marketing Content:")
    print(f"    Instagram: {strategy['marketing_content']['instagram'][:70]}...")
    print(f"    SMS: {strategy['marketing_content']['sms']}")
    print(f"    Tagline: \"{strategy['marketing_content']['tagline']}\"")


# Example 2: Using StrategistAgent class for advanced features
print("\n" + "=" * 80)
print("EXAMPLE 2: Advanced Usage with Action Plans")
print("=" * 80)

strategist = StrategistAgent()

# Generate strategies for multiple threats
threat_analyses = [
    {
        'competitor': 'Pizza Hut',
        'impact_score': 9,
        'threat_level': 'HIGH',
        'insight': 'Aggressive 50% discount promotion',
        'original_signal': {
            'offer_type': 'discount',
            'discount_percentage': 50,
            'confidence': 0.95
        }
    },
    {
        'competitor': 'Dominos',
        'impact_score': 8,
        'threat_level': 'HIGH',
        'insight': 'BOGO on medium pizzas',
        'original_signal': {
            'offer_type': 'bogo',
            'product': 'Medium Pizza',
            'price': 299,
            'confidence': 0.85
        }
    },
    {
        'competitor': 'Subway',
        'impact_score': 4,
        'threat_level': 'MEDIUM',
        'insight': 'Standard meal combo',
        'original_signal': {
            'offer_type': 'combo',
            'product': 'Sub Meal',
            'price': 199,
            'confidence': 0.75
        }
    }
]

# Generate strategies
strategies = strategist.generate_strategies(threat_analyses)
print(f"\nGenerated {len(strategies)} strategies")

# Generate action plan
action_plan = strategist.generate_action_plan(strategies)

print("\nAction Plan Summary:")
print(f"  Immediate Actions: {action_plan['summary']['immediate_actions']}")
print(f"  Urgent Actions: {action_plan['summary']['urgent_actions']}")
print(f"  Marketing Campaigns: {len(action_plan['marketing_campaigns'])}")

if action_plan['immediate_actions']:
    print("\n🔥 Immediate Actions Required:")
    for action in action_plan['immediate_actions']:
        print(f"  • {action['competitor']}: {action['strategy']}")

# Get strategy summary
summary = strategist.get_strategy_summary()
print("\nStrategy Summary:")
print(f"  Total Strategies: {summary['total_strategies']}")
print(f"  Competitors Addressed: {summary['competitors_addressed']}")
print(f"  By Priority: {summary['by_priority']}")

print("\n" + "=" * 80)
print("✓ Examples completed!")
print("=" * 80)
