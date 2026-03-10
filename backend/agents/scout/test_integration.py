"""
INTEGRATION TEST: Crawler → Scout Agent
Full pipeline test showing raw data transformation to structured signals
"""
import sys
import os

# Add crawler directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'crawler'))

from website_finder import find_website
from website_crawler import crawl_website
from scout_agent import ScoutAgent
import time

print("=" * 80)
print("SCOUTIQ - CRAWLER → SCOUT AGENT INTEGRATION")
print("=" * 80)

# Test competitors
competitors = [
    {"name": "Dominos Pizza", "location": "coimbatore"},
    {"name": "Subway", "location": "coimbatore"}
]

print(f"\n📍 Testing with {len(competitors)} competitors")
print(f"Pipeline: Website Discovery → Crawling → Signal Extraction\n")

# STEP 1: Find websites and crawl
print("=" * 80)
print("STEP 1 & 2: WEBSITE DISCOVERY & CRAWLING")
print("=" * 80)

crawl_results = []

for i, competitor in enumerate(competitors, 1):
    name = competitor['name']
    location = competitor['location']
    
    print(f"\n[{i}/{len(competitors)}] Processing: {name}")
    
    # Find website
    try:
        website = find_website(name, location)
        if website:
            print(f"  ✓ Website: {website}")
            
            # Crawl website
            time.sleep(2)
            result = crawl_website({'name': name, 'website': website}, timeout=15000)
            
            if result['status'] in ['success', 'success_fallback']:
                print(f"  ✓ Crawled: {len(result['promotions'])} promotions found")
                crawl_results.append(result)
            else:
                print(f"  ✗ Crawl failed: {result.get('error', 'Unknown error')}")
        else:
            print(f"  ✗ Website not found")
    
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")

print(f"\n✓ Successfully crawled {len(crawl_results)} websites")

# STEP 2: Extract signals with Scout Agent
print(f"\n{'='*80}")
print(f"STEP 3: SCOUT AGENT - SIGNAL EXTRACTION")
print(f"{'='*80}")

agent = ScoutAgent()
all_signals = []

for crawl_data in crawl_results:
    competitor = crawl_data['competitor']
    promotions = crawl_data['promotions']
    
    print(f"\n🔍 Analyzing: {competitor}")
    print(f"   Raw promotions: {len(promotions)}")
    
    signals = agent.extract_signals(crawl_data)
    all_signals.extend(signals)
    
    print(f"   Structured signals: {len(signals)}")
    
    # Show sample signals
    if signals:
        print(f"\n   Sample signals:")
        for signal in signals[:3]:  # Show first 3
            print(f"     • {signal['offer_type'].upper()}: {signal['raw_text'][:60]}...")
            if signal['price']:
                print(f"       Price: {signal['price']}")
            if signal['product']:
                print(f"       Product: {signal['product']}")
            print(f"       Confidence: {signal['confidence']:.0%}")

# SUMMARY
print(f"\n{'='*80}")
print(f"PIPELINE EXECUTION SUMMARY")
print(f"{'='*80}")

print(f"\n📊 Statistics:")
print(f"  • Websites crawled: {len(crawl_results)}")
print(f"  • Total raw promotions: {sum(len(r['promotions']) for r in crawl_results)}")
print(f"  • Structured signals extracted: {len(all_signals)}")
print(f"  • Average confidence: {sum(s['confidence'] for s in all_signals) / len(all_signals):.0%}" if all_signals else "  • Average confidence: N/A")

# Breakdown by offer type
if all_signals:
    offer_types = {}
    for signal in all_signals:
        offer_type = signal['offer_type']
        offer_types[offer_type] = offer_types.get(offer_type, 0) + 1
    
    print(f"\n📈 Signal Breakdown by Type:")
    for offer_type, count in sorted(offer_types.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {offer_type.capitalize()}: {count}")

# Show detailed signals
if all_signals:
    print(f"\n{'='*80}")
    print(f"STRUCTURED MARKET SIGNALS")
    print(f"{'='*80}\n")
    
    for i, signal in enumerate(all_signals[:10], 1):  # Show first 10
        print(f"Signal #{i}")
        print(f"  Competitor: {signal['competitor']}")
        print(f"  Event Type: {signal['event_type']}")
        print(f"  Offer Type: {signal['offer_type']}")
        print(f"  Product: {signal['product'] or 'N/A'}")
        print(f"  Price: {signal['price'] or 'N/A'}")
        print(f"  Discount: {signal['discount_percentage'] or 'N/A'}%")
        print(f"  Confidence: {signal['confidence']:.0%}")
        print(f"  Raw Text: {signal['raw_text'][:80]}...")
        print()

# Next steps
print(f"{'='*80}")
print(f"✅ INTEGRATION COMPLETE")
print(f"{'='*80}")

if all_signals:
    print(f"\n🎯 Successfully transformed {len(all_signals)} raw promotions into structured signals!")
    
    print(f"\n📋 What's Next:")
    print(f"   1. ✅ Crawler extracts raw promotional text")
    print(f"   2. ✅ Scout Agent converts to structured signals")
    print(f"   3. → ANALYST AGENT will process signals to:")
    print(f"      • Calculate impact scores")
    print(f"      • Detect threat levels")
    print(f"      • Identify trends")
    print(f"   4. → STRATEGIST AGENT will generate:")
    print(f"      • Competitive recommendations")
    print(f"      • Response strategies")
    print(f"      • Action items")
    
    print(f"\n💡 Example Analyst Input:")
    if all_signals:
        sample = all_signals[0]
        print(f"   {sample}")
        print(f"\n   Analyst Output:")
        print(f"   {{")
        print(f"     'threat_level': 'medium',")
        print(f"     'impact_score': 7.5,")
        print(f"     'recommendation': 'Monitor closely - similar offers detected'")
        print(f"   }}")
else:
    print(f"\n⚠️  No signals extracted in this run.")

print(f"\n{'='*80}\n")
