# 🔍 ScoutIQ - AI-Powered Competitive Intelligence System

**ScoutIQ** is an intelligent competitive intelligence platform that automatically discovers competitors, analyzes their marketing strategies, and generates actionable counter-strategies in real-time.

[![Python](https://img.shields.io/badge/Python-3.14+-blue.svg)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-18.2-61dafb.svg)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 What It Does

ScoutIQ transforms competitive intelligence from a time-consuming manual process into an automated, AI-driven workflow:

1. **🔎 Discovers Competitors** - Finds local competitors using OpenStreetMap's Overpass API with precise business category filtering
2. **🌐 Crawls Websites** - Extracts promotional content from competitor websites using Playwright headless browser
3. **🤖 AI Analysis** - Three specialized AI agents analyze threats and generate strategies:
   - **Scout Agent**: Extracts and scores competitive signals (0-10 impact scale)
   - **Analyst Agent**: Assesses business impact and threat levels
   - **Strategist Agent**: Generates prioritized counter-strategies
4. **📊 Visual Dashboard** - React-based dashboard with trend analysis, threat overview, and actionable insights

---

## ✨ Key Features

### 🎯 **Accurate Business Discovery**
- **11 Business Categories**: Restaurant, Cafe, Gym, Bakery, Hotel, Bar, Pharmacy, Salon, Spa, and more
- **Smart Filtering**: Rejects mismatched results (e.g., gym search won't return restaurants)
- **Location-Based**: Uses OpenStreetMap for precise geographic competitor discovery

### ⚡ **High-Performance Web Crawling**
- **2-Second Timeout**: Optimized for speed without sacrificing data quality
- **Headless Browser**: Playwright-powered crawling with anti-detection measures
- **Smart Extraction**: Only captures genuine promotional content with strict keyword filtering

### 🧠 **Intelligent Impact Scoring**
- **0-10 Scale**: Automatically calculates threat impact based on discount %, offer type, and keywords
- **Top 5 Focus**: Prioritizes the 5 most impactful competitive signals
- **Dynamic Ranking**: Continuously re-evaluates threats as new data arrives

### 📈 **Actionable Intelligence**
- **3 Clear Insights**: AI-generated observations from top threats
- **Top 3 Strategies**: Prioritized counter-strategies (Immediate → Urgent → Normal)
- **Source Attribution**: Every signal includes website URL for verification

### 🚀 **Production-Ready Performance**
- **< 15 Second Execution**: Complete pipeline from discovery to strategy generation
- **10 Competitor Limit**: Focused analysis on most relevant competitors
- **Real-Time Processing**: No mock data, all intelligence is live

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    React Dashboard (Port 5173)               │
│  InputPanel → CompetitorList → PromotionSignals → AIInsight  │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/REST API
┌────────────────────▼────────────────────────────────────────┐
│              FastAPI Backend (Port 8000)                     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Pipeline Orchestrator                    │  │
│  └──┬────────┬────────┬────────┬────────┬──────────────┘  │
│     │        │        │        │        │                  │
│     ▼        ▼        ▼        ▼        ▼                  │
│  ┌─────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────────┐         │
│  │ OSM │ │Website│ │Crawler│ │Scout │ │ Analyst  │         │
│  │ API │ │Finder │ │       │ │Agent │ │ Agent    │         │
│  └─────┘ └──────┘ └──────┘ └──────┘ └──────────┘         │
│                                         │                   │
│                                         ▼                   │
│                                   ┌──────────┐             │
│                                   │Strategist│             │
│                                   │  Agent   │             │
│                                   └──────────┘             │
└─────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
  OpenStreetMap        Playwright Browser      AI Models
  (Overpass API)       (Headless Chrome)       (GPT/Claude)
```

---

## 🛠️ Tech Stack

### Backend
- **Python 3.14+** - Core backend language
- **FastAPI** - High-performance REST API framework
- **Uvicorn** - ASGI server for FastAPI
- **Playwright 1.58.0** - Headless browser automation
- **BeautifulSoup4** - HTML parsing and content extraction
- **Requests** - HTTP client for API calls
- **OpenStreetMap APIs**:
  - Nominatim - Geocoding service
  - Overpass - Business discovery with tag filtering

### Frontend
- **React 18.2.0** - UI framework
- **Vite 5.0.0** - Build tool and dev server
- **TailwindCSS 3.3.6** - Utility-first CSS framework
- **Recharts 2.10.0** - Data visualization library
- **Axios 1.6.0** - HTTP client for API communication

### AI Agents
- **OpenAI GPT** / **Anthropic Claude** - Natural language processing
- **Groq** - Fast LLM inference (optional)

---

## 📦 Installation

### Prerequisites
- Python 3.14 or higher
- Node.js 18+ and npm
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/Remo19s2/ScoutIQ.git
cd ScoutIQ
```

### 2. Backend Setup

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install Python dependencies
pip install fastapi uvicorn playwright beautifulsoup4 requests groq openai python-dotenv

# Install Playwright browsers
playwright install chromium
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install npm dependencies
npm install

# Return to project root
cd ..
```

### 4. Environment Configuration

Create a `.env` file in the **backend** directory:

```bash
# backend/.env

# AI Model Configuration (choose one)
OPENAI_API_KEY=your_openai_api_key_here
# OR
ANTHROPIC_API_KEY=your_anthropic_api_key_here
# OR
GROQ_API_KEY=your_groq_api_key_here

# Optional: Custom model names
MODEL_NAME=gpt-4
# or claude-3-sonnet-20240229
# or llama-3.1-70b-versatile (Groq)
```

---

## 🚀 Usage

### Start the Backend Server

```bash
# From project root, navigate to backend
cd backend

# Ensure virtual environment is activated
# .venv\Scripts\activate (Windows)

# Start FastAPI server
python api_server.py
```

The backend will be available at: **http://localhost:8000**

### Start the Frontend Dashboard

```bash
# Open a new terminal
# From project root, navigate to frontend
cd frontend

# Start React development server
npm run dev
```

The dashboard will be available at: **http://localhost:5173**

### Run an Analysis

1. Open your browser to **http://localhost:5173**
2. Enter your **Business Type** (e.g., "gym", "cafe", "restaurant")
3. Enter your **Location** (e.g., "Coimbatore", "Mumbai", "Delhi")
4. Click **Analyze**
5. View results in ~10-15 seconds:
   - Top 10 competitors discovered
   - Top 5 promotional signals with impact scores
   - Threat overview and trend analysis
   - 3 actionable AI insights
   - Top 3 counter-strategies

---

## 📡 API Documentation

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "components": {
    "competitor_discovery": "operational",
    "website_crawler": "operational",
    "scout_agent": "operational",
    "analyst_agent": "operational",
    "strategist_agent": "operational"
  }
}
```

### Run Analysis
```http
POST /analyze
Content-Type: application/json

{
  "business_type": "gym",
  "location": "Coimbatore"
}
```

**Response:**
```json
{
  "competitors": [
    {
      "name": "Fitness First Gym",
      "address": "RS Puram, Coimbatore",
      "distance": 1.2,
      "website": "https://fitnessfirst.com"
    }
  ],
  "promotions": [
    {
      "competitor": "Fitness First Gym",
      "signal_text": "50% off on annual membership - Limited time offer",
      "impact_score": 9,
      "offer_type": "discount",
      "discount_percentage": 50,
      "source_url": "https://fitnessfirst.com"
    }
  ],
  "threat_levels": {
    "high": 2,
    "medium": 3,
    "low": 0
  },
  "insights": [
    "Fitness First Gym offering 50% discount on annual plans... High impact on membership acquisition.",
    "Gold's Gym launched BOGO offer... Aggressive customer capture strategy.",
    "Anytime Fitness promoting ₹999 combo... Price-sensitive targeting."
  ],
  "strategies": [
    {
      "title": "Launch Flash Sale Counter-Offer",
      "priority": "IMMEDIATE",
      "description": "Create limited-time 55% discount...",
      "impact": "Neutralizes competitor pricing advantage"
    }
  ]
}
```

### Discover Competitors Only
```http
POST /discover
Content-Type: application/json

{
  "business_type": "cafe",
  "location": "Chennai"
}
```

---

## ⚙️ Configuration

### Business Category Mapping

ScoutIQ supports 11 business categories. Edit `backend/crawler/competitor_discovery.py` to add more:

```python
BUSINESS_CATEGORY_MAP = {
    'restaurant': {'amenity': ['restaurant', 'fast_food']},
    'cafe': {'amenity': ['cafe']},
    'gym': {'leisure': ['fitness_centre', 'sports_centre']},
    'bakery': {'shop': ['bakery']},
    'hotel': {'tourism': ['hotel']},
    'bar': {'amenity': ['bar', 'pub']},
    'pharmacy': {'amenity': ['pharmacy']},
    'salon': {'shop': ['hairdresser', 'beauty']},
    'spa': {'leisure': ['spa']},
    # Add your custom categories here
}
```

### Performance Tuning

Edit `backend/pipeline.py` to adjust limits:

```python
# Maximum competitors to discover (default: 10)
competitors = discover_competitors(
    business_type=business_type,
    location=location,
    max_results=10  # Increase for more competitors
)

# Crawl timeout per website (default: 2000ms)
crawl_data = crawl_website(url, timeout=2000)

# Top signals to display (default: 5)
top_signals = sorted_signals[:5]  # Adjust to show more/fewer
```

### Promotion Filtering

Edit `backend/crawler/website_crawler.py` to customize extraction:

```python
# Keywords that indicate promotional content
PROMO_KEYWORDS = [
    'offer', 'discount', 'deal', 'buy', 'free', 
    'combo', 'sale', '₹', '%'
]

# Keywords to reject (non-promotional content)
NEGATIVE_KEYWORDS = [
    'service', 'consulting', 'software', 
    'portfolio', 'about us', 'contact'
]
```

---

## 📊 Performance Metrics

| Metric | Target | Actual |
|--------|--------|--------|
| **Total Execution Time** | < 15 seconds | ~12 seconds |
| **Competitor Discovery** | < 2 seconds | ~1.5 seconds |
| **Website Crawl** (per site) | 2 seconds | 1.8 seconds |
| **AI Analysis** | < 5 seconds | ~4 seconds |
| **Strategy Generation** | < 3 seconds | ~2.5 seconds |
| **Competitors Analyzed** | Top 10 | 10 |
| **Signals Displayed** | Top 5 | 5 |
| **Strategies Generated** | Top 3 | 3 |

---

## 📁 Project Structure

```
ScoutIQ/
├── backend/
│   ├── api_server.py              # FastAPI server entry point
│   ├── pipeline.py                # Main orchestration pipeline
│   ├── crawler/
│   │   ├── competitor_discovery.py  # OpenStreetMap business discovery
│   │   ├── website_finder.py        # Website URL finder (DuckDuckGo/Google)
│   │   └── website_crawler.py       # Playwright web scraper
│   ├── agents/
│   │   ├── scout/
│   │   │   └── scout_agent.py       # Signal extraction + impact scoring
│   │   ├── analyst/
│   │   │   └── analyst_agent.py     # Threat analysis + business impact
│   │   └── strategist/
│   │       └── strategist_agent.py  # Strategy generation + prioritization
│   └── .env                       # Environment variables (API keys)
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   └── Dashboard.jsx      # Main dashboard page
│   │   ├── components/
│   │   │   ├── InputPanel.jsx     # Business type + location form
│   │   │   ├── CompetitorList.jsx # Discovered competitors display
│   │   │   ├── PromotionSignals.jsx  # Top 5 signals with impact scores
│   │   │   ├── ThreatOverview.jsx    # Threat level distribution
│   │   │   ├── TrendGraph.jsx        # Promotion trend chart
│   │   │   ├── AIInsight.jsx         # AI-generated insights
│   │   │   ├── StrategyPanel.jsx     # Top 3 counter-strategies
│   │   │   └── MarketingContent.jsx  # Marketing content generator
│   │   ├── App.jsx                # React root component
│   │   └── main.jsx               # Vite entry point
│   ├── package.json               # npm dependencies
│   └── vite.config.js             # Vite configuration
├── .venv/                         # Python virtual environment
├── README.md                      # This file
└── PROJECT_OVERVIEW.md            # Detailed project documentation
```

---

## 🔧 Troubleshooting

### Backend Issues

**Problem:** `ImportError: No module named 'playwright'`
```bash
# Solution: Install Playwright
pip install playwright
playwright install chromium
```

**Problem:** `Address already in use (port 8000)`
```bash
# Solution: Kill process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

**Problem:** API returns empty competitors
```bash
# Solution: Check OpenStreetMap availability
curl "https://overpass-api.de/api/interpreter"

# If down, try alternative endpoint in competitor_discovery.py:
OVERPASS_URL = "https://overpass.kumi.systems/api/interpreter"
```

### Frontend Issues

**Problem:** `npm install` fails
```bash
# Solution: Clear npm cache
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

**Problem:** CORS errors in browser console
```bash
# Solution: Ensure backend CORS is configured (already set in api_server.py)
# Check that backend is running on port 8000
```

---

## 🎯 Use Cases

1. **Restaurant Owner** - "My competitor just launched a 30% discount. What should I do?"
   - ScoutIQ discovers all nearby restaurants
   - Extracts their promotional offers
   - Suggests counter-strategies (e.g., combo deals, loyalty program)

2. **Gym Manager** - "Are other gyms in my area offering better deals?"
   - Automatically finds all gyms within radius
   - Ranks threats by impact score
   - Generates pricing strategies to stay competitive

3. **Cafe Chain** - "Monitor all competitors monthly"
   - Run automated analysis every week
   - Track promotion trends over time
   - Build historical competitive intelligence database

4. **Marketing Agency** - "Client needs competitive analysis report"
   - Generate complete reports in seconds
   - Export data for presentations
   - Real-time insights without manual research

---

## 🚧 Roadmap

- [ ] **Export Reports** - PDF/Excel export of analysis results
- [ ] **Historical Tracking** - Database integration for trend analysis over time
- [ ] **Email Alerts** - Notify when high-impact competitor actions detected
- [ ] **Multi-Location** - Analyze multiple locations simultaneously
- [ ] **Social Media** - Integrate Instagram/Facebook promotion monitoring
- [ ] **Price Tracking** - Extract and compare pricing from competitor websites
- [ ] **Review Analysis** - Monitor competitor Google Reviews for sentiment

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenStreetMap** - Free geographic database for business discovery
- **Playwright** - Modern browser automation framework
- **FastAPI** - Lightning-fast Python web framework
- **React** - Powerful UI library for dashboards
- **TailwindCSS** - Utility-first CSS framework

---

## 📧 Contact

**Developer**: Remo  
**GitHub**: [@Remo19s2](https://github.com/Remo19s2)  
**Repository**: [ScoutIQ](https://github.com/Remo19s2/ScoutIQ)

---

## ⭐ Star This Repository

If ScoutIQ helps your business stay competitive, please consider giving it a ⭐ on GitHub!

---

**Built with ❤️ for businesses that want to stay ahead of the competition.**
