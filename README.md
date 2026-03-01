# 🌤️ Weather-Style Multi-Agent Orchestrator

A professional, extensible template for building multi-agent systems using **Google ADK**, **FastAPI**, and **CopilotKit**. This app demonstrates an "Orchestrator" pattern where a Supervisor agent coordinates a Weather specialist and a Style specialist to give you perfect outfit advice.

---

## ⚡ Quickstart (Under 5 Minutes)

| Step | Action | Command / Details |
| :--- | :--- | :--- |
| **1** | **Get Gemini API Key** | Get a free key from [Google AI Studio](https://aistudio.google.com/app/apikey) |
| **2** | **Set Environment** | Create `app/.env` and add: `GOOGLE_API_KEY=your_key_here` |
| **3** | **Install & Run** | `cd client && npm install && npm run dev` |
| **4** | **Chat!** | Open [http://localhost:3000](http://localhost:3000) and ask: *"What should I wear to a wedding in Seattle tonight?"* |

> **Windows Users:** You can also set the key in PowerShell: `$env:GOOGLE_API_KEY="your_key"`. The `npm run dev` command handles both Windows (`.bat`) and Linux/Mac (`.sh`) scripts automatically via a Node.js wrapper.

---

## 🛠️ NPM Commands (Run from `/client`)

| Command | Description |
| :--- | :--- |
| `npm run dev` | **Start Everything:** Boots the FastAPI backend and Next.js frontend in parallel. |
| `npm run lint` | Runs ESLint to check for code quality and style issues. |
| `npm run build` | Compiles the Next.js application for production. |
| `npm run install:agent` | (Automatic) Sets up the Python virtual environment and `uv` dependencies. |

---

## 🏗️ Architecture Overview

This project bridges the gap between a Jupyter notebook and a production-ready web app.

### 1. Frontend: CopilotKit & Next.js
The UI is built with **Next.js 15** and **[CopilotKit](https://docs.copilotkit.ai)**. CopilotKit provides the "Copilot" sidebar and handles the Generative UI (the Weather Card). It turns complex agent tool-calls into beautiful React components.

### 2. Communication: AG-UI & SSE
Communication between the browser and the FastAPI server is handled via **Server-Sent Events (SSE)**. 
- The browser talks to a Next.js "Runtime" (`/api/copilotkit`).
- Next.js acts as a proxy, opening an SSE stream to the FastAPI server using the **[AG-UI Protocol](https://github.com/google/ag-ui)**.
- This allows the agent to "stream" its thinking process and tool results back to the UI in real-time without refreshing.

### 3. Backend: Google ADK (Agent Development Kit)
The "brains" of the app live in the `app/` folder, powered by **[Google ADK](https://github.com/google/adk)**.

```mermaid
graph TD
    UI[Next.js + CopilotKit] -- SSE (AG-UI Protocol) --> API[FastAPI + ADK Agent]
    API --> Supervisor[Supervisor Agent]
    Supervisor -- Tool Call --> WeatherAgent[Weather Specialist]
    Supervisor -- Tool Call --> StyleAgent[Style Specialist]
    WeatherAgent --> OpenMeteo[Open-Meteo API]
    StyleAgent --> Gemini[Gemini 2.5 Flash]
```

- **Supervisor Agent:** Orchestrates the flow. It decides when to check the weather and when to ask for style advice.
- **Specialist Agents:** Tiny, focused agents (Weather & Style) that handle one job perfectly.
- **Tools:** Pure Python functions (like `fetch_weather`) that agents use to interact with the real world.

---

## 🎓 Why this exists
Most agent tutorials stop at the console. This template gives you a **functional frontend** and a **modular backend** so you can see how state, tools, and multiple agents interact in a real-world software environment. 

**Happy Hacking!** 🚀
