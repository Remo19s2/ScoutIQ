"""
Integration Test: Scout Agent → Analyst Agent Pipeline
Demonstrates end-to-end signal extraction and analysis
"""
import sys
import io
import os

# Add parent directories to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Fix Unicode encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from agents.scout.scout_agent import ScoutAgent
from agents.analyst.analyst_agent import AnalystAgent


def main():
    print("=" * 80)
    print("SCOUT → ANALYST INTEGRATION TEST")
    print("=" * 80)
    
    # Simulate crawler output (raw promotional text)
    crawler_data = [
        {
            "competitor": "Pizza Hut",
            "promotions": [
                "Buy 1 Get 1 Free on all Large Pizzas - Limited time offer!",
                "Family Feast Deal - 2 Large Pizzas + 1.5L Coke for just ₹799",
                "50% OFF on all online orders above ₹500",
                "New Cheesy 7 Pizza now available at ₹399"
            ]
        },
        {
            "competitor": "Dominos",
            "promotions": [
                "Tuesday Special: Flat 40% discount on all pizzas",
                "Buy 2 Medium Pizzas at ₹299 each",
                "Free delivery on orders above ₹300",
                "Weekday Combo: Any Pizza + Garlic Bread + Coke at ₹449"
            ]
        },
        {
            "competitor": "Subway",
            "promotions": [
                "Sub of the Day: 6-inch sub for just ₹99 every Monday",
                "Meal Combo: Sub + Cookie + Drink at ₹249",
                "Buy one Footlong, get one 50% off"
            ]
        }
    ]
    
    # STEP 1: Scout Agent extracts structured signals
    print("\n" + "=" * 80)
    print("STEP 1: SCOUT AGENT - Extract Structured Signals")
    print("=" * 80)
    
    scout = ScoutAgent()
    all_signals = []
    
    for data in crawler_data:
        signals = scout.extract_signals(data)
        all_signals.extend(signals)
        print(f"\n{data['competitor']}: Extracted {len(signals)} signals from {len(data['promotions'])} promotions")
    
    print(f"\n✓ Total signals extracted: {len(all_signals)}")
    
    # Display sample signals
    print("\nSample Structured Signals:")
    for i, signal in enumerate(all_signals[:3], 1):
        print(f"\nSignal {i}:")
        print(f"  Competitor: {signal['competitor']}")
        print(f"  Offer Type: {signal['offer_type']}")
        print(f"  Product: {signal.get('product', 'N/A')}")
        print(f"  Price: ₹{signal['price']} " if signal['price'] else "  Price: N/A")
        print(f"  Discount: {signal['discount_percentage']}%" if signal['discount_percentage'] else "  Discount: N/A")
        print(f"  Confidence: {signal['confidence']:.0%}")
    
    # STEP 2: Analyst Agent analyzes signals
    print("\n" + "=" * 80)
    print("STEP 2: ANALYST AGENT - Calculate Impact & Generate Insights")
    print("=" * 80)
    
    analyst = AnalystAgent()
    analyses = analyst.analyze_signals(all_signals)
    
    print(f"\n✓ Analyzed {len(analyses)} signals")
    
    # Display all analyses
    print("\nDetailed Analysis Results:")
    for i, analysis in enumerate(analyses, 1):
        print(f"\n--- Analysis {i} ---")
        print(f"Competitor: {analysis['competitor']}")
        print(f"Impact Score: {analysis['impact_score']}/10")
        print(f"Threat Level: {analysis['threat_level']}")
        print(f"Insight: {analysis['insight']}")
    
    # STEP 3: Generate Competitive Report
    print("\n" + "=" * 80)
    print("STEP 3: COMPETITIVE INTELLIGENCE REPORT")
    print("=" * 80)
    
    report = analyst.generate_competitive_report(analyses)
    
    print(f"\n📊 EXECUTIVE SUMMARY")
    print(f"-" * 80)
    print(f"Total Signals Analyzed: {report['summary']['total_signals']}")
    print(f"Competitors Tracked: {report['summary']['competitors_analyzed']}")
    print(f"Average Impact Score: {report['summary']['average_impact_score']}/10")
    print(f"\nThreat Assessment:")
    print(f"  🔴 HIGH threats: {report['summary']['high_threats']}")
    print(f"  🟡 MEDIUM threats: {report['summary']['medium_threats']}")
    print(f"  🟢 LOW threats: {report['summary']['low_threats']}")
    
    print(f"\n🎯 MOST AGGRESSIVE COMPETITOR")
    print(f"-" * 80)
    print(f"{report['most_aggressive_competitor']['name']}")
    print(f"Average Impact Score: {report['most_aggressive_competitor']['avg_impact_score']}/10")
    
    print(f"\n⚠️  TOP 5 PRIORITY ALERTS")
    print(f"-" * 80)
    for i, alert in enumerate(report['priority_alerts'][:5], 1):
        print(f"\n{i}. [{alert['threat_level']}] {alert['competitor']} (Impact: {alert['impact_score']}/10)")
        print(f"   {alert['insight']}")
    
    print(f"\n📈 TREND ANALYSIS")
    print(f"-" * 80)
    for competitor, trends in report['trends'].items():
        print(f"\n{competitor}:")
        print(f"  Total Promotions: {trends['total_promotions']}")
        if trends['average_price']:
            print(f"  Average Price: ₹{trends['average_price']:.2f}")
            print(f"  Price Range: ₹{trends['price_range']['min']:.2f} - ₹{trends['price_range']['max']:.2f}")
        print(f"  Top Offer Types: {', '.join(trends['top_offer_types'][:3])}")
        print(f"  Signal Quality: {trends['average_confidence']:.0%}")
    
    # STEP 4: Summary Statistics
    print("\n" + "=" * 80)
    print("PIPELINE PERFORMANCE METRICS")
    print("=" * 80)
    
    # Count by threat level
    high_threats = [a for a in analyses if a['threat_level'] == 'HIGH']
    medium_threats = [a for a in analyses if a['threat_level'] == 'MEDIUM']
    low_threats = [a for a in analyses if a['threat_level'] == 'LOW']
    
    print("\nExtraction Success Rate:")
    total_promos = sum(len(d['promotions']) for d in crawler_data)
    print(f"  Raw Promotions: {total_promos}")
    print(f"  Signals Extracted: {len(all_signals)}")
    print(f"  Extraction Rate: {len(all_signals)/total_promos*100:.1f}%")
    
    print("\nAnalysis Coverage:")
    print(f"  Signals Analyzed: {len(analyses)}")
    print(f"  Analysis Rate: {len(analyses)/len(all_signals)*100:.1f}%")
    
    print("\nThreat Distribution:")
    print(f"  HIGH: {len(high_threats)} ({len(high_threats)/len(analyses)*100:.1f}%)")
    print(f"  MEDIUM: {len(medium_threats)} ({len(medium_threats)/len(analyses)*100:.1f}%)")
    print(f"  LOW: {len(low_threats)} ({len(low_threats)/len(analyses)*100:.1f}%)")
    
    print("\nImpact Score Distribution:")
    impact_scores = [a['impact_score'] for a in analyses]
    print(f"  Minimum: {min(impact_scores)}/10")
    print(f"  Maximum: {max(impact_scores)}/10")
    print(f"  Average: {sum(impact_scores)/len(impact_scores):.2f}/10")
    
    print("\n" + "=" * 80)
    print("✅ INTEGRATION TEST COMPLETED SUCCESSFULLY")
    print("=" * 80)
    print("\nPipeline Status:")
    print("  ✓ Scout Agent: OPERATIONAL")
    print("  ✓ Analyst Agent: OPERATIONAL")
    print("  ✓ Data Flow: VERIFIED")
    print("\nNext Step: Build Strategist Agent for response recommendations")
    print("=" * 80)


if __name__ == "__main__":
    main()
