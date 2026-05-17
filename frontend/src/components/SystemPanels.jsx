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

            <div className="module-item active">
              <span>Intent Detection</span>
              <small>Active</small>
            </div>

            <div className="module-item active">
              <span>Action Router</span>
              <small>Active</small>
            </div>

            <div className="module-item">
              <span>Tool Execution</span>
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
          <p>Phase 8: Action Router Development</p>
        </div>
      </section>
    );
  }

  return (
    <section className="right-panel">
      <div className="panel-card">
        <h3>A.S.T.R.A Abilities</h3>

        <ul className="ability-list">
          <li>Normal AI conversation</li>
          <li>Intent classification</li>
          <li>Action roadmap generation</li>
          <li>Task routing</li>
          <li>Internet task planning</li>
          <li>Local laptop task planning</li>
          <li>Memory task planning</li>
        </ul>
      </div>

      <div className="panel-card small-card">
        <h3>Assistant Mode</h3>
        <p>A.S.T.R.A command console connected to backend router</p>
      </div>
    </section>
  );
}

export default SystemPanels;