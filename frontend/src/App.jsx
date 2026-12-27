import { useState } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";
import "./App.css";

function App() {
  const [messages, setMessages] = useState([]);

  function handleNewChat() {
    setMessages([]);
  }

  return (
    <div className="app-container">
      <Sidebar onNewChat={handleNewChat} />

      <ChatWindow
        messages={messages}
        setMessages={setMessages}
      />
    </div>
  );
}

export default App;