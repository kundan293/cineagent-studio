document.addEventListener('DOMContentLoaded', () => {
  // Navigation Tabs
  const tabs = document.querySelectorAll('.nav-tab');
  const panels = document.querySelectorAll('.tab-panel');

  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.classList.remove('active'));
      panels.forEach(p => p.classList.remove('active'));

      tab.classList.add('active');
      const targetId = tab.getAttribute('data-tab');
      document.getElementById(targetId).classList.add('active');
    });
  });

  // Global State
  let pipelineData = null;

  // Elements
  const scriptInput = document.getElementById('scriptInput');
  const btnLoadSample = document.getElementById('btnLoadSample');
  const btnClear = document.getElementById('btnClear');
  const btnRunPipeline = document.getElementById('btnRunPipeline');
  const systemStatus = document.getElementById('systemStatus');
  const logStream = document.getElementById('logStream');

  // Load Sample Script
  btnLoadSample.addEventListener('click', async () => {
    try {
      btnLoadSample.innerText = 'Loading...';
      const res = await fetch('/api/sample-script');
      const data = await res.json();
      if (data.script) {
        scriptInput.value = data.script;
        systemStatus.innerText = 'Sample Script Loaded';
      }
    } catch (err) {
      alert('Error loading sample script: ' + err.message);
    } finally {
      btnLoadSample.innerText = '⚡ Load Cyberpunk Sample';
    }
  });

  btnClear.addEventListener('click', () => {
    scriptInput.value = '';
    systemStatus.innerText = 'Ready';
  });

  // Run Multi-Agent Pipeline
  btnRunPipeline.addEventListener('click', async () => {
    const text = scriptInput.value.trim();
    if (!text) {
      alert('Please enter or load a screenplay first.');
      return;
    }

    setPipelineStatus('Running', 'Processing Multi-Agent Network...');
    updateStepStatus('step-parser', 'running', 'Parsing Script...');

    try {
      const response = await fetch('/api/process-script', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ script_text: text })
      });

      const resData = await response.json();
      pipelineData = resData;

      // Update UI panels
      renderLogs(resData.agent_logs);
      renderSceneBreakdown(resData.script_summary);
      renderStoryboard(resData.storyboard);
      renderAudioStudio(resData.audio_studio);
      renderLogistics(resData.logistics);

      updateStepStatus('step-parser', 'done', 'Done');
      updateStepStatus('step-storyboard', 'done', 'Done');
      updateStepStatus('step-audio', 'done', 'Done');
      updateStepStatus('step-logistics', 'done', 'Done');

      setPipelineStatus('Complete', `Done in ${resData.execution_time_seconds}s`);
    } catch (err) {
      alert('Pipeline execution failed: ' + err.message);
      setPipelineStatus('Error', 'Execution Failed');
    }
  });

  // Helper Functions
  function setPipelineStatus(state, msg) {
    systemStatus.innerText = `${state}: ${msg}`;
  }

  function updateStepStatus(stepId, statusClass, label) {
    const el = document.getElementById(stepId);
    if (!el) return;
    const statusEl = el.querySelector('.step-status');
    if (statusClass === 'running') {
      el.classList.add('active');
      statusEl.innerText = label;
    } else if (statusClass === 'done') {
      el.classList.remove('active');
      el.classList.add('done');
      statusEl.innerText = label;
      statusEl.style.color = '#00ff88';
    }
  }

  function renderLogs(logs) {
    if (!logs) return;
    logStream.innerText = logs.join('\n');
  }

  function renderSceneBreakdown(summary) {
    const container = document.getElementById('breakdownContainer');
    const meta = document.getElementById('breakdownMeta');

    if (!summary || !summary.scenes) {
      container.innerHTML = '<div class="empty-state">No parsed data.</div>';
      return;
    }

    meta.innerText = `${summary.title} | ${summary.total_scenes} Scenes | ${summary.characters.length} Cast`;

    container.innerHTML = summary.scenes.map(s => `
      <div class="scene-card">
        <div class="scene-header">
          <span class="scene-heading">SCENE ${s.scene_number}: ${s.heading}</span>
          <span class="badge badge-gemini">${s.location_type} | ${s.time_of_day}</span>
        </div>
        <div class="scene-details-grid">
          <div class="detail-block">
            <h5>Action & Narrative</h5>
            <p>${s.action_summary}</p>
          </div>
          <div class="detail-block">
            <h5>Characters On Set</h5>
            <p>${s.characters_present.join(', ') || 'N/A'}</p>
          </div>
          <div class="detail-block">
            <h5>Props & Wardrobe</h5>
            <p>${s.props_needed.join(', ') || 'None'}</p>
          </div>
          <div class="detail-block">
            <h5>Lighting & VFX</h5>
            <p>${s.lighting_vfx}</p>
          </div>
        </div>
      </div>
    `).join('');
  }

  function renderStoryboard(sb) {
    const container = document.getElementById('storyboardContainer');
    const meta = document.getElementById('storyboardMeta');

    if (!sb || !sb.panels) {
      container.innerHTML = '<div class="empty-state">No panels generated.</div>';
      return;
    }

    meta.innerText = `${sb.panels.length} Shot Panels`;

    container.innerHTML = sb.panels.map(p => `
      <div class="storyboard-card">
        <div class="storyboard-visual">
          ${p.svg_preview}
        </div>
        <div class="storyboard-body">
          <div class="storyboard-title">${p.panel_id} - ${p.shot_type}</div>
          <div><strong>Lens:</strong> ${p.lens} (${p.angle})</div>
          <div><strong>Lighting:</strong> ${p.vfx_notes}</div>
          <div class="storyboard-prompt"><strong>Imagen Prompt:</strong> ${p.visual_prompt}</div>
        </div>
      </div>
    `).join('');
  }

  function renderAudioStudio(audio) {
    const voiceContainer = document.getElementById('voiceProfiles');
    const trackContainer = document.getElementById('dialogueTracks');

    if (!audio || !audio.dialogue_tracks) return;

    // Render Voice Roster
    const voices = audio.character_voices || {};
    voiceContainer.innerHTML = Object.keys(voices).map(char => {
      const v = voices[char];
      return `
        <div class="voice-item">
          <div class="voice-avatar" style="background:${v.avatar_color}; color:#000;">${char[0]}</div>
          <div>
            <strong>${char}</strong>
            <div style="font-size:0.75rem; color:#8899ac;">${v.style} (${v.voice_id})</div>
          </div>
        </div>
      `;
    }).join('');

    // Render Dialogue Tracks
    trackContainer.innerHTML = audio.dialogue_tracks.map(t => `
      <div class="track-item" style="border-left-color:${t.avatar_color}">
        <span class="track-char">${t.character}</span>
        <span class="track-line">"${t.line}"</span>
        <button class="btn btn-secondary" onclick="speakLine('${t.character}', '${t.line.replace(/'/g, "\\'")}')">🔊 Read</button>
      </div>
    `).join('');

    window.speakLine = (char, line) => {
      if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(line);
        utterance.rate = 1.0;
        window.speechSynthesis.speak(utterance);
      } else {
        alert('Web Speech API not supported in this browser.');
      }
    };

    document.getElementById('btnPlayAllAudio').onclick = () => {
      if (!('speechSynthesis' in window)) return;
      window.speechSynthesis.cancel();
      audio.dialogue_tracks.forEach(t => {
        const u = new SpeechSynthesisUtterance(`${t.character} says: ${t.line}`);
        window.speechSynthesis.speak(u);
      });
    };
  }

  function renderLogistics(logistics) {
    const callsheetContainer = document.getElementById('callsheetContent');
    const budgetContainer = document.getElementById('budgetContent');

    if (!logistics) return;

    const cs = logistics.call_sheet;
    const b = logistics.budget;

    if (cs) {
      callsheetContainer.innerHTML = `
        <p><strong>Project:</strong> ${cs.project_title} | <strong>Date:</strong> ${cs.date} (${cs.shoot_day})</p>
        <p><strong>Basecamp Location:</strong> ${cs.location_basecamp}</p>
        <p><strong>Call Time:</strong> ${cs.call_time} | <strong>Weather:</strong> ${cs.weather_forecast}</p>
        
        <h4 style="margin-top:1rem; color:#00f0ff;">Cast Call Schedule</h4>
        <table class="callsheet-table">
          <thead><tr><th>Character</th><th>Call Time</th><th>Makeup</th><th>Set Ready</th></tr></thead>
          <tbody>
            ${cs.cast_call.map(c => `<tr><td>${c.character}</td><td>${c.call_time}</td><td>${c.makeup}</td><td>${c.set_ready}</td></tr>`).join('')}
          </tbody>
        </table>

        <h4 style="margin-top:1rem; color:#00f0ff;">Shot List Matrix (${logistics.shot_list.length} Shots)</h4>
        <table class="shot-table">
          <thead><tr><th>Shot ID</th><th>Scene</th><th>Shot Type</th><th>Rig</th><th>Lens</th></tr></thead>
          <tbody>
            ${logistics.shot_list.map(s => `<tr><td>${s.shot_id}</td><td>SC-${s.scene}</td><td>${s.shot_type}</td><td>${s.camera_rig}</td><td>${s.lens}</td></tr>`).join('')}
          </tbody>
        </table>
      `;
    }

    if (b) {
      budgetContainer.innerHTML = `
        <table class="callsheet-table">
          <tbody>
            <tr><td>Cast Fees</td><td>$${b.cast_fees.toLocaleString()} USD</td></tr>
            <tr><td>Location Permits</td><td>$${b.location_permits.toLocaleString()} USD</td></tr>
            <tr><td>Equipment Rental</td><td>$${b.equipment_rental.toLocaleString()} USD</td></tr>
            <tr><td>VFX & Post-Production</td><td>$${b.vfx_and_post.toLocaleString()} USD</td></tr>
            <tr><td>Catering & Logistics</td><td>$${b.catering_and_logistics.toLocaleString()} USD</td></tr>
            <tr style="font-weight:bold; color:#00f0ff;"><td>Total Estimated Budget</td><td>$${b.total_estimated_budget.toLocaleString()} USD</td></tr>
          </tbody>
        </table>
      `;
    }
  }

  // MCP Execution Trigger
  window.triggerMcp = async (toolName) => {
    const outBoxes = document.querySelectorAll('.mcp-output-box');
    outBoxes.forEach(b => b.innerText = `Executing MCP Tool: ${toolName}...`);
    try {
      const res = await fetch('/api/mcp/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tool_name: toolName, arguments: {} })
      });
      const data = await res.json();
      outBoxes.forEach(b => b.innerText = `MCP Response [${toolName}]:\n` + JSON.stringify(data, null, 2));
    } catch (err) {
      outBoxes.forEach(b => b.innerText = `MCP Execution Error: ${err.message}`);
    }
  };
});
