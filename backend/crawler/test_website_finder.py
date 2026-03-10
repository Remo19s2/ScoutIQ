"""
Test script for website finder module
"""
from website_finder import find_website, find_website_with_details

# Test 1: Simple website lookup
print("=" * 60)
print("Test 1: Finding website for Dominos Pizza in Coimbatore")
print("=" * 60)

site = find_website("Dominos Pizza", "Coimbatore")
print(f"\nWebsite URL: {site}")

# Test 2: Detailed results
print("\n" + "=" * 60)
print("Test 2: Detailed website information")
print("=" * 60)

result = find_website_with_details("Dominos Pizza", "Coimbatore")
print(f"\nBusiness: {result['name']}")
print(f"Website: {result['website']}")

# Test 3: Multiple businesses
print("\n" + "=" * 60)
print("Test 3: Finding websites for multiple competitors")
print("=" * 60)

competitors = ["Pizza Hut", "McDonald's"]
for comp in competitors:
    site = find_website(comp, "Coimbatore")
    print(f"\n{comp}: {site}")
