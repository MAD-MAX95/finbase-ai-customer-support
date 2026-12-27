import { Bot, User } from "lucide-react";
import SourceCard from "./SourceCard";

function ChatMessage({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`message-row ${isUser ? "user-row" : "bot-row"}`}>
      <div className={`message-avatar ${isUser ? "user-avatar" : "bot-avatar"}`}>
        {isUser ? <User size={18} /> : <Bot size={18} />}
      </div>

      <div className="message-content">
        <div className="message-name">
          {isUser ? "You" : "FinBase AI"}
        </div>

        <div className="message-bubble">
          {message.content}
        </div>

        {!isUser && message.sources?.length > 0 && (
          <div className="sources-container">
            <h4>Sources</h4>

            {message.sources.map((source, index) => (
              <SourceCard key={index} source={source} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default ChatMessage;