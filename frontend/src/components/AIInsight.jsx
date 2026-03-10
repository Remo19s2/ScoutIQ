import React from 'react';

const AIInsight = ({ insights, report }) => {
  if (!insights && !report) {
    return null;
  }

  // Extract insights from different data structures
  const getInsights = () => {
    if (Array.isArray(insights)) {
      return insights;
    }
    if (report && report.priority_alerts) {
      return report.priority_alerts.slice(0, 5).map(alert => alert.insight);
    }
    if (typeof insights === 'string') {
      return [insights];
    }
    return [];
  };

  const insightList = getInsights();

  if (insightList.length === 0) {
    return null;
  }

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">🤖</span>
        AI Insights & Analysis
      </h2>
      <div className="space-y-4">
        {insightList.map((insight, index) => (
          <div
            key={index}
            className="bg-gradient-to-r from-purple-50 to-blue-50 border-l-4 border-purple-500 rounded-lg p-4"
          >
            <div className="flex items-start">
              <div className="flex-shrink-0">
                <span className="text-2xl">💡</span>
              </div>
              <div className="ml-4 flex-1">
                <p className="text-gray-800 leading-relaxed">{insight}</p>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Key Findings Summary */}
      {report && report.summary && (
        <div className="mt-6 p-4 bg-gray-50 rounded-lg">
          <h3 className="font-bold text-gray-800 mb-3">Key Findings</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-sm">
            <div>
              <span className="text-gray-600">Total Signals:</span>
              <span className="ml-2 font-bold text-gray-800">{report.summary.total_signals}</span>
            </div>
            <div>
              <span className="text-gray-600">High Threats:</span>
              <span className="ml-2 font-bold text-red-600">{report.summary.high_threats}</span>
            </div>
            <div>
              <span className="text-gray-600">Avg Impact:</span>
              <span className="ml-2 font-bold text-blue-600">{report.summary.average_impact_score}/10</span>
            </div>
            <div>
              <span className="text-gray-600">Competitors:</span>
              <span className="ml-2 font-bold text-purple-600">{report.summary.competitors_analyzed}</span>
            </div>
          </div>
        </div>
      )}

      {/* Most Aggressive Competitor */}
      {report && report.most_aggressive_competitor && report.most_aggressive_competitor.name && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
          <h3 className="font-bold text-red-800 mb-2">🎯 Most Aggressive Competitor</h3>
          <p className="text-gray-800">
            <span className="font-bold">{report.most_aggressive_competitor.name}</span>
            <span className="ml-2 text-sm text-gray-600">
              (Avg Impact: {report.most_aggressive_competitor.avg_impact_score}/10)
            </span>
          </p>
        </div>
      )}
    </div>
  );
};

export default AIInsight;
