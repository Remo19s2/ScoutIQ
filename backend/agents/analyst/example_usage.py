"""
Quick Usage Example: Analyst Agent
Demonstrates how to use the analyst_agent module
"""
from analyst_agent import AnalystAgent, analyze_signals


# Example 1: Quick analysis using convenience function
print("=" * 80)
print("EXAMPLE 1: Quick Analysis")
print("=" * 80)

signals = [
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
        "discount_percentage": 40,
        "confidence": 0.85
    }
]

# Analyze signals
analyses = analyze_signals(signals)

for analysis in analyses:
    print(f"\nCompetitor: {analysis['competitor']}")
    print(f"Impact Score: {analysis['impact_score']}/10")
    print(f"Threat Level: {analysis['threat_level']}")
    print(f"Insight: {analysis['insight']}")


# Example 2: Using AnalystAgent class for advanced features
print("\n" + "=" * 80)
print("EXAMPLE 2: Advanced Usage with Trends")
print("=" * 80)

analyst = AnalystAgent()

# Analyze multiple signals over time
signals_batch_1 = [
    {"competitor": "Pizza Hut", "event_type": "promotion", "offer_type": "discount", 
     "discount_percentage": 30, "price": 399, "confidence": 0.8},
    {"competitor": "Subway", "event_type": "promotion", "offer_type": "combo", 
     "price": 199, "confidence": 0.9}
]

signals_batch_2 = [
    {"competitor": "Pizza Hut", "event_type": "promotion", "offer_type": "bogo", 
     "price": 499, "confidence": 0.85},
    {"competitor": "Subway", "event_type": "promotion", "offer_type": "discount", 
     "discount_percentage": 50, "price": 149, "confidence": 0.95}
]

# Analyze first batch
analyses_1 = analyst.analyze_signals(signals_batch_1)
print(f"\nBatch 1: Analyzed {len(analyses_1)} signals")

# Analyze second batch
analyses_2 = analyst.analyze_signals(signals_batch_2)
print(f"Batch 2: Analyzed {len(analyses_2)} signals")

# Get trend summary
trends = analyst.get_trend_summary()
print("\nTrend Summary:")
for competitor, data in trends.items():
    print(f"\n{competitor}:")
    print(f"  Total Promotions: {data['total_promotions']}")
    print(f"  Average Price: ₹{data['average_price']:.2f}")

# Generate competitive report
all_analyses = analyses_1 + analyses_2
report = analyst.generate_competitive_report(all_analyses)

print("\nCompetitive Report Summary:")
print(f"  Total Signals: {report['summary']['total_signals']}")
print(f"  High Threats: {report['summary']['high_threats']}")
print(f"  Most Aggressive: {report['most_aggressive_competitor']['name']}")

print("\n" + "=" * 80)
print("✓ Examples completed!")
print("=" * 80)
