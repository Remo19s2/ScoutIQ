import React from 'react';

const ThreatOverview = ({ threats }) => {
  if (!threats || threats.length === 0) {
    return null;
  }

  const getThreatBadgeClass = (level) => {
    switch (level.toUpperCase()) {
      case 'HIGH':
        return 'badge-high';
      case 'MEDIUM':
        return 'badge-medium';
      case 'LOW':
        return 'badge-low';
      default:
        return 'bg-gray-100 text-gray-800 px-3 py-1 rounded-full text-sm font-semibold';
    }
  };

  const getThreatIcon = (level) => {
    switch (level.toUpperCase()) {
      case 'HIGH':
        return '🔴';
      case 'MEDIUM':
        return '🟡';
      case 'LOW':
        return '🟢';
      default:
        return '⚪';
    }
  };

  const sortedThreats = [...threats].sort((a, b) => {
    const order = { HIGH: 0, MEDIUM: 1, LOW: 2 };
    return order[a.level || a.threat_level] - order[b.level || b.threat_level];
  });

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">⚠️</span>
        Threat Assessment
      </h2>
      <div className="space-y-3">
        {sortedThreats.map((threat, index) => (
          <div
            key={index}
            className="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors duration-200"
          >
            <div className="flex items-center space-x-4 flex-1">
              <span className="text-2xl">{getThreatIcon(threat.level || threat.threat_level)}</span>
              <div className="flex-1">
                <h3 className="font-bold text-lg text-gray-800">
                  {threat.competitor}
                </h3>
                {threat.impact_score && (
                  <p className="text-sm text-gray-600">
                    Impact Score: <span className="font-semibold">{threat.impact_score}/10</span>
                  </p>
                )}
              </div>
            </div>
            <span className={getThreatBadgeClass(threat.level || threat.threat_level)}>
              {(threat.level || threat.threat_level).toUpperCase()}
            </span>
          </div>
        ))}
      </div>
      
      {/* Summary Stats */}
      <div className="mt-6 grid grid-cols-3 gap-4">
        <div className="text-center p-4 bg-red-50 rounded-lg">
          <div className="text-2xl font-bold text-red-600">
            {sortedThreats.filter(t => (t.level || t.threat_level) === 'HIGH').length}
          </div>
          <div className="text-sm text-gray-600 font-semibold">High Threats</div>
        </div>
        <div className="text-center p-4 bg-orange-50 rounded-lg">
          <div className="text-2xl font-bold text-orange-600">
            {sortedThreats.filter(t => (t.level || t.threat_level) === 'MEDIUM').length}
          </div>
          <div className="text-sm text-gray-600 font-semibold">Medium Threats</div>
        </div>
        <div className="text-center p-4 bg-green-50 rounded-lg">
          <div className="text-2xl font-bold text-green-600">
            {sortedThreats.filter(t => (t.level || t.threat_level) === 'LOW').length}
          </div>
          <div className="text-sm text-gray-600 font-semibold">Low Threats</div>
        </div>
      </div>
    </div>
  );
};

export default ThreatOverview;
