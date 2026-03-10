"""
Competitor Discovery Module using OpenStreetMap Overpass API
"""
import requests
import time
import re
from typing import List, Dict, Optional


class CompetitorDiscoveryError(Exception):
    """Custom exception for competitor discovery errors"""
    pass


# Business type to OSM category mapping
BUSINESS_CATEGORY_MAP = {
    'restaurant': {'amenity': ['restaurant', 'fast_food']},
    'cafe': {'amenity': ['cafe']},
    'coffee': {'amenity': ['cafe']},
    'gym': {'leisure': ['fitness_centre', 'sports_centre']},
    'fitness': {'leisure': ['fitness_centre', 'sports_centre']},
    'bakery': {'shop': ['bakery']},
    'hotel': {'tourism': ['hotel']},
    'bar': {'amenity': ['bar', 'pub']},
    'pub': {'amenity': ['bar', 'pub']},
    'pharmacy': {'amenity': ['pharmacy']},
    'supermarket': {'shop': ['supermarket']},
    'convenience': {'shop': ['convenience']},
    'bank': {'amenity': ['bank']},
    'salon': {'shop': ['hairdresser', 'beauty']},
    'spa': {'leisure': ['spa']},
    'store': {'shop': ['*']},
}

# Words to filter out from results based on business type
FILTER_WORDS = {
    'gym': ['mess', 'restaurant', 'sweet', 'bakery', 'hotel', 'cafe', 'pizza', 'burger'],
    'fitness': ['mess', 'restaurant', 'sweet', 'bakery', 'hotel', 'cafe', 'pizza', 'burger'],
    'cafe': ['gym', 'fitness', 'hotel', 'mess'],
    'hotel': ['gym', 'fitness', 'restaurant', 'mess', 'cafe'],
    'bakery': ['gym', 'fitness', 'hotel', 'mess'],
}


def get_coordinates(location: str) -> tuple[float, float]:
    """
    Convert location name to coordinates using Nominatim API.
    
    Args:
        location: Name of the location (e.g., "coimbatore", "New York")
    
    Returns:
        Tuple of (latitude, longitude)
    
    Raises:
        CompetitorDiscoveryError: If location cannot be geocoded
    """
    nominatim_url = "https://nominatim.openstreetmap.org/search"
    headers = {
        'User-Agent': 'ScoutIQ-CompetitorDiscovery/1.0'
    }
    params = {
        'q': location,
        'format': 'json',
        'limit': 1
    }
    
    try:
        response = requests.get(nominatim_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        if not data:
            raise CompetitorDiscoveryError(f"Location '{location}' not found")
        
        lat = float(data[0]['lat'])
        lon = float(data[0]['lon'])
        
        return lat, lon
    
    except requests.exceptions.RequestException as e:
        raise CompetitorDiscoveryError(f"Failed to geocode location: {str(e)}")
    except (KeyError, IndexError, ValueError) as e:
        raise CompetitorDiscoveryError(f"Invalid response from geocoding service: {str(e)}")


def query_overpass_api(business_type: str, lat: float, lon: float, radius: int = 5000) -> List[Dict]:
    """
    Query Overpass API to find businesses of a specific type near coordinates.
    
    Args:
        business_type: Type of business (e.g., "restaurant", "gym", "cafe")
        lat: Latitude of center point
        lon: Longitude of center point
        radius: Search radius in meters (default: 5000m = 5km)
    
    Returns:
        List of competitor businesses with name, lat, lon, and address
    
    Raises:
        CompetitorDiscoveryError: If API query fails
    """
    overpass_url = "https://overpass-api.de/api/interpreter"
    
    # Normalize business type
    business_type_lower = business_type.lower().strip()
    
    # Get OSM category mapping
    category_map = BUSINESS_CATEGORY_MAP.get(business_type_lower)
    
    if not category_map:
        # Default fallback to restaurant if unknown type
        print(f"⚠️ Unknown business type '{business_type}', using restaurant as fallback")
        category_map = {'amenity': ['restaurant']}
    
    # Build Overpass query parts
    query_parts = []
    for osm_key, osm_values in category_map.items():
        value_filter = '|'.join(osm_values)
        query_parts.append(f'node["{osm_key}"~"{value_filter}"]["name"](around:{radius},{lat},{lon});')
        query_parts.append(f'way["{osm_key}"~"{value_filter}"]["name"](around:{radius},{lat},{lon});')
    
    # Build complete Overpass QL query
    overpass_query = f"""
    [out:json][timeout:25];
    (
      {chr(10).join(query_parts)}
    );
    out center;
    """
    
    print(f"🔍 Searching OpenStreetMap for: {business_type_lower}")
    print(f"   Category: {category_map}")
    
    try:
        response = requests.get(
            overpass_url,
            params={'data': overpass_query},
            timeout=30
        )
        response.raise_for_status()
        
        data = response.json()
        competitors = []
        seen_names = set()
        
        for element in data.get('elements', []):
            # Extract name
            name = element.get('tags', {}).get('name')
            if not name:
                continue
            
            # Skip duplicates
            if name in seen_names:
                continue
            
            # Filter out mismatched businesses
            if should_filter_name(name, business_type_lower):
                print(f"   ⏩ Filtered: {name} (doesn't match {business_type_lower})")
                continue
            
            # Extract coordinates
            if element['type'] == 'node':
                element_lat = element.get('lat')
                element_lon = element.get('lon')
            elif element['type'] == 'way' and 'center' in element:
                element_lat = element['center'].get('lat')
                element_lon = element['center'].get('lon')
            else:
                continue
            
            if element_lat is None or element_lon is None:
                continue
            
            # Extract address information
            tags = element.get('tags', {})
            address_parts = []
            
            if tags.get('addr:street'):
                address_parts.append(tags['addr:street'])
            if tags.get('addr:city'):
                address_parts.append(tags['addr:city'])
            
            address = ', '.join(address_parts) if address_parts else None
            
            competitor = {
                'name': name,
                'lat': element_lat,
                'lon': element_lon
            }
            
            if address:
                competitor['address'] = address
            
            competitors.append(competitor)
            seen_names.add(name)
        
        print(f"   ✓ Found {len(competitors)} competitors")
        return competitors
    
    except requests.exceptions.RequestException as e:
        raise CompetitorDiscoveryError(f"Failed to query Overpass API: {str(e)}")
    except (KeyError, ValueError) as e:
        raise CompetitorDiscoveryError(f"Invalid response from Overpass API: {str(e)}")


def should_filter_name(name: str, business_type: str) -> bool:
    """
    Check if a business name should be filtered out based on business type.
    
    Args:
        name: Business name to check
        business_type: Type of business we're searching for
    
    Returns:
        True if name should be filtered out, False otherwise
    """
    filter_words = FILTER_WORDS.get(business_type, [])
    name_lower = name.lower()
    
    for word in filter_words:
        if word in name_lower:
            return True
    
    return False


def discover_competitors(business_type: str, location: str, radius: int = 5000, max_results: int = 10) -> List[Dict]:
    """
    Discover competitors of a given business type in a specific location.
    
    Args:
        business_type: Type of business (e.g., "restaurant", "gym", "cafe")
        location: Location name (e.g., "coimbatore", "New York")
        radius: Search radius in meters (default: 5000m = 5km)
        max_results: Maximum number of competitors to return (default: 10)
    
    Returns:
        List of competitor businesses with name, lat, lon, and optionally address
    
    Example:
        >>> competitors = discover_competitors("restaurant", "coimbatore")
        >>> print(competitors)
        [
            {"name": "Dominos Pizza", "lat": 11.0168, "lon": 76.9558},
            {"name": "Pizza Hut", "lat": 11.0189, "lon": 76.9543}
        ]
    
    Raises:
        CompetitorDiscoveryError: If discovery process fails
    """
    try:
        # Step 1: Convert location to coordinates
        lat, lon = get_coordinates(location)
        print(f"📍 Location '{location}' geocoded to: {lat}, {lon}")
        
        # Small delay to respect API rate limits
        time.sleep(1)
        
        # Step 2: Query Overpass API for competitors
        all_competitors = query_overpass_api(business_type, lat, lon, radius)
        
        # Step 3: Limit results
        competitors = all_competitors[:max_results]
        
        print(f"✓ Returning top {len(competitors)} competitors (found {len(all_competitors)} total)")
        
        return competitors
    
    except CompetitorDiscoveryError:
        raise
    except Exception as e:
        raise CompetitorDiscoveryError(f"Unexpected error during competitor discovery: {str(e)}")


if __name__ == "__main__":
    # Quick test
    try:
        competitors = discover_competitors("pizza restaurant", "coimbatore")
        
        print("\nDiscovered Competitors:")
        print("-" * 50)
        for i, competitor in enumerate(competitors, 1):
            print(f"{i}. {competitor['name']}")
            print(f"   Location: {competitor['lat']}, {competitor['lon']}")
            if 'address' in competitor:
                print(f"   Address: {competitor['address']}")
            print()
        
    except CompetitorDiscoveryError as e:
        print(f"Error: {e}")
