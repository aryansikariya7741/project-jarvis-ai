import { useState } from "react";
import "./App.css";
import { sendMessageToJarvis } from "./services/jarvisApi";

function App() {
  const [transcripts, setTranscripts] = useState([
    {
      type: "jarvis",
      text: "Systems online. Awaiting your command.",
    },
  ]);

  const [command, setCommand] = useState("");
  const [status, setStatus] = useState("STANDBY");
  const [isListening, setIsListening] = useState(false);

  const handleSendCommand = async () => {
    if (!command.trim()) return;

    const userCommand = command.trim();

    setTranscripts((prev) => [
      ...prev,
      {
        type: "user",
        text: userCommand,
      },
    ]);

    setCommand("");
    setStatus("PROCESSING");
    setIsListening(false);

    const response = await sendMessageToJarvis(userCommand);

    setTranscripts((prev) => [
      ...prev,
      {
        type: "jarvis",
        text: response.reply,
      },
    ]);

    setStatus("STANDBY");
  };

  const handleMicClick = () => {
    setIsListening((prev) => !prev);
    setStatus((prev) => (prev === "LISTENING" ? "STANDBY" : "LISTENING"));
  };

  return (
    <div className="jarvis-app">
      <div className="background-grid"></div>
      <div className="glow glow-one"></div>
      <div className="glow glow-two"></div>

      <header className="top-bar">
        <div>
          <p className="eyebrow">PROJECT JARVIS AI</p>
          <h1>J.A.R.V.I.S</h1>
        </div>

        <div className={`system-status ${status.toLowerCase()}`}>
          <span></span>
          {status}
        </div>
      </header>

      <main className="main-console">
        <section className="left-panel">
          <div className="panel-card">
            <h3>System Modules</h3>

            <div className="module-list">
              <div className="module-item active">
                <span>Voice Interface</span>
                <small>Ready</small>
              </div>

              <div className="module-item active">
                <span>Backend Link</span>
                <small>Active</small>
              </div>

              <div className="module-item">
                <span>AI Brain</span>
                <small>Pending</small>
              </div>

              <div className="module-item">
                <span>Action Router</span>
                <small>Pending</small>
              </div>

              <div className="module-item">
                <span>Memory Core</span>
                <small>Pending</small>
              </div>
            </div>
          </div>

          <div className="panel-card small-card">
            <h3>Current Phase</h3>
            <p>Phase 4: Frontend and Backend Connection</p>
          </div>
        </section>

        <section className="center-stage">
          <div className={`jarvis-core ${isListening ? "listening" : ""}`}>
            <div className="ring ring-1"></div>
            <div className="ring ring-2"></div>
            <div className="ring ring-3"></div>
            <div className="ring ring-4"></div>

            <div className="core-center">
              <div className="core-orb">
                <span></span>
              </div>
            </div>
          </div>

          <div className="core-info">
            <p>Neural voice interface initialized</p>
            <h2>
              {status === "LISTENING"
                ? "Listening..."
                : status === "PROCESSING"
                ? "Processing command..."
                : "Awaiting command"}
            </h2>
          </div>

          <div className="voice-controls">
            <button
              className={`mic-button ${isListening ? "active" : ""}`}
              onClick={handleMicClick}
            >
              {isListening ? "Stop Listening" : "Start Listening"}
            </button>
          </div>
        </section>

        <section className="right-panel">
          <div className="panel-card">
            <h3>Planned Abilities</h3>

            <ul className="ability-list">
              <li>Voice commands</li>
              <li>AI conversation</li>
              <li>Internet search</li>
              <li>Local laptop control</li>
              <li>Memory and context</li>
              <li>Safety confirmation</li>
            </ul>
          </div>

          <div className="panel-card small-card">
            <h3>Assistant Mode</h3>
            <p>Local AI Agent Interface</p>
          </div>
        </section>
      </main>

      <section className="transcript-section">
        <div className="transcript-header">
          <div>
            <p className="eyebrow">LIVE TRANSCRIPTS</p>
            <h2>Conversation Feed</h2>
          </div>

          <span>{transcripts.length} messages</span>
        </div>

        <div className="transcript-feed">
          {transcripts.map((item, index) => (
            <div key={index} className={`transcript-line ${item.type}`}>
              <span>{item.type === "user" ? "YOU" : "JARVIS"}</span>
              <p>{item.text}</p>
            </div>
          ))}
        </div>

        <div className="command-box">
          <input
            type="text"
            placeholder="Type a command for Jarvis..."
            value={command}
            onChange={(e) => setCommand(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                handleSendCommand();
              }
            }}
          />

          <button onClick={handleSendCommand}>Send</button>
        </div>
      </section>
    </div>
  );
}

export default App;