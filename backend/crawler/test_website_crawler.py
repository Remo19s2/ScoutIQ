"""
Test script for website crawler module
"""
from website_crawler import crawl_website

print("=" * 70)
print("WEBSITE CRAWLER TEST")
print("=" * 70)

# Test with a well-known website
test_competitor = {
    "name": "Pizza Hut",
    "website": "https://www.pizzahut.com"
}

print(f"\nCrawling: {test_competitor['name']}")
print(f"URL: {test_competitor['website']}\n")

data = crawl_website(test_competitor)

print("\n" + "=" * 70)
print("RESULTS")
print("=" * 70)
print(f"\nCompetitor: {data['competitor']}")
print(f"Website: {data['website']}")
print(f"Status: {data['status']}")

if data['error']:
    print(f"Error: {data['error']}")

print(f"\nPromotions Found: {len(data['promotions'])}")

if data['promotions']:
    print("\n📢 Promotional Content:")
    for i, promo in enumerate(data['promotions'], 1):
        print(f"  {i}. {promo}")
else:
    print("\nNo promotions detected.")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
