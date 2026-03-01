"use client";

import { WeatherCard } from "@/components/weather";
import {
  useCoAgent,
  useFrontendTool,
  useRenderToolCall,
} from "@copilotkit/react-core";
import { CopilotKitCSSProperties, CopilotSidebar } from "@copilotkit/react-ui";
import { useState } from "react";

export default function CopilotKitPage() {
  const [themeColor, setThemeColor] = useState("#6366f1");

  // 🪁 Frontend Actions: https://docs.copilotkit.ai/adk/frontend-actions
  useFrontendTool({
    name: "setThemeColor",
    parameters: [
      {
        name: "themeColor",
        description: "The theme color to set. Make sure to pick nice colors.",
        required: true,
      },
    ],
    handler({ themeColor }) {
      setThemeColor(themeColor);
    },
  });

  return (
    <main
      style={
        { "--copilot-kit-primary-color": themeColor } as CopilotKitCSSProperties
      }
    >
      <CopilotSidebar
        disableSystemMessage={true}
        clickOutsideToClose={false}
        defaultOpen={true}
        labels={{
          title: "Style & Weather Orchestrator",
          initial: "👋 Hi! I can check the weather and give you style advice for your events.",
        }}
        suggestions={[
          {
            title: "Outfit Advice",
            message: "I have an outdoor wedding in Seattle this evening. What should I wear?",
          },
          {
            title: "Generative UI",
            message: "Get the weather in San Francisco.",
          },
          {
            title: "Frontend Tools",
            message: "Set the theme to green.",
          },
        ]}
      >
        <YourMainContent themeColor={themeColor} />
      </CopilotSidebar>
    </main>
  );
}

function YourMainContent({ themeColor }: { themeColor: string }) {
  // Bind to the backend agent and extract the shared state
  const { state } = useCoAgent({
    name: "my_agent",
  });

  //🪁 Generative UI: https://docs.copilotkit.ai/adk/generative-ui
  useRenderToolCall(
    {
      name: "consult_weather_agent",
      description: "Ask the weather specialist agent for a forecast.",
      parameters: [
        { name: "location", type: "string", required: true },
        { name: "time", type: "string", required: true },
      ],
      render: ({ args, status, result }) => {
        console.log("Weather Tool Status:", status, "Result:", result, "State:", state);
        
        // EXPERIMENT: Check if the data is available in the shared state!
        // The backend agent saves it to state["latest_weather"] when it finishes.
        const stateWeather = state?.latest_weather;
        const hasWeatherState = stateWeather && stateWeather.location === args.location;
        
        // If we have a result from the tool OR we found the data in the shared state, mark complete
        const isComplete = status === "complete" || hasWeatherState;
        
        // Prefer the official result, fallback to stringifying the state we found
        const finalResult = result ? result : (hasWeatherState ? JSON.stringify(stateWeather) : undefined);

        return (
          <WeatherCard 
            location={args.location} 
            themeColor={themeColor} 
            status={isComplete ? "complete" : "executing"} 
            result={finalResult} 
          />
        );
      },
    },
    [themeColor],
  );

  return (
    <div
      style={{ backgroundColor: themeColor }}
      className="h-screen flex justify-center items-center flex-col transition-colors duration-300 p-8 text-center"
    >
      <h1 className="text-4xl font-bold text-white mb-4">Multi-Agent Orchestrator</h1>
      <p className="text-xl text-white/80 max-w-2xl">
        This template demonstrates an Orchestrator pattern. The main Supervisor agent handles your requests and delegates tasks to specialized Weather and Style agents.
      </p>
    </div>
  );
}
