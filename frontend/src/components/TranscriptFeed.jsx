import { useEffect, useRef } from "react";

function TranscriptFeed({ transcripts, isProcessing }) {
  const feedRef = useRef(null);

  useEffect(() => {
    if (feedRef.current) {
      feedRef.current.scrollTop = feedRef.current.scrollHeight;
    }
  }, [transcripts, isProcessing]);

  const getSpeakerName = (type) => {
    if (type === "user") return "YOU";
    return "A.S.T.R.A";
  };

  return (
    <>
      <div className="transcript-header">
        <div>
          <p className="eyebrow">LIVE TRANSCRIPTS</p>
          <h2>Conversation Feed</h2>
        </div>

        <span>{transcripts.length} messages</span>
      </div>

      <div className="transcript-feed" ref={feedRef}>
        {transcripts.map((item, index) => (
          <div key={index} className={`transcript-line ${item.type}`}>
            <span>{getSpeakerName(item.type)}</span>
            <p>{item.text}</p>
          </div>
        ))}

        {isProcessing && (
          <div className="transcript-line astra thinking-line">
            <span>A.S.T.R.A</span>
            <p>
              <span className="thinking-dot"></span>
              <span className="thinking-dot"></span>
              <span className="thinking-dot"></span>
              Processing your command
            </p>
          </div>
        )}
      </div>
    </>
  );
}

export default TranscriptFeed;