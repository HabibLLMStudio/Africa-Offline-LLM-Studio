/**
 * Local LLM Studio - AI Models Controller
 * Handles model management, tags discovery, and active switching.
 * Author: Habib Aliyu Yunus
 */

class ModelsController {
    constructor() {
        // Core UI Element Selectors
        this.modelsTableBody = document.getElementById('modelsTableBody');
        this.installedBadge = document.getElementById('installedModelsBadge');
        this.modelPullInput = document.getElementById('modelPullInput');
        this.btnPullModel = document.getElementById('btnPullModel');
        this.progressContainer = document.getElementById('modelDownloadProgressContainer');
        this.statusText = document.getElementById('downloadStatusText');
        this.progressBar = document.getElementById('modelProgressBar');
        this.percentageText = document.getElementById('downloadPercentage');
        
        // Dynamic application state indicators
        this.currentActiveModel = "TinyLlama:latest"; // Fallback default
        this.backendUrl = window.APP_CONFIG?.BACKEND_URL || 'http://localhost:11434';

        this.init();
    }

    init() {
        if (!this.btnPullModel) return; // Prevent execution if not on the right section
        
        // Attach Event Listeners
        this.btnPullModel.addEventListener('click', () => this.handlePullModel());
        
        // Load initial local hardware engines
        this.loadLocalModels();
    }

    /**
     * Fetch downloaded local models from the Ollama server
     */
    async loadLocalModels() {
        try {
            const response = await fetch(`${this.backendUrl}/api/tags`);
            if (!response.ok) throw new Error('Failed to communicate with local engine.');
            
            const data = await response.json();
            this.renderModelsTable(data.models || []);
        } catch (error) {
            console.error('Models Load Error:', error);
            this.modelsTableBody.innerHTML = `
                <tr>
                    <td colspan="5" style="text-align: center; color: #f87171; padding: 20px;">
                        ⚠️ Unable to reach local backend. Ensure Ollama/Python service is running offline.
                    </td>
                </tr>`;
        }
    }

    /**
     * Map model lists straight into your professional UI structure
     */
    renderModelsTable(models) {
        this.installedBadge.textContent = `${models.length} Installed`;
        
        if (models.length === 0) {
            this.modelsTableBody.innerHTML = `
                <tr>
                    <td colspan="5" style="text-align: center; color: #a3a3a3; padding: 30px;">
                        No offline models found. Type a model identifier above to download one.
                    </td>
                </tr>`;
            return;
        }

        this.modelsTableBody.innerHTML = ''; // Reset UI

        models.forEach(model => {
            const sizeInGB = (model.size / (1024 * 1024 * 1024)).toFixed(2);
            const isActive = model.name === this.currentActiveModel;
            
            const row = document.createElement('tr');
            row.innerHTML = `
                <td class="model-name">🤖 ${model.name.split(':')[0]}</td>
                <td class="model-tag">${model.name.split(':')[1] || 'latest'}</td>
                <td class="file-size-cell">${sizeInGB} GB</td>
                <td>
                    <span class="${isActive ? 'status-active' : 'status-offline'}">
                        ${isActive ? '● Loaded (Active)' : 'Offline Storage'}
                    </span>
                </td>
                <td class="text-right">
                    ${isActive 
                        ? `<button class="primary-btn btn-disabled" disabled>Active</button>` 
                        : `<button class="primary-btn btn-activate" data-model="${model.name}">Activate</button>`
                    }
                </td>
            `;

            // Bind click target for activating models
            if (!isActive) {
                row.querySelector('.btn-activate').addEventListener('click', (e) => {
                    this.switchActiveModel(e.target.getAttribute('data-model'));
                });
            }

            this.modelsTableBody.appendChild(row);
        });
    }

    /**
     * Switch active model context across your app layout
     */
    switchActiveModel(modelName) {
        this.currentActiveModel = modelName;
        
        // Update top navigation/dashboard display if elements exist
        const dashboardModelDisplay = document.getElementById('currentModel');
        if (dashboardModelDisplay) dashboardModelDisplay.textContent = modelName;
        
        // Reload table layout states instantly
        this.loadLocalModels();
    }

    /**
     * Pulls and streams model download progress frames securely
     */
    async handlePullModel() {
        const modelName = this.modelPullInput.value.trim();
        if (!modelName) return alert('Please enter a valid model tag/name.');

        this.btnPullModel.disabled = true;
        this.progressContainer.style.display = 'block';
        this.updateProgress(0, `Initializing pipeline for ${modelName}...`);

        try {
            const response = await fetch(`${this.backendUrl}/api/pull`, {
                method: 'POST',
                body: JSON.stringify({ name: modelName, stream: true })
            });

            if (!response.ok) throw new Error('Engine rejected pull request.');

            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            while (true) {
                const { done, value } = await reader.read();
                if (done) break;

                // Process streaming chunks safely
                const chunk = decoder.decode(value, { stream: true });
                const lines = chunk.split('\n');
                
                for (const line of lines) {
                    if (!line.trim()) continue;
                    try {
                        const json = JSON.parse(line);
                        if (json.status === 'downloading' && json.total) {
                            const percent = Math.round((json.completed / json.total) * 100);
                            this.updateProgress(percent, `Downloading weights...`);
                        } else if (json.status) {
                            this.statusText.textContent = json.status;
                        }
                    } catch (e) {
                        // Suppress edge parsing anomalies from stream blocks
                    }
                }
            }

            // Completed Download Successfully
            this.updateProgress(100, 'Model complete! Ready offline.');
            this.modelPullInput.value = '';
            setTimeout(() => { this.progressContainer.style.display = 'none'; }, 3000);
            this.loadLocalModels();

        } catch (error) {
            console.error(error);
            this.statusText.textContent = '❌ Download interrupted or model not found.';
            this.statusText.style.color = '#f87171';
        } finally {
            this.btnPullModel.disabled = false;
        }
    }

    updateProgress(percent, statusMsg) {
        this.progressBar.style.width = `${percent}%`;
        this.percentageText.textContent = `${percent}%`;
        this.statusText.textContent = statusMsg;
    }
}

// Instantiate to run within layout workspace
document.addEventListener('DOMContentLoaded', () => {
    window.modelsController = new ModelsController();
});