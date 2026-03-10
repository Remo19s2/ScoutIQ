# ScoutIQ Frontend Dashboard

Modern SaaS-style React dashboard for competitive intelligence and market analysis.

## 🚀 Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **TailwindCSS** - Utility-first CSS framework
- **Recharts** - Data visualization
- **Axios** - HTTP client

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── InputPanel.jsx          # Market analysis input form
│   │   ├── CompetitorList.jsx      # Discovered competitors display
│   │   ├── PromotionSignals.jsx    # Extracted promotion signals
│   │   ├── ThreatOverview.jsx      # Threat level assessment
│   │   ├── TrendGraph.jsx          # Promotion activity chart
│   │   ├── AIInsight.jsx           # AI-powered insights
│   │   ├── StrategyPanel.jsx       # Recommended strategies
│   │   └── MarketingContent.jsx    # Marketing content generator
│   ├── pages/
│   │   └── Dashboard.jsx           # Main dashboard page
│   ├── App.jsx                     # Root component
│   ├── main.jsx                    # Entry point
│   └── index.css                   # Global styles
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## 🎨 Dashboard Features

### 1. Input Panel
- Business type and location input
- One-click market analysis
- Loading states and animations

### 2. Competitor List
- Automatically discovered competitors
- Website links
- Clean card-based layout

### 3. Promotion Signals
- Extracted competitor promotions
- Offer type badges (BOGO, Discount, Combo)
- Price and discount information
- Source links

### 4. Threat Overview
- Color-coded threat levels (HIGH/MEDIUM/LOW)
- Impact scores
- Visual threat distribution
- Summary statistics

### 5. Trend Graph
- Bar chart showing promotion frequency
- Interactive tooltips
- Activity metrics
- Competitor comparison

### 6. AI Insights
- Competitive intelligence analysis
- Key findings summary
- Most aggressive competitor identification
- Actionable recommendations

### 7. Strategy Panel
- Prioritized action items
- Timeline estimates
- Counter-promotion strategies
- Marketing readiness status

### 8. Marketing Content
- Instagram posts with emojis and hashtags
- SMS campaign messages
- Advertisement taglines
- Multi-channel content ready

## 🚀 Getting Started

### Install Dependencies

```bash
cd frontend
npm install
```

### Run Development Server

```bash
npm run dev
```

Dashboard will be available at: **http://localhost:5173**

### Build for Production

```bash
npm run build
```

## 🎯 Usage

1. **Enter Business Details**
   - Business type (e.g., "restaurant", "pizza shop")
   - Location (e.g., "Coimbatore", "Chennai")

2. **Click "Analyze Market"**
   - System will discover competitors
   - Extract promotional signals
   - Calculate threat levels
   - Generate strategies

3. **Review Results**
   - Competitor overview
   - Threat assessment
   - Activity trends
   - AI insights
   - Ready-to-use marketing content

## 🌈 Design System

### Colors

- **Primary Blue**: `#3b82f6` - Actions and highlights
- **Danger Red**: `#ef4444` - HIGH threats
- **Warning Orange**: `#f59e0b` - MEDIUM threats
- **Success Green**: `#10b981` - LOW threats

### Components

- **Cards**: White background with hover effects
- **Badges**: Rounded, color-coded status indicators
- **Buttons**: Primary (blue) and secondary (gray) variants
- **Gradients**: Used for special sections (insights, marketing)

## 🔌 API Integration

The dashboard is designed to connect to the backend API:

```javascript
// Example API call (in Dashboard.jsx)
const response = await axios.post('/api/analyze', {
  business_type: businessType,
  location: location
});
```

**Backend Endpoint**: `POST /api/analyze`

**Request:**
```json
{
  "business_type": "restaurant",
  "location": "Coimbatore"
}
```

**Response:**
```json
{
  "competitors": [...],
  "promotions": [...],
  "threats": [...],
  "trends": [...],
  "insights": [...],
  "strategies": [...],
  "marketing_content": {...}
}
```

## 📊 Mock Data

The dashboard includes comprehensive mock data for demonstration:

- 3 competitors (Dominos, Pizza Hut, Subway)
- 4 promotion signals
- Threat assessments with impact scores
- Activity trends
- AI insights
- Marketing content for multiple channels

## 🎨 Customization

### Update Colors

Edit `tailwind.config.js`:

```javascript
theme: {
  extend: {
    colors: {
      primary: '#your-color',
      danger: '#your-color',
      // ...
    }
  }
}
```

### Add New Components

1. Create component in `src/components/`
2. Import in `Dashboard.jsx`
3. Add to layout with proper grid/spacing

### Modify Layout

Dashboard uses responsive Tailwind grid:
- Mobile: Single column
- Tablet: 2 columns
- Desktop: 2-4 columns

## 📱 Responsive Design

- **Mobile**: Optimized single-column layout
- **Tablet**: Two-column grid for cards
- **Desktop**: Multi-column dashboard view
- **Touch-friendly**: Large clickable areas

## 🎯 Demo Script

When presenting:

> "ScoutIQ automatically discovers competitors, analyzes their promotions, evaluates threat levels, and generates marketing strategies."

## 🚀 Next Steps

- [ ] Connect to live backend API
- [ ] Add user authentication
- [ ] Implement real-time updates
- [ ] Add export functionality (PDF reports)
- [ ] Email campaign integration
- [ ] Historical trend analysis
- [ ] Multi-location support

## 📝 Notes

- Currently uses mock data for demonstration
- API integration ready (just uncomment in Dashboard.jsx)
- All components are modular and reusable
- Fully responsive with mobile-first design
- Production-ready build system

## 🤝 Contributing

To add new features:

1. Create component in `src/components/`
2. Update Dashboard.jsx to include it
3. Test responsiveness
4. Update this README

---

**Built with ❤️ for ScoutIQ Market Intelligence**
