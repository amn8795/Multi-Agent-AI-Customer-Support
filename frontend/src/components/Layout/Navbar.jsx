function Navbar() {

  const username = localStorage.getItem("username") || "User";

  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("username");
    window.location.href = "/login";
  };

  return (
    <nav className="bg-blue-600 text-white shadow-md">
      <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">

        <h1 className="text-2xl font-bold">
          🤖 Multi-Agent AI Customer Support
        </h1>

        <div className="flex items-center gap-4">

          <span className="font-medium">
            👤 {username}
          </span>

          <button
            onClick={logout}
            className="bg-red-500 hover:bg-red-600 px-4 py-2 rounded-lg transition"
          >
            Logout
          </button>

        </div>

      </div>
    </nav>
  );
}

export default Navbar;