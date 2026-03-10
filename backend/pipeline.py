"""
ScoutIQ Pipeline - Complete End-to-End Market Intelligence Processing
Orchestrates all components: Discovery → Crawling → Analysis → Strategy
"""
import sys
import os
from typing import Dict, Any, List

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from crawler.competitor_discovery import discover_competitors
from crawler.website_finder import find_website
from crawler.website_crawler import crawl_website, batch_crawl_websites
from agents.scout.scout_agent import ScoutAgent
from agents.analyst.analyst_agent import AnalystAgent
from agents.strategist.strategist_agent import StrategistAgent


def run_pipeline(business_type: str, location: str) -> Dict[str, Any]:
    """
    Execute complete market intelligence pipeline.
    
    Args:
        business_type: Type of business (e.g., "restaurant", "cafe", "pizza shop")
        location: Location to analyze (e.g., "Coimbatore", "Chennai")
    
    Returns:
        Complete analysis with competitors, promotions, threats, strategies, and marketing
    """
    print(f"\n{'='*80}")
    print(f"🚀 SCOUTIQ PIPELINE STARTED")
    print(f"{'='*80}")
    print(f"Business Type: {business_type}")
    print(f"Location: {location}")
    print(f"{'='*80}\n")
    
    # Initialize agents
    scout = ScoutAgent()
    analyst = AnalystAgent()
    strategist = StrategistAgent()
    
    # STEP 1: Discover Competitors
    print("📍 STEP 1: Discovering Competitors...")
    print("-" * 80)
    try:
        competitors_raw = discover_competitors(business_type, location, radius=5000)
        print(f"✓ Found {len(competitors_raw)} competitors")
        
        # Format competitors for response
        competitors = []
        for comp in competitors_raw[:10]:  # Limit to top 10
            competitors.append({
                'name': comp['name'],
                'address': comp.get('address', 'N/A'),
                'latitude': comp.get('lat'),
                'longitude': comp.get('lon')
            })
    except Exception as e:
        print(f"✗ Competitor discovery failed: {e}")
        competitors = []
    
    # STEP 2: Find Websites
    print("\n🌐 STEP 2: Finding Competitor Websites...")
    print("-" * 80)
    websites_found = []
    for comp in competitors:
        try:
            print(f"Searching for: {comp['name']}")
            website = find_website(comp['name'], location, business_type)
            if website:
                comp['website'] = website
                websites_found.append({
                    'name': comp['name'],
                    'website': website
                })
                print(f"  ✓ Found: {website}")
            else:
                comp['website'] = None
                print(f"  ℹ️ No verified website (business may not have online presence)")
        except Exception as e:
            print(f"  ✗ Error: {e}")
            comp['website'] = None
    
    print(f"\n✓ Found {len(websites_found)} verified websites out of {len(competitors)} competitors")
    
    # STEP 3: Crawl Websites
    print("\n🕷️  STEP 3: Crawling Competitor Websites...")
    print("-" * 80)
    
    competitors_with_websites = [c for c in competitors if c.get('website')]
    competitors_without_websites = [c for c in competitors if not c.get('website')]
    
    if competitors_without_websites:
        names = ', '.join([c['name'] for c in competitors_without_websites])
        print(f"ℹ️  Skipping {len(competitors_without_websites)} businesses without websites: {names}\n")
    
    crawl_results = []
    all_promotions = []
    
    for comp in competitors_with_websites:
        try:
            print(f"Crawling: {comp['name']} - {comp['website']}")
            result = crawl_website(
                {'name': comp['name'], 'website': comp['website']},
                timeout=2000,  # 2 second timeout for speed
                headless=True,
                use_fallback=True
            )
            
            if result and result.get('promotions'):
                crawl_results.append(result)
                promotions = result['promotions']
                print(f"  ✓ Extracted {len(promotions)} promotions")
                
                # Format promotions for response
                for promo in promotions:
                    all_promotions.append({
                        'competitor': comp['name'],
                        'text': promo,
                        'raw_text': promo,
                        'source': comp['website']
                    })
            else:
                print(f"  ✗ No promotions found")
        except Exception as e:
            print(f"  ✗ Crawling failed: {e}")
    
    print(f"\n✓ Crawled {len(crawl_results)} websites successfully")
    print(f"✓ Total promotions extracted: {len(all_promotions)}")
    
    # STEP 4: Extract Signals (Scout Agent)
    print("\n🤖 STEP 4: Scout Agent - Extracting Market Signals...")
    print("-" * 80)
    all_signals = []
    
    if crawl_results:
        for crawl_data in crawl_results:
            try:
                signals = scout.extract_signals(crawl_data)
                # Add source URL to each signal
                website_url = crawl_data.get('website', '#')
                for signal in signals:
                    signal['source'] = website_url
                all_signals.extend(signals)
            except Exception as e:
                print(f"✗ Signal extraction failed: {e}")
        
        print(f"✓ Extracted {len(all_signals)} structured signals")
        
        # Rank signals by impact score and keep top 5
        if len(all_signals) > 5:
            all_signals_sorted = sorted(all_signals, key=lambda x: x.get('impact_score', 0), reverse=True)
            all_signals = all_signals_sorted[:5]
            print(f"📊 Ranked signals by impact, focusing on top {len(all_signals)}")
    else:
        print("✗ No crawl data available for signal extraction")
    
    # STEP 5: Analyze Signals (Analyst Agent)
    print("\n📊 STEP 5: Analyst Agent - Calculating Impact & Threats...")
    print("-" * 80)
    analyses = []
    threats = []
    trends = []
    report = None
    
    if all_signals:
        try:
            analyses = analyst.analyze_signals(all_signals)
            
            # Sort by impact score and keep top 5 threats
            analyses_sorted = sorted(analyses, key=lambda x: x.get('impact_score', 0), reverse=True)
            top_analyses = analyses_sorted[:5]
            
            print(f"✓ Analyzed {len(analyses)} signals, focusing on top {len(top_analyses)} threats")
            
            # Format threats from top analyses only
            for analysis in top_analyses:
                threats.append({
                    'competitor': analysis['competitor'],
                    'threat_level': analysis['threat_level'],
                    'impact_score': analysis['impact_score'],
                    'insight': analysis['insight']
                })
            
            # Generate report (use all analyses for report, but focus on top threats)
            report = analyst.generate_competitive_report(top_analyses)
            
            # Get trends
            trend_summary = analyst.get_trend_summary()
            for comp, data in trend_summary.items():
                trends.append({
                    'competitor': comp,
                    'promotions': data['total_promotions'],
                    'promotion_count': data['total_promotions'],
                    'average_price': data.get('average_price')
                })
            
            # Generate AI insights (3 clear insights from top threats)
            insights = []
            for analysis in top_analyses[:3]:  # Top 3 for insights
                competitor = analysis['competitor']
                signal_text = analysis.get('signal_text', 'promotion')
                impact = analysis.get('impact_score', 0)
                threat = analysis.get('threat_level', 'MEDIUM')
                
                if impact >= 7:
                    insight = f"{competitor} running aggressive promotion: {signal_text[:80]}... High competitive pressure."
                elif impact >= 4:
                    insight = f"{competitor} active with {signal_text[:60]}... May impact market share."
                else:
                    insight = f"{competitor} has moderate promotion activity."
                
                insights.append(insight)
            
            # Store insights in report
            if not report:
                report = {}
            report['insights'] = insights
            
            print(f"✓ Threat assessment complete")
            if report and 'summary' in report:
                print(f"  High threats: {report['summary'].get('high_threats', 0)}")
                print(f"  Medium threats: {report['summary'].get('medium_threats', 0)}")
                print(f"  Insights generated: {len(insights)}")
            
        except Exception as e:
            print(f"✗ Analysis failed: {e}")
    else:
        print("✗ No signals available for analysis")
    
    # STEP 6: Generate Strategies (Strategist Agent)
    print("\n🎯 STEP 6: Strategist Agent - Generating Response Strategies...")
    print("-" * 80)
    strategies = []
    action_plan = None
    marketing_campaigns = []
    
    if analyses:
        try:
            all_strategies = strategist.generate_strategies(top_analyses)
            
            # Limit to top 3 strategies (prioritize by action priority)
            priority_order = {'IMMEDIATE': 1, 'URGENT': 2, 'NORMAL': 3, 'LOW': 4}
            strategies = sorted(
                all_strategies,
                key=lambda s: (priority_order.get(s.get('action_priority', 'NORMAL'), 3), -s.get('estimated_impact', 0))
            )[:3]
            
            print(f"✓ Generated {len(all_strategies)} strategies, prioritizing top {len(strategies)}")
            
            # Generate action plan
            action_plan = strategist.generate_action_plan(strategies)
            
            print(f"  Immediate actions: {action_plan['summary']['immediate_actions']}")
            print(f"  Urgent actions: {action_plan['summary']['urgent_actions']}")
            
            # Extract marketing campaigns
            if action_plan.get('marketing_campaigns'):
                marketing_campaigns = action_plan['marketing_campaigns']
            
        except Exception as e:
            print(f"✗ Strategy generation failed: {e}")
    else:
        print("✗ No analysis available for strategy generation")
    
    # Compile Final Results
    print("\n" + "="*80)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY")
    print("="*80)
    print(f"Competitors Found: {len(competitors)}")
    print(f"Websites Discovered: {len(websites_found)}")
    print(f"Top Signals: {len(all_signals)}")
    print(f"Strategies Generated: {len(strategies)}")
    print("="*80 + "\n")
    
    # Build promotions from top signals for frontend display
    display_promotions = []
    for signal in all_signals:
        display_promotions.append({
            'competitor': signal.get('competitor'),
            'text': signal.get('signal_text') or signal.get('raw_text'),
            'raw_text': signal.get('raw_text'),
            'source': signal.get('source', '#'),
            'impact_score': signal.get('impact_score', 0),
            'offer_type': signal.get('offer_type', 'general'),
            'price': signal.get('price'),
            'discount_percentage': signal.get('discount_percentage')
        })
    
    # Build response
    result = {
        'competitors': competitors,
        'promotions': display_promotions,  # Top 5 promotions based on impact
        'signals': all_signals,
        'threats': threats,
        'trends': trends,
        'insights': report.get('insights', []) if report else [],
        'report': report,
        'analysis': analyses,
        'strategies': strategies,
        'action_plan': action_plan,
        'marketing_campaigns': marketing_campaigns,
        'marketing_content': marketing_campaigns[0]['channels'] if marketing_campaigns else None,
        'summary': {
            'total_competitors': len(competitors),
            'websites_found': len(websites_found),
            'promotions_extracted': len(all_promotions),
            'signals_analyzed': len(all_signals),
            'strategies_generated': len(strategies),
            'high_threats': len([t for t in threats if t['threat_level'] == 'HIGH']),
            'medium_threats': len([t for t in threats if t['threat_level'] == 'MEDIUM']),
            'low_threats': len([t for t in threats if t['threat_level'] == 'LOW'])
        }
    }
    
    return result


if __name__ == "__main__":
    # Test the pipeline
    import json
    
    print("\n" + "="*80)
    print("TESTING SCOUTIQ PIPELINE")
    print("="*80 + "\n")
    
    # Test with a simple query
    result = run_pipeline("restaurant", "Coimbatore")
    
    # Print summary
    print("\n" + "="*80)
    print("RESULTS SUMMARY")
    print("="*80)
    print(json.dumps(result['summary'], indent=2))
