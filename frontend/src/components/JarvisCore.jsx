function JarvisCore({ status, isListening, onMicClick, isProcessing }) {
  const getStatusText = () => {
    if (status === "LISTENING") return "Listening...";
    if (status === "PROCESSING") return "Processing command...";
    return "Awaiting command";
  };

  return (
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
        <p>A.S.T.R.A neural command interface initialized</p>
        <h2>{getStatusText()}</h2>
      </div>

      <div className="voice-controls">
        <button
          className={`mic-button ${isListening ? "active" : ""}`}
          onClick={onMicClick}
          disabled={isProcessing}
        >
          {isListening ? "Stop Listening" : "Start Listening"}
        </button>
      </div>
    </section>
  );
}

export default JarvisCore;