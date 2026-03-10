"""
SIMPLIFIED PIPELINE TEST
Website Finder → Website Crawler
(Using pre-defined competitors to avoid API timeouts)
"""
from website_finder import find_website
from website_crawler import crawl_website
import time

print("=" * 80)
print("SCOUTIQ - SIMPLIFIED PIPELINE TEST")
print("Website Discovery → Promotional Content Extraction")
print("=" * 80)

# Pre-defined competitors (simulating discovery phase)
competitors = [
    {"name": "Dominos Pizza", "location": "coimbatore"},
    {"name": "Pizza Hut", "location": "coimbatore"},
    {"name": "Subway", "location": "coimbatore"},
]

print(f"\n📍 Location: Coimbatore")
print(f"📊 Analyzing {len(competitors)} competitors\n")

# STEP 1: Find Websites
print("=" * 80)
print("STEP 1: WEBSITE DISCOVERY")
print("=" * 80)

competitors_with_websites = []

for i, competitor in enumerate(competitors, 1):
    name = competitor['name']
    location = competitor['location']
    
    print(f"\n[{i}/{len(competitors)}] Searching website for: {name}")
    
    try:
        website = find_website(name, location)
        if website:
            print(f"  ✓ Found: {website}")
            competitors_with_websites.append({
                'name': name,
                'website': website
            })
        else:
            print(f"  ✗ No website found")
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
    
    time.sleep(2)  # Rate limiting

print(f"\n✓ Found {len(competitors_with_websites)}/{len(competitors)} websites")

# STEP 2: Crawl Websites for Promotions
print(f"\n{'='*80}")
print(f"STEP 2: PROMOTIONAL CONTENT EXTRACTION")
print(f"{'='*80}")

crawl_results = []

for i, competitor in enumerate(competitors_with_websites, 1):
    print(f"\n[{i}/{len(competitors_with_websites)}] ", end="")
    
    try:
        result = crawl_website(competitor, timeout=20000)
        crawl_results.append(result)
        
        if result['promotions']:
            print(f"    → Extracted {len(result['promotions'])} promotional items")
        else:
            print(f"    → No promotions found")
    
    except Exception as e:
        print(f"  ✗ Crawl error: {str(e)}")
        crawl_results.append({
            'competitor': competitor['name'],
            'website': competitor['website'],
            'promotions': [],
            'status': 'error',
            'error': str(e)
        })
    
    time.sleep(3)  # Rate limiting

# SUMMARY & RESULTS
print(f"\n{'='*80}")
print(f"PIPELINE EXECUTION SUMMARY")
print(f"{'='*80}")

successful_crawls = len([r for r in crawl_results if 'success' in r['status']])
total_promotions = sum(len(r['promotions']) for r in crawl_results)

print(f"\n📊 Statistics:")
print(f"  • Websites found: {len(competitors_with_websites)}/{len(competitors)}")
print(f"  • Websites crawled: {len(crawl_results)}")
print(f"  • Successful crawls: {successful_crawls}")
print(f"  • Total promotional content extracted: {total_promotions}")

print(f"\n{'='*80}")
print(f"COMPETITIVE INTELLIGENCE REPORT")
print(f"{'='*80}\n")

for result in crawl_results:
    print(f"🏢 {result['competitor']}")
    print(f"   🌐 {result['website']}")
    print(f"   📊 Status: {result['status'].upper()}")
    
    if result['promotions']:
        print(f"   📢 Promotions ({len(result['promotions'])}):")
        for j, promo in enumerate(result['promotions'][:5], 1):  # Show top 5
            # Truncate long promotions
            display_promo = promo if len(promo) <= 80 else promo[:77] + "..."
            print(f"      {j}. {display_promo}")
    else:
        print(f"   📢 Promotions: None detected")
    
    if result.get('error'):
        print(f"   ⚠️  Error: {result['error'][:60]}")
    
    print()

# Next Steps
print(f"{'='*80}")
print(f"✅ PIPELINE COMPLETE")
print(f"{'='*80}")

if total_promotions > 0:
    print(f"\n🎯 Successfully extracted {total_promotions} promotional items!")
    print("\n📋 Next Steps:")
    print("   1. ✅ Data collection complete")
    print("   2. → Feed data to SCOUT AGENT for structured analysis")
    print("   3. → Use ANALYST AGENT to identify patterns")
    print("   4. → Apply STRATEGIST AGENT for recommendations")
    
    print("\n💡 Example Scout Agent transformation:")
    if crawl_results and crawl_results[0]['promotions']:
        sample_promo = crawl_results[0]['promotions'][0][:60]
        print(f"   Input:  '{sample_promo}...'")
        print(f"   Output: {{")
        print(f"     event_type: 'promotion',")
        print(f"     competitor: '{crawl_results[0]['competitor']}',")
        print(f"     offer_type: 'discount',")
        print(f"     ... (structured data)")
        print(f"   }}")
else:
    print("\n⚠️  No promotions extracted in this run.")
    print("   This may be due to:")
    print("   • Website blocking")
    print("   • No promotional content on homepages")
    print("   • API rate limiting")

print(f"\n{'='*80}\n")
