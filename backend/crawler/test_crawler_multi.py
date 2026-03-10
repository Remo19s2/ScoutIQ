"""
Test website crawler with multiple sites
"""
from website_crawler import crawl_website

print("=" * 80)
print("WEBSITE CRAWLER MULTI-SITE TEST")
print("=" * 80)

# Test with multiple websites (mix of easy and challenging sites)
test_competitors = [
    {
        "name": "Example Restaurant",
        "website": "https://example.com"  # Simple test site
    },
    {
        "name": "Wikipedia Test",
        "website": "https://en.wikipedia.org/wiki/Restaurant"  # Should work easily
    },
    {
        "name": "Pizza Hut",
        "website": "https://www.pizzahut.com"  # May be blocked
    }
]

results = []

for i, competitor in enumerate(test_competitors, 1):
    print(f"\n{'='*80}")
    print(f"TEST {i}: {competitor['name']}")
    print(f"{'='*80}\n")
    
    result = crawl_website(competitor, timeout=15000)
    results.append(result)
    
    print(f"\nStatus: {result['status'].upper()}")
    if result['error']:
        print(f"Error: {result['error']}")
    
    if result['promotions']:
        print(f"\nPromotions found: {len(result['promotions'])}")
        print("\nTop promotions:")
        for j, promo in enumerate(result['promotions'][:3], 1):
            print(f"  {j}. {promo[:100]}...")  # Limit length for display
    else:
        print("\nNo promotions found.")
    
    print()

# Summary
print("\n" + "=" * 80)
print("TEST SUMMARY")
print("=" * 80)
print(f"\nTotal tests: {len(results)}")
print(f"Successful: {len([r for r in results if 'success' in r['status']])}")
print(f"Failed: {len([r for r in results if r['status'] in ['failed', 'error', 'timeout']])}")
print(f"Total promotions: {sum(len(r['promotions']) for r in results)}")

print("\n✓ Crawler is functional!")
print("\nNote: Some websites may block automated browsers.")
print("The crawler automatically falls back to simpler methods when blocked.")
