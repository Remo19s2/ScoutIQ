"""
FULL INTEGRATION TEST
Competitor Discovery → Website Finder → Website Crawler
"""
from competitor_discovery import discover_competitors
from website_finder import find_website
from website_crawler import crawl_website
import time

print("=" * 80)
print("SCOUTIQ - FULL COMPETITOR INTELLIGENCE PIPELINE")
print("=" * 80)

# Configuration
BUSINESS_TYPE = "pizza restaurant"
LOCATION = "coimbatore"
NUM_COMPETITORS = 5  # Test with top 5 competitors
RADIUS = 3000  # 3km radius

# STEP 1: Discover Competitors
print(f"\n{'='*80}")
print(f"STEP 1: COMPETITOR DISCOVERY")
print(f"{'='*80}")
print(f"Business Type: {BUSINESS_TYPE}")
print(f"Location: {LOCATION}")
print(f"Radius: {RADIUS}m\n")

competitors = discover_competitors(BUSINESS_TYPE, LOCATION, radius=RADIUS)
print(f"\n✓ Discovered {len(competitors)} competitors")

# Filter for well-known brands (better chance of having websites)
major_brands = ['Pizza Hut', 'Dominos', 'Domino', 'McDonald', 'Subway', 'KFC', 
                'Starbucks', 'Pizza', 'Cafe Coffee Day']

priority_competitors = []
for comp in competitors:
    name = comp['name']
    if any(brand.lower() in name.lower() for brand in major_brands):
        if len(priority_competitors) < NUM_COMPETITORS:
            priority_competitors.append(comp)

# Fill remaining slots
for comp in competitors:
    if comp not in priority_competitors and len(priority_competitors) < NUM_COMPETITORS:
        priority_competitors.append(comp)

print(f"\nSelected top {len(priority_competitors)} competitors for analysis:")
for i, comp in enumerate(priority_competitors, 1):
    print(f"  {i}. {comp['name']}")

# STEP 2: Find Websites
print(f"\n{'='*80}")
print(f"STEP 2: WEBSITE DISCOVERY")
print(f"{'='*80}\n")

competitors_with_websites = []
for i, competitor in enumerate(priority_competitors, 1):
    name = competitor['name']
    print(f"[{i}/{len(priority_competitors)}] Searching website for: {name}")
    
    try:
        website = find_website(name, LOCATION)
        if website:
            print(f"  ✓ Found: {website}")
            competitors_with_websites.append({
                'name': name,
                'lat': competitor['lat'],
                'lon': competitor['lon'],
                'website': website
            })
        else:
            print(f"  ✗ No website found")
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
    
    time.sleep(2)  # Rate limiting

print(f"\n✓ Found {len(competitors_with_websites)} websites")

# STEP 3: Crawl Websites for Promotions
print(f"\n{'='*80}")
print(f"STEP 3: PROMOTIONAL CONTENT EXTRACTION")
print(f"{'='*80}\n")

crawl_results = []
for i, competitor in enumerate(competitors_with_websites, 1):
    print(f"[{i}/{len(competitors_with_websites)}] ", end="")
    
    try:
        result = crawl_website(competitor, timeout=20000)
        crawl_results.append(result)
        
        if result['promotions']:
            print(f"  ✓ Extracted {len(result['promotions'])} promotions")
        else:
            print(f"  ⚠ No promotions found")
    
    except Exception as e:
        print(f"  ✗ Crawl error: {str(e)}")
    
    time.sleep(3)  # Rate limiting between crawls

# FINAL SUMMARY
print(f"\n{'='*80}")
print(f"PIPELINE EXECUTION SUMMARY")
print(f"{'='*80}")

print(f"\n📊 Statistics:")
print(f"  • Competitors discovered: {len(competitors)}")
print(f"  • Websites found: {len(competitors_with_websites)}/{NUM_COMPETITORS}")
print(f"  • Websites crawled: {len(crawl_results)}")
print(f"  • Successful crawls: {len([r for r in crawl_results if r['status'] == 'success'])}")
print(f"  • Total promotions extracted: {sum(len(r['promotions']) for r in crawl_results)}")

print(f"\n{'='*80}")
print(f"COMPETITOR INTELLIGENCE REPORT")
print(f"{'='*80}\n")

for result in crawl_results:
    print(f"🏢 {result['competitor']}")
    print(f"   Website: {result['website']}")
    print(f"   Status: {result['status'].upper()}")
    
    if result['promotions']:
        print(f"   Promotions ({len(result['promotions'])}):")
        for promo in result['promotions'][:5]:  # Show top 5
            print(f"     • {promo}")
    else:
        print(f"   Promotions: None found")
    
    if result.get('error'):
        print(f"   Error: {result['error']}")
    
    print()

print(f"{'='*80}")
print(f"NEXT STEPS")
print(f"{'='*80}")
print("\n✓ Data collection complete!")
print("\nNext phases:")
print("  1. Feed data to SCOUT AGENT for structured analysis")
print("  2. Use ANALYST AGENT to identify patterns and trends")
print("  3. Apply STRATEGIST AGENT to generate recommendations")
print("\nExample Scout Agent output:")
print("  Raw text: 'Buy 1 Get 1 Free Large Pizza'")
print("  Structured: {event_type: 'promotion', offer: 'buy1get1', ...}")
