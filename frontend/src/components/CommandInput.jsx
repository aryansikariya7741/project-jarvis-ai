function CommandInput({ command, setCommand, onSend, isProcessing }) {
  return (
    <div className="command-box">
      <input
        type="text"
        placeholder={
          isProcessing
            ? "A.S.T.R.A is processing..."
            : "Type a command for A.S.T.R.A..."
        }
        value={command}
        disabled={isProcessing}
        onChange={(e) => setCommand(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            onSend();
          }
        }}
      />

      <button onClick={onSend} disabled={isProcessing || !command.trim()}>
        {isProcessing ? "Thinking..." : "Send"}
      </button>
    </div>
  );
}

export default CommandInput;