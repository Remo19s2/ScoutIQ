"""
ScoutIQ API Server - FastAPI Backend
Provides REST API endpoints for market intelligence analysis
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pipeline import run_pipeline

# Initialize FastAPI app
app = FastAPI(
    title="ScoutIQ API",
    description="AI-Powered Competitive Intelligence API",
    version="1.0.0"
)

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request Models
class MarketRequest(BaseModel):
    business_type: str
    location: str
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "business_type": "restaurant",
                "location": "Coimbatore"
            }
        }
    }


# API Endpoints
@app.get("/")
def read_root():
    """Root endpoint - API status"""
    return {
        "status": "online",
        "service": "ScoutIQ API",
        "version": "1.0.0",
        "endpoints": {
            "analyze": "/analyze",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "ScoutIQ API",
        "components": {
            "competitor_discovery": "operational",
            "website_crawler": "operational",
            "scout_agent": "operational",
            "analyst_agent": "operational",
            "strategist_agent": "operational"
        }
    }


@app.post("/analyze")
def analyze_market(request: MarketRequest):
    """
    Analyze market and generate competitive intelligence.
    
    Args:
        request: MarketRequest with business_type and location
    
    Returns:
        Complete analysis with competitors, promotions, threats, and strategies
    """
    try:
        print(f"\n{'='*80}")
        print(f"API REQUEST RECEIVED")
        print(f"{'='*80}")
        print(f"Business Type: {request.business_type}")
        print(f"Location: {request.location}")
        print(f"{'='*80}\n")
        
        # Run the complete pipeline
        result = run_pipeline(
            business_type=request.business_type,
            location=request.location
        )
        
        print(f"\n{'='*80}")
        print(f"API RESPONSE READY")
        print(f"{'='*80}")
        print(f"Competitors: {result['summary']['total_competitors']}")
        print(f"Promotions: {result['summary']['promotions_extracted']}")
        print(f"Strategies: {result['summary']['strategies_generated']}")
        print(f"{'='*80}\n")
        
        return result
        
    except Exception as e:
        print(f"\n❌ API ERROR: {e}\n")
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.post("/discover")
def discover_competitors_only(request: MarketRequest):
    """
    Discover competitors only (without full analysis).
    
    Args:
        request: MarketRequest with business_type and location
    
    Returns:
        List of discovered competitors
    """
    try:
        from crawler.competitor_discovery import discover_competitors
        
        competitors = discover_competitors(
            request.business_type,
            request.location,
            radius=5000
        )
        
        return {
            "competitors": [
                {
                    "name": comp['name'],
                    "address": comp.get('address', 'N/A'),
                    "latitude": comp.get('lat'),
                    "longitude": comp.get('lon')
                }
                for comp in competitors
            ],
            "total": len(competitors)
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Discovery failed: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    
    print("\n" + "="*80)
    print("🚀 STARTING SCOUTIQ API SERVER")
    print("="*80)
    print("Server: http://localhost:8000")
    print("Docs: http://localhost:8000/docs")
    print("Health: http://localhost:8000/health")
    print("="*80 + "\n")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
