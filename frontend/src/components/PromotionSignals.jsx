import React from 'react';

const PromotionSignals = ({ promotions }) => {
  if (!promotions || promotions.length === 0) {
    return null;
  }

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">📢</span>
        Promotion Signals Detected
        <span className="ml-3 text-sm font-normal text-gray-600">({promotions.length} active)</span>
      </h2>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {promotions.map((promo, index) => (
          <div
            key={index}
            className="border-l-4 border-blue-500 bg-blue-50 rounded-lg p-4 hover:bg-blue-100 transition-colors duration-200"
          >
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center mb-2">
                  <span className="font-semibold text-gray-800">{promo.competitor}</span>
                  {promo.offer_type && (
                    <span className="ml-2 px-2 py-1 bg-blue-200 text-blue-800 text-xs rounded uppercase font-bold">
                      {promo.offer_type}
                    </span>
                  )}
                </div>
                <p className="text-gray-700 mb-2">{promo.text || promo.raw_text}</p>
                {promo.price && (
                  <div className="text-sm text-gray-600">
                    <span className="font-semibold">Price:</span> ₹{promo.price}
                  </div>
                )}
                {promo.discount_percentage && (
                  <div className="text-sm text-green-600 font-semibold">
                    {promo.discount_percentage}% OFF
                  </div>
                )}
              </div>
              {promo.source && (
                <a
                  href={promo.source}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="ml-3 text-blue-600 hover:text-blue-800 text-sm font-semibold"
                >
                  View Source →
                </a>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default PromotionSignals;
