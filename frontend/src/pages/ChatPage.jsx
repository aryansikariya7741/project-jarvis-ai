import { useState } from "react";
import { sendMessageToJarvis } from "../services/jarvisApi";
import JarvisCore from "../components/JarvisCore";
import TranscriptFeed from "../components/TranscriptFeed";
import CommandInput from "../components/CommandInput";
import SystemPanels from "../components/SystemPanels";

function ChatPage() {
  const [transcripts, setTranscripts] = useState([
    {
      type: "astra",
      text: "A.S.T.R.A systems online. Awaiting your command.",
    },
  ]);

  const [command, setCommand] = useState("");
  const [status, setStatus] = useState("STANDBY");
  const [isListening, setIsListening] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [currentPlan, setCurrentPlan] = useState(null);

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
    setCurrentPlan(null);
    setStatus("PROCESSING");
    setIsListening(false);
    setIsProcessing(true);

    const response = await sendMessageToJarvis(userCommand);

    setTranscripts((prev) => [
      ...prev,
      {
        type: "astra",
        text: response.reply,
      },
    ]);

    if (response.action_required && response.action_plan?.length > 0) {
      setCurrentPlan({
        intent: response.intent,
        requiredTool: response.required_tool,
        confidence: response.confidence,
        route: response.route,
        executionStatus: response.execution_status,
        executionResult: response.execution_result,
        steps: response.action_plan,
      });
    }

    setStatus("STANDBY");
    setIsProcessing(false);
  };

  const handleMicClick = () => {
    if (isProcessing) return;

    setIsListening((prev) => !prev);
    setStatus((prev) => (prev === "LISTENING" ? "STANDBY" : "LISTENING"));
  };

  const getExecutionClass = () => {
    if (!currentPlan?.executionStatus) return "";

    if (currentPlan.executionStatus === "completed") return "success";
    if (currentPlan.executionStatus === "failed") return "failed";
    if (currentPlan.executionStatus === "planned_only") return "planned";

    return "";
  };

  return (
    <div className="jarvis-app">
      <div className="background-grid"></div>
      <div className="glow glow-one"></div>
      <div className="glow glow-two"></div>

      <header className="top-bar">
        <div>
          <p className="eyebrow">PROJECT A.S.T.R.A AI</p>
          <h1>A.S.T.R.A</h1>
          <p className="astra-subtitle">
            Adaptive System for Task Routing & Assistance
          </p>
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

      {currentPlan && (
        <section className="action-plan-section">
          <div className="action-plan-header">
            <div>
              <p className="eyebrow">ACTION ROADMAP</p>
              <h2>Planned Execution Sequence</h2>
            </div>

            <div className="intent-pill">{currentPlan.intent}</div>
          </div>

          <div className="plan-meta">
            <span>Tool: {currentPlan.requiredTool}</span>
            <span>Route: {currentPlan.route}</span>
            <span className={`execution-status-pill ${getExecutionClass()}`}>
              Status: {currentPlan.executionStatus}
            </span>
            <span>
              Confidence: {Math.round((currentPlan.confidence || 0) * 100)}%
            </span>
          </div>

          <div className="action-steps">
            {currentPlan.steps.map((step) => (
              <div className="action-step" key={step.step}>
                <div className="step-number">{step.step}</div>

                <div className="step-content">
                  <h3>{step.title}</h3>
                  <p>{step.description}</p>

                  <div className="step-footer">
                    <span>{step.tool}</span>
                    <small>{step.status}</small>
                  </div>
                </div>
              </div>
            ))}
          </div>

          {currentPlan.executionResult?.detected_action && (
            <div className="detected-action-box">
              <h3>Detected Local Action</h3>

              <div className="detected-action-grid">
                <span>Action</span>
                <strong>
                  {currentPlan.executionResult.detected_action.action}
                </strong>

                <span>Target</span>
                <strong>
                  {currentPlan.executionResult.detected_action.target || "N/A"}
                </strong>
              </div>
            </div>
          )}

          {currentPlan.executionResult?.message && (
            <div className={`execution-note ${getExecutionClass()}`}>
              <strong>Execution Result:</strong>{" "}
              {currentPlan.executionResult.message}
            </div>
          )}
        </section>
      )}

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