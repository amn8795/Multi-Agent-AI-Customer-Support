function Sidebar({ setPage }) {
  const menuItems = [
    {
      name: "Dashboard",
      icon: "🏠",
      page: "dashboard",
    },
    {
      name: "Chat",
      icon: "💬",
      page: "chat",
    },
    {
      name: "History",
      icon: "📜",
      page: "history",
    },
    {
      name: "Settings",
      icon: "⚙️",
      page: "settings",
    },
  ];

  return (
    <div className="w-64 min-h-screen bg-gray-900 text-white shadow-xl">
      <div className="p-6 border-b border-gray-700">
        <h2 className="text-2xl font-bold">
          📂 Menu
        </h2>
      </div>

      <div className="p-4">
        {menuItems.map((item, index) => (
          <button
            key={index}
            onClick={() => setPage(item.page)}
            className="w-full flex items-center gap-3 p-3 rounded-lg hover:bg-blue-600 transition duration-200 mb-3 text-left"
          >
            <span className="text-xl">{item.icon}</span>

            <span className="font-medium">
              {item.name}
            </span>
          </button>
        ))}
      </div>
    </div>
  );
}

export default Sidebar;