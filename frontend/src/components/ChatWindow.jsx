import { useState, useRef, useEffect } from "react";
import { Send, Sparkles } from "lucide-react";
import ChatMessage from "./ChatMessage";
import { sendMessage } from "../services/api";

function ChatWindow({ messages, setMessages }) {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function handleSend() {
    const text = question.trim();

    if (!text || loading) return;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: text },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const data = await sendMessage(text);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources,
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: error.message,
          sources: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function handleKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSend();
    }
  }

  return (
    <main className="chat-window">
      <header className="chat-header">
        <div>
          <h2>AI Customer Support</h2>
          <p><span className="status-dot"></span> Online · FinBase Assistant</p>
        </div>
        <div className="header-badge">
          <Sparkles size={16} />
          Powered by RAG
        </div>
      </header>

      <div className="messages-area">
        {messages.length === 0 ? (
          <div className="welcome-screen">
            <div className="welcome-icon">
              <Sparkles size={30} />
            </div>

            <h1>Welcome to FinBase</h1>

            <p>
              Your intelligent financial support assistant.
              Ask questions about accounts, cards, loans, UPI and more.
            </p>

            <div className="suggestion-list">
              {[
                "What is the minimum balance requirement?",
                "How can I block my lost credit card?",
                "What is the UPI refund timeline?",
              ].map((item) => (
                <button key={item} onClick={() => setQuestion(item)}>
                  {item}
                </button>
              ))}
            </div>
          </div>
        ) : (
          messages.map((message, index) => (
            <ChatMessage key={index} message={message} />
          ))
        )}

        {loading && (
          <div className="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
            <p>FinBase AI is thinking...</p>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      <div className="input-container">
        <div className="input-box">
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask anything about FinBase..."
            rows="1"
          />

          <button
            className="send-btn"
            onClick={handleSend}
            disabled={!question.trim() || loading}
          >
            <Send size={18} />
          </button>
        </div>

        <p className="disclaimer">
          FinBase AI provides answers based on its financial knowledge base.
        </p>
      </div>
    </main>
  );
}

export default ChatWindow;