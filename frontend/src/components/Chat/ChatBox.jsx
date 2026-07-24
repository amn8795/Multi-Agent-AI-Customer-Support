import { useState } from "react";
import Message from "./Message";
import ChatInput from "./ChatInput";
import API from "../../services/api";

function ChatBox() {
  const [messages, setMessages] = useState([
    {
      text: "Hello Aman! How can I help you?",
      sender: "bot",
    },
  ]);

  const [loading, setLoading] = useState(false);

  const handleSend = async (text) => {
    if (!text.trim()) return;

    const userMessage = {
      text,
      sender: "user",
    };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await API.post("/chat", {
        message: text,
      });

      setMessages((prev) => [
        ...prev,
        {
          text: response.data.reply,
          sender: "bot",
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          text:
            error.response?.data?.reply ||
            error.response?.data?.detail ||
            error.message ||
            "Something went wrong.",
          sender: "bot",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-lg h-[650px] p-5 flex flex-col">
      <h2 className="text-2xl font-bold mb-4">
        💬 AI Customer Support
      </h2>

      <div className="flex-1 border rounded-lg p-4 bg-gray-50 overflow-y-auto scroll-smooth">
        {messages.map((msg, index) => (
          <Message
            key={index}
            text={msg.text}
            sender={msg.sender}
          />
        ))}

        {loading && (
          <Message
            text="🤖 AI is typing..."
            sender="bot"
          />
        )}
      </div>

      <ChatInput onSend={handleSend} />
    </div>
  );
}

export default ChatBox;