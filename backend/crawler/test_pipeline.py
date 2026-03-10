"""
Integration test: Competitor Discovery + Website Finder
This demonstrates the complete pipeline from discovery to website extraction
"""
from competitor_discovery import discover_competitors
from website_finder import find_website

print("=" * 70)
print("SCOUTIQ - COMPETITOR INTELLIGENCE PIPELINE")
print("=" * 70)

# Step 1: Discover competitors
business_type = "pizza restaurant"
location = "coimbatore"

print(f"\n[STEP 1] Discovering competitors...")
print(f"Business Type: {business_type}")
print(f"Location: {location}\n")

competitors = discover_competitors(business_type, location, radius=3000)
print(f"\n✓ Found {len(competitors)} potential competitors")

# Step 2: Find websites for top competitors
print(f"\n[STEP 2] Finding websites for top 10 competitors...")
print("=" * 70)

# Filter for well-known brands (you can adjust this logic)
major_brands = ['Dominos', 'Pizza Hut', 'KFC', 'McDonald', 'Starbucks', 
                'Subway', 'Pizza', 'Burger']

top_competitors = []
for comp in competitors:
    name = comp['name']
    # Prioritize major brands
    if any(brand.lower() in name.lower() for brand in major_brands):
        if len(top_competitors) < 10:
            top_competitors.append(comp)

# Fill remaining slots with other competitors
for comp in competitors:
    if comp not in top_competitors and len(top_competitors) < 10:
        top_competitors.append(comp)

# Find websites
results = []
for i, competitor in enumerate(top_competitors, 1):
    name = competitor['name']
    print(f"\n[{i}/10] {name}")
    print(f"  Location: ({competitor['lat']}, {competitor['lon']})")
    
    try:
        website = find_website(name, location)
        if website:
            print(f"  ✓ Website: {website}")
            results.append({
                'name': name,
                'lat': competitor['lat'],
                'lon': competitor['lon'],
                'website': website
            })
        else:
            print(f"  ✗ No website found")
            results.append({
                'name': name,
                'lat': competitor['lat'],
                'lon': competitor['lon'],
                'website': None
            })
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
    
    # Small delay to avoid rate limiting
    import time
    if i < len(top_competitors):
        time.sleep(2)

# Summary
print("\n" + "=" * 70)
print("PIPELINE SUMMARY")
print("=" * 70)
print(f"\nTotal competitors discovered: {len(competitors)}")
print(f"Websites found: {len([r for r in results if r['website']])}/{len(results)}")

print("\n✓ Competitors with websites:")
for result in results:
    if result['website']:
        print(f"  • {result['name']}: {result['website']}")

print("\n\nNEXT STEPS:")
print("  1. Build web crawler to scrape these websites")
print("  2. Extract: offers, menus, prices, promotions")
print("  3. Feed data to Scout Agent for analysis")
