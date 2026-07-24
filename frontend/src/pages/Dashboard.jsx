import { useEffect, useState } from "react";
import API from "../services/api";

import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

function Dashboard() {
  const [stats, setStats] = useState({
    total_chats: 0,
    total_replies: 0,
    billing: 0,
    technical: 0,
    faq: 0,
  });

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      const response = await API.get("/dashboard");
      setStats(response.data);
    } catch (error) {
      console.log(error);
    }
  };

  const cards = [
    {
      title: "💬 Total Chats",
      value: stats.total_chats,
      color: "text-blue-600",
    },
    {
      title: "🤖 AI Replies",
      value: stats.total_replies,
      color: "text-green-600",
    },
    {
      title: "💳 Billing",
      value: stats.billing,
      color: "text-yellow-600",
    },
    {
      title: "🛠 Technical",
      value: stats.technical,
      color: "text-red-600",
    },
    {
      title: "❓ FAQ",
      value: stats.faq,
      color: "text-purple-600",
    },
  ];

  const chartData = [
    { name: "Billing", value: stats.billing },
    { name: "Technical", value: stats.technical },
    { name: "FAQ", value: stats.faq },
  ];

  const COLORS = ["#facc15", "#ef4444", "#8b5cf6"];

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">
        📊 Analytics Dashboard
      </h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {cards.map((card, index) => (
          <div
            key={index}
            className="bg-white rounded-xl shadow-lg p-6"
          >
            <h2 className="font-semibold text-lg">
              {card.title}
            </h2>

            <p className={`text-4xl font-bold mt-4 ${card.color}`}>
              {card.value}
            </p>
          </div>
        ))}
      </div>

      <div className="bg-white rounded-xl shadow-lg p-6">
        <h2 className="text-2xl font-bold mb-5">
          📈 Query Distribution
        </h2>

        <ResponsiveContainer width="100%" height={350}>
          <PieChart>
            <Pie
              data={chartData}
              dataKey="value"
              outerRadius={120}
              label
            >
              {chartData.map((entry, index) => (
                <Cell
                  key={index}
                  fill={COLORS[index]}
                />
              ))}
            </Pie>

            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default Dashboard;