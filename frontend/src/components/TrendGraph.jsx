import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const TrendGraph = ({ trends }) => {
  if (!trends || trends.length === 0) {
    return null;
  }

  // Transform data for recharts
  const chartData = trends.map(trend => ({
    name: trend.competitor,
    promotions: trend.promotions || trend.promotion_count || 0,
  }));

  return (
    <div className="card mb-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center">
        <span className="text-3xl mr-3">📈</span>
        Promotion Activity Trends
      </h2>
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
            <XAxis 
              dataKey="name" 
              tick={{ fill: '#4b5563' }}
              style={{ fontSize: '14px', fontWeight: '600' }}
            />
            <YAxis 
              tick={{ fill: '#4b5563' }}
              style={{ fontSize: '14px' }}
            />
            <Tooltip 
              contentStyle={{
                backgroundColor: '#fff',
                border: '1px solid #e5e7eb',
                borderRadius: '8px',
                boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)'
              }}
            />
            <Legend 
              wrapperStyle={{ paddingTop: '20px' }}
              iconType="square"
            />
            <Bar 
              dataKey="promotions" 
              fill="#3b82f6" 
              name="Active Promotions"
              radius={[8, 8, 0, 0]}
            />
          </BarChart>
        </ResponsiveContainer>
      </div>
      
      {/* Additional Stats */}
      <div className="mt-6 grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="bg-blue-50 p-4 rounded-lg">
          <div className="text-lg font-bold text-blue-600">
            {chartData.reduce((sum, item) => sum + item.promotions, 0)}
          </div>
          <div className="text-sm text-gray-600">Total Promotions</div>
        </div>
        <div className="bg-purple-50 p-4 rounded-lg">
          <div className="text-lg font-bold text-purple-600">
            {chartData.length}
          </div>
          <div className="text-sm text-gray-600">Competitors Tracked</div>
        </div>
        <div className="bg-green-50 p-4 rounded-lg">
          <div className="text-lg font-bold text-green-600">
            {Math.max(...chartData.map(d => d.promotions))}
          </div>
          <div className="text-sm text-gray-600">Max Promotions</div>
        </div>
        <div className="bg-orange-50 p-4 rounded-lg">
          <div className="text-lg font-bold text-orange-600">
            {(chartData.reduce((sum, item) => sum + item.promotions, 0) / chartData.length).toFixed(1)}
          </div>
          <div className="text-sm text-gray-600">Average per Competitor</div>
        </div>
      </div>
    </div>
  );
};

export default TrendGraph;
