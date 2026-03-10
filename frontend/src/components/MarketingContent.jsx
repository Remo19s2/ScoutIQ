import React from 'react';

const MarketingContent = ({ content, campaigns }) => {
  if (!content && (!campaigns || campaigns.length === 0)) {
    return null;
  }

  // Handle both single content and multiple campaigns
  const marketingItems = campaigns && campaigns.length > 0 
    ? campaigns 
    : content 
    ? [{ marketing_content: content }] 
    : [];

  if (marketingItems.length === 0) {
    return null;
  }

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">📱</span>
        Ready-to-Use Marketing Content
      </h2>
      
      <div className="space-y-6">
        {marketingItems.map((item, index) => {
          const marketingContent = item.marketing_content || item.channels || content;
          
          return (
            <div key={index} className="border border-gray-200 rounded-lg p-6">
              {item.target_competitor && (
                <div className="mb-4 pb-3 border-b border-gray-200">
                  <h3 className="font-bold text-lg text-gray-800">
                    Campaign targeting: {item.target_competitor}
                  </h3>
                </div>
              )}
              
              <div className="space-y-4">
                {/* Instagram Post */}
                {marketingContent.instagram && (
                  <div className="bg-gradient-to-r from-purple-50 to-pink-50 rounded-lg p-4">
                    <div className="flex items-center mb-3">
                      <span className="text-2xl mr-2">📸</span>
                      <h4 className="font-bold text-gray-800">Instagram Post</h4>
                    </div>
                    <div className="bg-white rounded-lg p-4 shadow-sm">
                      <p className="text-gray-800 leading-relaxed whitespace-pre-wrap">
                        {marketingContent.instagram}
                      </p>
                    </div>
                    <button className="mt-3 text-sm text-purple-600 hover:text-purple-800 font-semibold">
                      📋 Copy to clipboard
                    </button>
                  </div>
                )}

                {/* SMS Campaign */}
                {marketingContent.sms && (
                  <div className="bg-gradient-to-r from-green-50 to-blue-50 rounded-lg p-4">
                    <div className="flex items-center mb-3">
                      <span className="text-2xl mr-2">💬</span>
                      <h4 className="font-bold text-gray-800">SMS Campaign</h4>
                    </div>
                    <div className="bg-white rounded-lg p-4 shadow-sm">
                      <p className="text-gray-800 font-medium">
                        {marketingContent.sms}
                      </p>
                      <p className="text-xs text-gray-500 mt-2">
                        {marketingContent.sms.length} characters
                      </p>
                    </div>
                    <button className="mt-3 text-sm text-green-600 hover:text-green-800 font-semibold">
                      📋 Copy to clipboard
                    </button>
                  </div>
                )}

                {/* Tagline */}
                {(marketingContent.tagline || item.tagline) && (
                  <div className="bg-gradient-to-r from-yellow-50 to-orange-50 rounded-lg p-4">
                    <div className="flex items-center mb-3">
                      <span className="text-2xl mr-2">🎯</span>
                      <h4 className="font-bold text-gray-800">Advertisement Tagline</h4>
                    </div>
                    <div className="bg-white rounded-lg p-4 shadow-sm">
                      <p className="text-xl font-bold text-gray-800 text-center">
                        "{marketingContent.tagline || item.tagline}"
                      </p>
                    </div>
                    <button className="mt-3 text-sm text-orange-600 hover:text-orange-800 font-semibold">
                      📋 Copy to clipboard
                    </button>
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>

      {/* Quick Actions */}
      <div className="mt-6 flex gap-3">
        <button className="btn-secondary">
          📥 Download All Content
        </button>
        <button className="btn-secondary">
          📧 Email to Marketing Team
        </button>
        <button className="btn-secondary">
          📤 Share Report
        </button>
      </div>
    </div>
  );
};

export default MarketingContent;
