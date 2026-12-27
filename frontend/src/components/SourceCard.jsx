import { FileText, ChevronDown, ChevronUp } from "lucide-react";
import { useState } from "react";

function SourceCard({ source }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div className="source-card">
      <div
        className="source-header"
        onClick={() => setExpanded(!expanded)}
      >
        <div className="source-icon">
          <FileText size={17} />
        </div>

        <div className="source-info">
          <h4>{source.document}</h4>
          <p>
            {source.section} · Page {source.page}
          </p>
        </div>

        {expanded ? <ChevronUp size={17} /> : <ChevronDown size={17} />}
      </div>

      {expanded && (
        <div className="source-content">
          <p>{source.content}</p>
          <span>
            Relevance: {(source.relevance_score * 100).toFixed(1)}%
          </span>
        </div>
      )}
    </div>
  );
}

export default SourceCard;