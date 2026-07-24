import { useEffect, useState } from "react";
import API from "../services/api";

function History() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const response = await API.get("/history");
      setHistory(response.data.history);
    } catch (error) {
      console.log(error);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-lg p-6">
      <h1 className="text-3xl font-bold mb-6">
        📜 Chat History
      </h1>

      {history.length === 0 ? (
        <div className="text-center py-10 text-gray-500">
          <h2 className="text-xl font-semibold">
            No Chat History Found
          </h2>

          <p className="mt-2">
            Start chatting with the AI to see your history here.
          </p>
        </div>
      ) : (
        <div className="space-y-4 max-h-[650px] overflow-y-auto">
          {history.map((chat, index) => (
            <div
              key={index}
              className="border rounded-xl p-5 bg-gray-50 hover:shadow-md transition"
            >
              <p className="mb-3">
                <span className="font-bold text-blue-600">
                  👤 You
                </span>
              </p>

              <div className="bg-white rounded-lg p-3 border">
                {chat[0]}
              </div>

              <p className="mt-4 mb-3">
                <span className="font-bold text-green-600">
                  🤖 AI
                </span>
              </p>

              <div className="bg-white rounded-lg p-3 border">
                {chat[1]}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default History;