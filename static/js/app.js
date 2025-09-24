document.addEventListener('DOMContentLoaded', () => {
    const agentProfileContent = document.getElementById('agent-profile-content');
    const agentTaskForm = document.getElementById('agent-task-form');
    const agentOutput = document.getElementById('agent-output');

    // Fetch and display the agent definition
    const loadAgentDefinition = async () => {
        try {
            const response = await fetch('/agent_definition.json');
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const agent = await response.json();
            displayAgentProfile(agent);
        } catch (error) {
            agentProfileContent.innerHTML = `<p class="error">Failed to load agent definition: ${error.message}</p>`;
        }
    };

    const displayAgentProfile = (agent) => {
        agentProfileContent.innerHTML = `
            <div class="profile-item">
                <strong>Agent Name:</strong>
                <span>${agent.agent_name || 'N/A'}</span>
            </div>
            <div class="profile-item">
                <strong>Version:</strong>
                <span>${agent.version || 'N/A'}</span>
            </div>
            <div class="profile-item">
                <strong>Description:</strong>
                <span>${agent.description || 'N/A'}</span>
            </div>
            <div class="profile-item">
                <strong>Capabilities:</strong>
                <ul>
                    ${agent.capabilities.map(cap => `<li>${cap}</li>`).join('')}
                </ul>
            </div>
        `;
    };

    // Handle the task submission
    agentTaskForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const formData = new FormData(agentTaskForm);
        const taskData = {
            objective: formData.get('objective'),
            data_sources: formData.get('data_sources'),
            priority: formData.get('priority'),
        };

        // Display a "processing" message
        agentOutput.innerHTML = `<span class="placeholder-text">Agent is processing your request...</span>`;

        try {
            const response = await fetch('/api/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(taskData),
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const result = await response.json();

            // Display the formatted JSON response from the server
            agentOutput.textContent = JSON.stringify(result, null, 2);

        } catch (error) {
            agentOutput.innerHTML = `<span class="error-text">Failed to execute task: ${error.message}</span>`;
        }
    });

    // Initial load
    loadAgentDefinition();
});
