# AI Agent Interface

This project provides a modern, developer-focused web interface for interacting with a powerful AI agent, `SC-Churn-Insight-Agent`. It serves as a fully-functional prototype demonstrating how to build a UI/UX around a complex AI agent definition.

The interface is designed to be both visually impressive and highly functional, providing a clear view of the agent's capabilities and a simple way to submit tasks and view results.

## Features

- **Modern UI/UX**: A dark-themed, responsive interface designed with developers in mind.
- **Custom Color Scheme**: Utilizes a striking color palette of orange, black, white, and violet.
- **Dynamic Agent Profile**: The UI fetches the agent's definition from a JSON file and dynamically displays its profile, including its name, version, description, and capabilities.
- **Interactive Task Submission**: A form allows users to submit new tasks to the agent, matching the agent's defined `input_schema`.
- **Simulated Agent Responses**: The frontend simulates agent responses in real-time, displaying structured JSON output that conforms to the agent's `output_schema`.
- **Flask Backend**: A lightweight Python Flask server handles serving the application and its data.

## Project Structure

The project is organized into the following directories and files:

```
.
├── agent_definition.json   # The core definition of the AI agent.
├── requirements.txt        # Python dependencies (Flask).
├── server.py               # The Flask web server.
├── static                  # Static assets for the frontend.
│   ├── css
│   │   └── styles.css      # CSS file with the custom color scheme.
│   └── js
│       └── app.js          # JavaScript for frontend interactivity.
└── templates
    └── index.html          # The main HTML file for the UI.
```

## How to Run the Application

To run the web interface, follow these steps:

1.  **Install Dependencies**: Make sure you have Python and `pip` installed. Then, install the required packages from `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Server**: Run the `server.py` script. This will start a local development server.
    ```bash
    python server.py
    ```

3.  **View the Interface**: Open your web browser and navigate to the following URL:
    [http://localhost:8080](http://localhost:8080)

You should now see the AI Agent Control Deck, where you can view the agent's profile and submit tasks.

---

## Deployment to Hugging Face Spaces

This application is ready to be deployed as a [Hugging Face Space](https://huggingface.co/spaces). The included `Dockerfile` allows Hugging Face to automatically build and run the application.

Follow these steps to deploy:

1.  **Create a Hugging Face Account**: If you don't have one, sign up at [huggingface.co](https://huggingface.co).

2.  **Create a New Space**:
    *   Navigate to your profile and click on "New Space".
    *   Give your Space a name (e.g., `my-agent-interface`).
    *   Select "Docker" as the Space SDK.
    *   Choose "Blank" as the template.
    *   Click "Create Space".

3.  **Upload the Project Files**:
    *   You will be taken to your new Space's repository page.
    *   Click on "Files and versions" and then "Add file" -> "Upload files".
    *   Upload all the files from this project into your Hugging Face repository:
        *   `Dockerfile`
        *   `agent_definition.json`
        *   `requirements.txt`
        *   `server.py`
        *   The entire `static` directory.
        *   The entire `templates` directory.

4.  **Let it Build**:
    *   Once all files are uploaded, Hugging Face will automatically start building the Docker container.
    *   You can monitor the build process under the "Logs" section of your Space.
    *   After a few minutes, the application will be live and accessible at `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`.
