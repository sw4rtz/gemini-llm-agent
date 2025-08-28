# LLM Agent with Google Gemini (GenAI Python)

**Disclaimer:** This project is developed purely for **educational and learning purposes**. It demonstrates concepts of LLM agents and tool calling. **It is NOT intended for production use** due to inherent risks associated with AI-driven code execution and file manipulation. Use at your own discretion and ensure you understand the implications of running AI-generated commands in your environment.

---

This project demonstrates an **LLM-powered agent** built in Python, leveraging the powerful capabilities of **Google Gemini 2.0 Flash** via the official Google GenAI SDK. The core idea is to create an intelligent assistant that can **understand your requests and interact with its environment** by executing specific functions (tool calls).

---

##  Key Features

*   **Intelligent Interaction:** The agent can engage in a dialogue, understand context, and make decisions based on the conversation flow.
*   **Tool Calling:** Utilizes external `functions` (or "tools") to perform concrete actions, such as:
    *   `get_files_info`: Retrieve information about files in a given directory.
    *   `get_file_content`: Read the content of a specific file.
    *   `run_python_file`: Execute Python scripts.
    *   `write_file_content`: Write content to a specified file.
*   **Iterative Agent Loop:** The agent can execute multiple consecutive actions, learning and adapting from the results of its tools to achieve complex goals.
*   **Google Gemini Integration:** Powered by the `gemini-2.0-flash-001` model for fast and efficient reasoning.
*   **Robust Error Handling:** Includes robust error handling for tool calls, providing feedback to both the LLM and the user.
*   **Verbose Mode:** An `--verbose` option provides detailed output of the execution, which is invaluable for debugging and understanding the agent's thought process.

---

##  How It Works

The agent operates in an iterative loop:

1.  **User Input:** Receives a prompt from the user (e.g., "Fix the bug in the calculator application.").
2.  **LLM Response Generation:** The conversation history is sent to the Gemini model.
3.  **Model Decision:** Gemini can either:
    *   Generate a textual response (ending the current turn).
    *   Request the execution of one or more `functions` (tool calls).
4.  **Function Execution:** If tool calls are requested, the agent executes the specified functions with the arguments provided by the model.
5.  **Feedback to LLM:** The output (or errors) from the functions is added to the conversation history.
6.  **Iteration:** The loop continues, sending the updated history back to the model, until a final textual response is generated or a maximum iteration limit is reached.

---

### Prerequisites

*   Python 3.9+
*   A Google Gemini API Key. You can obtain one from [Google AI Studio](https://aistudio.google.com/app/apikey).

---

### Installation
   
    uv pip install -r requirements.txt

---

### API Key Configuration

Create a `.env` file in the root directory of the project and add your API Key: