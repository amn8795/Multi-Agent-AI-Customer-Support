import { useState } from "react";

import Navbar from "../components/Layout/Navbar";
import Sidebar from "../components/Layout/Sidebar";

import ChatBox from "../components/Chat/ChatBox";
import History from "./History";
import Dashboard from "./Dashboard";

function Home() {
  const [page, setPage] = useState("chat");

  return (
    <>
      <Navbar />

      <div className="flex">
        <Sidebar setPage={setPage} />

        <div className="flex-1 p-6 bg-gray-100 min-h-screen">
          
          {page === "dashboard" && <Dashboard />}

          {page === "chat" && <ChatBox />}

          {page === "history" && <History />}

          {page === "settings" && (
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h1 className="text-3xl font-bold mb-4">
                ⚙️ Settings
              </h1>

              <p className="text-gray-600">
                Settings page is under development...
              </p>
            </div>
          )}

        </div>
      </div>
    </>
  );
}

export default Home;