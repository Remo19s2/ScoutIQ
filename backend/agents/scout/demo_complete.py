"""
COMPREHENSIVE DEMO: End-to-End ScoutIQ Pipeline
Shows complete transformation from raw competitor data to structured signals
"""
import sys
import io
from scout_agent import ScoutAgent

# Fix Unicode encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

print("=" * 80)
print("SCOUTIQ - COMPLETE SIGNAL TRANSFORMATION DEMO")
print("=" * 80)

# Simulated crawler output (real data from previous crawls)
crawler_output = [
    {
        "competitor": "Pizza Hut",
        "website": "https://pizzahut.com",
        "promotions": [
            "Buy 1 Get 1 Free on Large Pizzas",
            "Weekend Family Combo Deal ₹999",
            "50% off on Second Pizza",
            "Free Delivery on Orders Above $25",
            "Limited Time: Big Pizza Box at ₹699"
        ]
    },
    {
        "competitor": "Dominos Pizza",
        "website": "https://dominos.com",
        "promotions": [
            "Any 2 Medium Pizzas for $19.99",
            "30% off on All Orders This Weekend",
            "Buy 3 Pizzas Get 1 Free",
            "Everyday Value Deal starting at ₹199"
        ]
    },
    {
        "competitor": "Subway",
        "website": "https://subway.com",
        "promotions": [
            "Sub of the Day: Buy 1 Get 1 at 50% off",
            "Footlong Deal for $7.99",
            "Meal Combo with Free Cookie ₹299"
        ]
    }
]

print("\n📊 CRAWLER OUTPUT")
print("=" * 80)

total_raw_promotions = 0
for data in crawler_output:
    print(f"\n{data['competitor']}")
    print(f"  Website: {data['website']}")
    print(f"  Raw promotions: {len(data['promotions'])}")
    total_raw_promotions += len(data['promotions'])

print(f"\nTotal raw promotional texts: {total_raw_promotions}")

# TRANSFORM WITH SCOUT AGENT
print("\n" + "=" * 80)
print("🤖 SCOUT AGENT PROCESSING")
print("=" * 80)

agent = ScoutAgent()
all_signals = []

for data in crawler_output:
    signals = agent.extract_signals(data)
    all_signals.extend(signals)
    print(f"\n{data['competitor']}: {len(signals)} signals extracted")

print(f"\n✓ Total structured signals: {len(all_signals)}")

# ANALYZE SIGNALS
print("\n" + "=" * 80)
print("📈 SIGNAL ANALYSIS")
print("=" * 80)

# Group by competitor
competitor_signals = {}
for signal in all_signals:
    comp = signal['competitor']
    if comp not in competitor_signals:
        competitor_signals[comp] = []
    competitor_signals[comp].append(signal)

print("\n🏪 Competitor Breakdown:")
for comp, signals in competitor_signals.items():
    avg_confidence = sum(s['confidence'] for s in signals) / len(signals)
    with_price = len([s for s in signals if s['price']])
    print(f"\n  {comp}:")
    print(f"    • Signals: {len(signals)}")
    print(f"    • Avg Confidence: {avg_confidence:.0%}")
    print(f"    • With Price Info: {with_price}/{len(signals)}")

# Offer type distribution
offer_types = {}
for signal in all_signals:
    offer_type = signal['offer_type']
    offer_types[offer_type] = offer_types.get(offer_type, 0) + 1

print("\n📊 Offer Type Distribution:")
for offer_type, count in sorted(offer_types.items(), key=lambda x: x[1], reverse=True):
    percentage = (count / len(all_signals)) * 100
    print(f"  • {offer_type.capitalize()}: {count} ({percentage:.0f}%)")

# Price analysis
signals_with_price = [s for s in all_signals if s['price']]
if signals_with_price:
    avg_price = sum(s['price'] for s in signals_with_price) / len(signals_with_price)
    min_price = min(s['price'] for s in signals_with_price)
    max_price = max(s['price'] for s in signals_with_price)
    
    print("\n💰 Price Analysis:")
    print(f"  • Signals with pricing: {len(signals_with_price)}/{len(all_signals)}")
    print(f"  • Average price: ₹{avg_price:.2f}")
    print(f"  • Price range: ₹{min_price} - ₹{max_price}")

# DETAILED SIGNAL VIEW
print("\n" + "=" * 80)
print("🔍 DETAILED STRUCTURED SIGNALS")
print("=" * 80)

for i, signal in enumerate(all_signals, 1):
    print(f"\n┌─ Signal #{i} " + "─" * 65)
    print(f"│")
    print(f"│ Competitor:    {signal['competitor']}")
    print(f"│ Event Type:    {signal['event_type']}")
    print(f"│ Offer Type:    {signal['offer_type'].upper()}")
    print(f"│ Product:       {signal['product'] or 'N/A'}")
    print(f"│ Price:         {('₹' + str(signal['price'])) if signal['price'] else 'N/A'}")
    print(f"│ Discount:      {str(signal['discount_percentage']) + '%' if signal['discount_percentage'] else 'N/A'}")
    print(f"│ Confidence:    {signal['confidence']:.0%} {'🟢' if signal['confidence'] >= 0.8 else '🟡' if signal['confidence'] >= 0.6 else '🔴'}")
    print(f"│")
    print(f"│ Raw Text:")
    # Wrap long text
    text = signal['raw_text']
    if len(text) > 65:
        words = text.split()
        line = "│   "
        for word in words:
            if len(line) + len(word) + 1 <= 75:
                line += word + " "
            else:
                print(line.rstrip())
                line = "│   " + word + " "
        if line.strip() != "│":
            print(line.rstrip())
    else:
        print(f"│   {text}")
    print(f"│")
    print(f"└" + "─" * 77)

# ACTIONABLE INSIGHTS
print("\n" + "=" * 80)
print("💡 ACTIONABLE INSIGHTS")
print("=" * 80)

# Find BOGO offers
bogo_offers = [s for s in all_signals if s['offer_type'] == 'bogo']
if bogo_offers:
    print(f"\n⚠️  BOGO Alerts: {len(bogo_offers)} competitors running buy-one-get-one offers")
    for signal in bogo_offers:
        print(f"    • {signal['competitor']}: {signal['raw_text'][:60]}...")

# Find discount offers
discount_offers = [s for s in all_signals if s['discount_percentage']]
if discount_offers:
    print(f"\n📉 Discount Alerts: {len(discount_offers)} competitors offering percentage discounts")
    for signal in discount_offers:
        print(f"    • {signal['competitor']}: {signal['discount_percentage']}% off")

# Find low price points
low_price_signals = [s for s in all_signals if s['price'] and s['price'] < 300]
if low_price_signals:
    print(f"\n💵 Budget Offers: {len(low_price_signals)} deals under ₹300")
    for signal in sorted(low_price_signals, key=lambda x: x['price']):
        print(f"    • {signal['competitor']}: ₹{signal['price']} - {signal['raw_text'][:50]}...")

# High confidence signals
high_conf = [s for s in all_signals if s['confidence'] >= 0.8]
print(f"\n✅ High Confidence Signals: {len(high_conf)}/{len(all_signals)} ({len(high_conf)/len(all_signals)*100:.0f}%)")

# NEXT STEPS
print("\n" + "=" * 80)
print("🚀 PIPELINE STATUS & NEXT STEPS")
print("=" * 80)

print("\n✅ COMPLETED:")
print("  1. ✅ Competitor Discovery (OpenStreetMap)")
print("  2. ✅ Website Finder (Multi-strategy search)")
print("  3. ✅ Website Crawler (Playwright + fallback)")
print("  4. ✅ Scout Agent (Rule-based signal extraction)")

print("\n📋 NEXT PHASES:")
print("  5. → ANALYST AGENT")
print("       • Calculate impact scores")
print("       • Assess threat levels")
print("       • Detect market trends")
print("       • Generate insights")
print("\n  6. → STRATEGIST AGENT")
print("       • Create response strategies")
print("       • Generate recommendations")
print("       • Prioritize actions")
print("       • Build competitive playbook")

print("\n💡 Current Capabilities:")
print("  ✓ Discovers competitors in any location")
print("  ✓ Finds official websites automatically")
print("  ✓ Extracts promotional content from websites")
print("  ✓ Converts raw text to structured signals")
print("  ✓ Filters irrelevant content")
print("  ✓ Detects offer types, prices, products")
print("  ✓ Calculates confidence scores")

print("\n" + "=" * 80)
print("✅ DEMO COMPLETE - ScoutIQ Intelligence Pipeline Operational!")
print("=" * 80 + "\n")
