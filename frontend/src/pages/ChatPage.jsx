import { useState } from "react";
import { sendMessageToJarvis } from "../services/jarvisApi";
import JarvisCore from "../components/JarvisCore";
import TranscriptFeed from "../components/TranscriptFeed";
import CommandInput from "../components/CommandInput";
import SystemPanels from "../components/SystemPanels";

function ChatPage() {
  const [transcripts, setTranscripts] = useState([
    {
      type: "jarvis",
      text: "Systems online. Awaiting your command.",
    },
  ]);

  const [command, setCommand] = useState("");
  const [status, setStatus] = useState("STANDBY");
  const [isListening, setIsListening] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);

  const handleSendCommand = async () => {
    if (!command.trim() || isProcessing) return;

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
    setIsProcessing(true);

    const response = await sendMessageToJarvis(userCommand);

    setTranscripts((prev) => [
      ...prev,
      {
        type: "jarvis",
        text: response.reply,
      },
    ]);

    setStatus("STANDBY");
    setIsProcessing(false);
  };

  const handleMicClick = () => {
    if (isProcessing) return;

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
        <SystemPanels position="left" />

        <JarvisCore
          status={status}
          isListening={isListening}
          onMicClick={handleMicClick}
          isProcessing={isProcessing}
        />

        <SystemPanels position="right" />
      </main>

      <section className="transcript-section">
        <TranscriptFeed transcripts={transcripts} isProcessing={isProcessing} />

        <CommandInput
          command={command}
          setCommand={setCommand}
          onSend={handleSendCommand}
          isProcessing={isProcessing}
        />
      </section>
    </div>
  );
}

export default ChatPage;