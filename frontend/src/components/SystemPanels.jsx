function SystemPanels({ position }) {
  if (position === "left") {
    return (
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

            <div className="module-item active">
              <span>Chat Interface</span>
              <small>Active</small>
            </div>

            <div className="module-item">
              <span>AI Brain</span>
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
          <p>Phase 5: Basic Chat Interface Development</p>
        </div>
      </section>
    );
  }

  return (
    <section className="right-panel">
      <div className="panel-card">
        <h3>Chat Features</h3>

        <ul className="ability-list">
          <li>User message display</li>
          <li>Assistant response display</li>
          <li>Backend response handling</li>
          <li>Thinking status</li>
          <li>Auto-scroll transcripts</li>
          <li>Responsive interface</li>
        </ul>
      </div>

      <div className="panel-card small-card">
        <h3>Assistant Mode</h3>
        <p>Frontend chat console connected to backend server</p>
      </div>
    </section>
  );
}

export default SystemPanels;