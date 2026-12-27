import {
  MessageSquare,
  Plus,
  BookOpen,
  ShieldCheck,
  CircleHelp,
} from "lucide-react";

function Sidebar({ onNewChat }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <div className="brand-icon">F</div>
        <div>
          <h2>FinBase</h2>
          <p>AI Support Assistant</p>
        </div>
      </div>

      <button className="new-chat-btn" onClick={onNewChat}>
        <Plus size={18} />
        New Conversation
      </button>

      <div className="sidebar-section">
        <p className="section-label">WORKSPACE</p>

        <div className="sidebar-item active">
          <MessageSquare size={18} />
          <span>AI Assistant</span>
        </div>

        <div className="sidebar-item">
          <BookOpen size={18} />
          <span>Knowledge Base</span>
        </div>
      </div>

      <div className="sidebar-bottom">
        <div className="sidebar-item">
          <ShieldCheck size={18} />
          <span>Secure Support</span>
        </div>

        <div className="sidebar-item">
          <CircleHelp size={18} />
          <span>Help Center</span>
        </div>

        <div className="user-profile">
          <div className="avatar">U</div>
          <div>
            <h4>Guest User</h4>
            <p>FinBase Customer</p>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default Sidebar;