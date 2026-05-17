function CommandInput({ command, setCommand, onSend, isProcessing }) {
  return (
    <div className="command-box">
      <input
        type="text"
        placeholder={
          isProcessing ? "Jarvis is processing..." : "Type a command for Jarvis..."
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