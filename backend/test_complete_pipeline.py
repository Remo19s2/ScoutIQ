"""
Complete Pipeline Test: Scout → Analyst → Strategist
Demonstrates the full competitive intelligence workflow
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
from agents.strategist.strategist_agent import StrategistAgent


def print_section(title, char='='):
    """Print formatted section header"""
    print("\n" + char * 80)
    print(title)
    print(char * 80)


def main():
    print_section("🚀 SCOUTIQ COMPLETE PIPELINE TEST", '=')
    print("\nDemonstrating: Raw Data → Signals → Analysis → Strategies → Action Plan")
    
    # ==========================================================================
    # STEP 0: Simulate Crawler Output (Raw promotional text from websites)
    # ==========================================================================
    print_section("STEP 0: RAW CRAWLER DATA", '-')
    
    crawler_data = [
        {
            "competitor": "Pizza Hut",
            "promotions": [
                "🔥 Buy 1 Get 1 Free on all Large Pizzas this weekend only!",
                "Family Feast Deal: 2 Large Pizzas + Garlic Bread + 1.5L Coke for ₹799",
                "MEGA SALE: 50% OFF on all online orders above ₹500",
                "New Cheesy 7 Pizza with extra cheese topping at ₹399"
            ]
        },
        {
            "competitor": "Dominos Pizza",
            "promotions": [
                "Tuesday Special: Flat 40% discount on all medium and large pizzas",
                "Buy 2 Medium Pizzas at just ₹299 each - Best value deal!",
                "Free home delivery on all orders above ₹300",
                "Weekday Combo: Any Regular Pizza + Garlic Bread + Pepsi at ₹449"
            ]
        },
        {
            "competitor": "Subway",
            "promotions": [
                "Sub of the Day: 6-inch sub for just ₹99 every Monday",
                "Meal Combo Deal: Any Sub + Cookie + Medium Drink for ₹249",
                "Buy one Footlong sub, get the second at 50% off"
            ]
        }
    ]
    
    print("\nCrawled data from 3 competitors:")
    for data in crawler_data:
        print(f"  • {data['competitor']}: {len(data['promotions'])} promotions found")
    
    # ==========================================================================
    # STEP 1: Scout Agent - Extract Structured Signals
    # ==========================================================================
    print_section("STEP 1: SCOUT AGENT - Signal Extraction", '=')
    
    scout = ScoutAgent()
    all_signals = []
    
    for data in crawler_data:
        signals = scout.extract_signals(data)
        all_signals.extend(signals)
    
    print(f"\n✓ Extracted {len(all_signals)} structured signals from raw promotional text")
    
    print("\n📋 Sample Signals:")
    for signal in all_signals[:3]:
        print(f"\n  Competitor: {signal['competitor']}")
        print(f"  Type: {signal['offer_type']}")
        print(f"  Product: {signal.get('product', 'N/A')}")
        print(f"  Price: ₹{signal['price']}" if signal['price'] else "  Price: N/A")
        print(f"  Confidence: {signal['confidence']:.0%}")
    
    # ==========================================================================
    # STEP 2: Analyst Agent - Calculate Impact & Threat Levels
    # ==========================================================================
    print_section("STEP 2: ANALYST AGENT - Impact Analysis", '=')
    
    analyst = AnalystAgent()
    analyses = analyst.analyze_signals(all_signals)
    
    print(f"\n✓ Analyzed {len(analyses)} signals")
    
    # Group by threat level
    high_threats = [a for a in analyses if a['threat_level'] == 'HIGH']
    medium_threats = [a for a in analyses if a['threat_level'] == 'MEDIUM']
    low_threats = [a for a in analyses if a['threat_level'] == 'LOW']
    
    print(f"\n⚠️  Threat Assessment:")
    print(f"  🔴 HIGH: {len(high_threats)} threats")
    print(f"  🟡 MEDIUM: {len(medium_threats)} threats")
    print(f"  🟢 LOW: {len(low_threats)} threats")
    
    print(f"\n📊 Top 3 Threats:")
    sorted_analyses = sorted(analyses, key=lambda x: x['impact_score'], reverse=True)
    for i, analysis in enumerate(sorted_analyses[:3], 1):
        print(f"\n  {i}. {analysis['competitor']} - Impact: {analysis['impact_score']}/10 [{analysis['threat_level']}]")
        print(f"     {analysis['insight'][:90]}...")
    
    # Generate competitive report
    report = analyst.generate_competitive_report(analyses)
    
    print(f"\n🎯 Most Aggressive Competitor: {report['most_aggressive_competitor']['name']}")
    print(f"   Average Impact: {report['most_aggressive_competitor']['avg_impact_score']}/10")
    
    # ==========================================================================
    # STEP 3: Strategist Agent - Generate Response Strategies
    # ==========================================================================
    print_section("STEP 3: STRATEGIST AGENT - Strategy Generation", '=')
    
    strategist = StrategistAgent()
    strategies = strategist.generate_strategies(analyses)
    
    print(f"\n✓ Generated {len(strategies)} response strategies")
    
    # Group by priority
    immediate = [s for s in strategies if s['action_priority'] == 'IMMEDIATE']
    urgent = [s for s in strategies if s['action_priority'] == 'URGENT']
    normal = [s for s in strategies if s['action_priority'] == 'NORMAL']
    
    print(f"\n⏰ Action Timeline:")
    print(f"  🔥 IMMEDIATE (24-48h): {len(immediate)} actions")
    print(f"  ⚡ URGENT (3-7 days): {len(urgent)} actions")
    print(f"  📅 NORMAL (1-2 weeks): {len(normal)} actions")
    
    print(f"\n💡 Sample Strategies:")
    for i, strategy in enumerate(strategies[:3], 1):
        print(f"\n  {i}. {strategy['competitor']} [{strategy['action_priority']}]")
        print(f"     Strategy: {strategy['recommended_strategy']}")
        print(f"     Timeline: {strategy['estimated_timeline']}")
    
    # ==========================================================================
    # STEP 4: Generate Marketing Content
    # ==========================================================================
    print_section("STEP 4: MARKETING CONTENT GENERATION", '=')
    
    print("\n📱 Ready-to-Use Marketing Content:\n")
    
    for i, strategy in enumerate(immediate[:2], 1):  # Show top 2 immediate threats
        print(f"{i}. Countering {strategy['competitor']} [{strategy['threat_level']}]")
        print(f"   Timeline: {strategy['estimated_timeline']}\n")
        
        print(f"   📸 Instagram Post:")
        print(f"   {strategy['marketing_content']['instagram']}\n")
        
        print(f"   📧 SMS Campaign:")
        print(f"   {strategy['marketing_content']['sms']}\n")
        
        print(f"   🎯 Tagline:")
        print(f"   \"{strategy['marketing_content']['tagline']}\"\n")
        print(f"   {'-' * 76}\n")
    
    # ==========================================================================
    # STEP 5: Generate Action Plan
    # ==========================================================================
    print_section("STEP 5: EXECUTIVE ACTION PLAN", '=')
    
    action_plan = strategist.generate_action_plan(strategies)
    
    print(f"\n📊 Executive Summary:")
    print(f"   Total Strategies: {action_plan['summary']['total_strategies']}")
    print(f"   Immediate Actions: {action_plan['summary']['immediate_actions']}")
    print(f"   Urgent Actions: {action_plan['summary']['urgent_actions']}")
    print(f"   Marketing Campaigns Ready: {len(action_plan['marketing_campaigns'])}")
    
    if action_plan['immediate_actions']:
        print(f"\n🔥 IMMEDIATE ACTIONS (Deploy within 24-48 hours):")
        for i, action in enumerate(action_plan['immediate_actions'], 1):
            print(f"\n   {i}. Counter {action['competitor']}")
            print(f"      Strategy: {action['strategy']}")
            print(f"      Marketing: {'✓ Ready' if action['marketing_ready'] else '✗ Pending'}")
    
    if action_plan['urgent_actions']:
        print(f"\n⚡ URGENT ACTIONS (Deploy within 3-7 days):")
        for i, action in enumerate(action_plan['urgent_actions'], 1):
            print(f"   {i}. {action['competitor']}: {action['strategy']}")
    
    # ==========================================================================
    # STEP 6: Performance Metrics
    # ==========================================================================
    print_section("STEP 6: PIPELINE PERFORMANCE METRICS", '=')
    
    total_promos = sum(len(d['promotions']) for d in crawler_data)
    
    print(f"\n✅ Pipeline Efficiency:")
    print(f"   Raw Promotions: {total_promos}")
    print(f"   Signals Extracted: {len(all_signals)} ({len(all_signals)/total_promos*100:.0f}%)")
    print(f"   Analyses Completed: {len(analyses)} ({len(analyses)/len(all_signals)*100:.0f}%)")
    print(f"   Strategies Generated: {len(strategies)} ({len(strategies)/len(analyses)*100:.0f}%)")
    
    print(f"\n📈 Intelligence Quality:")
    avg_confidence = sum(s['confidence'] for s in all_signals) / len(all_signals)
    avg_impact = sum(a['impact_score'] for a in analyses) / len(analyses)
    print(f"   Average Signal Confidence: {avg_confidence:.0%}")
    print(f"   Average Impact Score: {avg_impact:.1f}/10")
    print(f"   High Threat Signals: {len(high_threats)}/{len(analyses)} ({len(high_threats)/len(analyses)*100:.0f}%)")
    
    print(f"\n🎯 Actionability:")
    print(f"   Strategies Requiring Immediate Action: {len(immediate)}")
    print(f"   Marketing Content Generated: {len(strategies) * 3} pieces")
    print(f"   Competitors Fully Analyzed: {len(set(s['competitor'] for s in strategies))}")
    
    # ==========================================================================
    # Final Summary
    # ==========================================================================
    print_section("🎉 PIPELINE TEST COMPLETED", '=')
    
    print("\n✅ All Agents Operational:")
    print("   ✓ Scout Agent - Signal extraction from raw data")
    print("   ✓ Analyst Agent - Impact scoring and threat assessment")
    print("   ✓ Strategist Agent - Strategy and content generation")
    
    print("\n📦 Deliverables Generated:")
    print(f"   • {len(all_signals)} structured market signals")
    print(f"   • {len(analyses)} competitive threat analyses")
    print(f"   • {len(strategies)} response strategies")
    print(f"   • {len(action_plan['marketing_campaigns'])} marketing campaigns")
    print(f"   • 1 executive action plan")
    
    print("\n🚀 System Ready for Production!")
    print("   Next: Integrate with API layer for real-time processing")
    
    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
