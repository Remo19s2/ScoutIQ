import React, { useState } from 'react';
import axios from 'axios';
import InputPanel from '../components/InputPanel';
import CompetitorList from '../components/CompetitorList';
import PromotionSignals from '../components/PromotionSignals';
import ThreatOverview from '../components/ThreatOverview';
import TrendGraph from '../components/TrendGraph';
import AIInsight from '../components/AIInsight';
import StrategyPanel from '../components/StrategyPanel';
import MarketingContent from '../components/MarketingContent';

const Dashboard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [loadingMessage, setLoadingMessage] = useState('');
  const [showResults, setShowResults] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalyze = async ({ businessType, location }) => {
    setLoading(true);
    setShowResults(false);
    setError(null);
    setData(null);

    const updateProgress = (message) => {
      setLoadingMessage(message);
      console.log(`[Progress] ${message}`);
    };

    try {
      updateProgress('🔍 Discovering competitors in your area...');
      
      // Call real backend API
      const response = await axios.post('http://localhost:8000/analyze', {
        business_type: businessType,
        location: location
      });

      updateProgress('✅ Analysis complete!');
      
      // Set the real data from API
      setData(response.data);
      setShowResults(true);
      
      console.log('✅ Successfully received data from API:', {
        competitors: response.data.summary.total_competitors,
        promotions: response.data.summary.promotions_extracted,
        strategies: response.data.summary.strategies_generated
      });
      
    } catch (error) {
      console.error('❌ Analysis failed:', error);
      setError(
        error.response?.data?.detail || 
        error.message || 
        'Failed to connect to backend server. Make sure the API is running on port 8000.'
      );
      setShowResults(false);
    } finally {
      setLoading(false);
      setLoadingMessage('');
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-gradient-to-r from-blue-600 to-blue-800 shadow-lg">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl md:text-4xl font-bold text-white flex items-center">
                <span className="text-4xl mr-3">🔍</span>
                ScoutIQ
              </h1>
              <p className="text-blue-100 mt-1 text-sm md:text-base">
                AI-Powered Market Intelligence Dashboard
              </p>
            </div>
            <div className="hidden md:flex items-center space-x-4">
              <div className="text-white text-right">
                <div className="text-sm text-blue-200">Status</div>
                <div className="font-semibold flex items-center">
                  <span className="w-2 h-2 bg-green-400 rounded-full mr-2 animate-pulse"></span>
                  Live
                </div>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Input Panel */}
        <InputPanel onAnalyze={handleAnalyze} loading={loading} />

        {/* Results Section */}
        {showResults && data && (
          <div className="space-y-6">
            {/* Competitor List */}
            {data.competitors && data.competitors.length > 0 && (
              <CompetitorList competitors={data.competitors} />
            )}

            {/* Two Column Layout */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Promotion Signals */}
              {data.promotions && data.promotions.length > 0 && (
                <PromotionSignals promotions={data.promotions} />
              )}

              {/* Threat Overview */}
              {data.threats && data.threats.length > 0 && (
                <ThreatOverview threats={data.threats} />
              )}
            </div>

            {/* Trend Graph - Full Width */}
            {data.trends && data.trends.length > 0 && (
              <TrendGraph trends={data.trends} />
            )}

            {/* AI Insights */}
            {data.insights && data.report && (
              <AIInsight insights={data.insights} report={data.report} />
            )}

            {/* Strategy Panel */}
            {data.strategies && data.action_plan && (
              <StrategyPanel 
                strategies={data.strategies} 
                actionPlan={data.action_plan} 
              />
            )}

            {/* Marketing Content */}
            {data.marketing_content && (
              <MarketingContent 
                content={data.marketing_content}
                campaigns={data.action_plan?.marketing_campaigns}
              />
            )}

            {/* No Results Message */}
            {(!data.competitors || data.competitors.length === 0) && (
              <div className="card text-center py-12 bg-yellow-50 border-2 border-yellow-300">
                <span className="text-6xl mb-4 block">🔍</span>
                <h3 className="text-xl font-bold text-yellow-800 mb-2">No Competitors Found</h3>
                <p className="text-yellow-700">
                  We couldn't find any competitors in this area. Try expanding your search radius or checking the location.
                </p>
              </div>
            )}
          </div>
        )}

        {/* Loading State */}
        {loading && (
          <div className="card text-center py-12">
            <div className="inline-block animate-spin rounded-full h-16 w-16 border-b-4 border-blue-600 mb-4"></div>
            <h3 className="text-xl font-bold text-gray-800 mb-2">
              {loadingMessage || 'Analyzing Market...'}
            </h3>
            <p className="text-gray-600">
              This may take 30-60 seconds while we discover competitors, crawl websites, and generate intelligence
            </p>
          </div>
        )}

        {/* Error State */}
        {error && !loading && (
          <div className="card text-center py-12 border-2 border-red-300 bg-red-50">
            <span className="text-6xl mb-4 block">⚠️</span>
            <h3 className="text-xl font-bold text-red-800 mb-2">Analysis Failed</h3>
            <p className="text-red-600 mb-4">{error}</p>
            <button 
              onClick={() => setError(null)}
              className="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors"
            >
              Dismiss
            </button>
          </div>
        )}

        {/* Empty State */}
        {!showResults && !loading && !error && (
          <div className="card text-center py-12">
            <span className="text-6xl mb-4 block">📊</span>
            <h3 className="text-xl font-bold text-gray-800 mb-2">Ready to Analyze</h3>
            <p className="text-gray-600">
              Enter your business type and location above to start competitive intelligence analysis
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="container mx-auto px-4 py-6">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <p className="text-gray-600 text-sm mb-2 md:mb-0">
              © 2026 ScoutIQ. Powered by AI-driven competitive intelligence.
            </p>
            <div className="flex items-center space-x-4 text-sm text-gray-600">
              <span className="flex items-center">
                <span className="w-2 h-2 bg-green-500 rounded-full mr-2"></span>
                All systems operational
              </span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Dashboard;
