import React from 'react';

const StrategyPanel = ({ strategies, actionPlan }) => {
  if ((!strategies || strategies.length === 0) && !actionPlan) {
    return null;
  }

  // Extract strategies from different data structures
  const getStrategies = () => {
    if (Array.isArray(strategies)) {
      return strategies;
    }
    if (actionPlan && actionPlan.immediate_actions) {
      return actionPlan.immediate_actions;
    }
    if (typeof strategies === 'string') {
      return [{ strategy: strategies }];
    }
    return [];
  };

  const strategyList = getStrategies();

  if (strategyList.length === 0) {
    return null;
  }

  const getPriorityIcon = (priority) => {
    switch (priority) {
      case 'IMMEDIATE':
        return '🔥';
      case 'URGENT':
        return '⚡';
      case 'NORMAL':
        return '📅';
      default:
        return '✓';
    }
  };

  const getPriorityBadge = (priority) => {
    switch (priority) {
      case 'IMMEDIATE':
        return 'bg-red-100 text-red-800';
      case 'URGENT':
        return 'bg-orange-100 text-orange-800';
      case 'NORMAL':
        return 'bg-blue-100 text-blue-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">🎯</span>
        Recommended Strategies
        <span className="ml-3 text-sm font-normal text-gray-600">({strategyList.length} actions)</span>
      </h2>
      
      <div className="space-y-4">
        {strategyList.map((strategy, index) => (
          <div
            key={index}
            className="border border-gray-200 rounded-lg p-5 hover:border-blue-400 hover:shadow-md transition-all duration-200"
          >
            <div className="flex items-start justify-between mb-3">
              <div className="flex items-center">
                <span className="text-2xl mr-3">
                  {getPriorityIcon(strategy.action_priority || strategy.priority)}
                </span>
                <div>
                  {strategy.competitor && (
                    <h3 className="font-bold text-lg text-gray-800">
                      Counter {strategy.competitor}
                    </h3>
                  )}
                  {strategy.action_priority && (
                    <span className={`inline-block px-3 py-1 rounded-full text-xs font-bold mt-1 ${getPriorityBadge(strategy.action_priority)}`}>
                      {strategy.action_priority}
                    </span>
                  )}
                </div>
              </div>
              {strategy.estimated_timeline && (
                <span className="text-sm text-gray-600 font-semibold">
                  ⏱️ {strategy.estimated_timeline}
                </span>
              )}
            </div>
            
            <p className="text-gray-700 leading-relaxed mb-3">
              {strategy.recommended_strategy || strategy.strategy || strategy}
            </p>
            
            {strategy.marketing_ready && (
              <div className="flex items-center text-sm text-green-600 font-semibold">
                <span className="mr-2">✅</span>
                Marketing content ready
              </div>
            )}
          </div>
        ))}
      </div>

      {/* Action Plan Summary */}
      {actionPlan && actionPlan.summary && (
        <div className="mt-6 p-4 bg-blue-50 rounded-lg border border-blue-200">
          <h3 className="font-bold text-blue-900 mb-3">📋 Action Plan Summary</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-sm">
            <div>
              <div className="text-blue-600">Total Strategies</div>
              <div className="text-2xl font-bold text-blue-900">{actionPlan.summary.total_strategies}</div>
            </div>
            <div>
              <div className="text-red-600">Immediate</div>
              <div className="text-2xl font-bold text-red-700">{actionPlan.summary.immediate_actions}</div>
            </div>
            <div>
              <div className="text-orange-600">Urgent</div>
              <div className="text-2xl font-bold text-orange-700">{actionPlan.summary.urgent_actions}</div>
            </div>
            <div>
              <div className="text-green-600">Campaigns Ready</div>
              <div className="text-2xl font-bold text-green-700">{actionPlan.marketing_campaigns?.length || 0}</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default StrategyPanel;
