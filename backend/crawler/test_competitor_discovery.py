"""
Test script for competitor discovery module
"""
from competitor_discovery import discover_competitors

# Test the competitor discovery
competitors = discover_competitors("pizza restaurant", "coimbatore")

print("\n=== Competitor Discovery Results ===")
print(f"Total competitors found: {len(competitors)}")
print("\nList of competitors:")
for competitor in competitors:
    print(f"  - {competitor['name']}")
