import React from "react";

// Icons based on conditions
function SunIcon() {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className="w-14 h-14 text-yellow-200">
      <circle cx="12" cy="12" r="5" />
      <path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42" strokeWidth="2" stroke="currentColor" />
    </svg>
  );
}

function RainIcon() {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className="w-14 h-14 text-blue-200">
      <path d="M16 13v2m-8-2v2m4-2v2m-8 2v2m16-2v2M4 11a8 8 0 0116 0" strokeWidth="2" stroke="currentColor" strokeLinecap="round"/>
    </svg>
  );
}

function CloudIcon() {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" className="w-14 h-14 text-gray-200">
      <path d="M17 14a5 5 0 00-4-9 7 7 0 00-10 6 4 4 0 004 7h10a4 4 0 000-8z" strokeWidth="2" stroke="currentColor" strokeLinejoin="round" />
    </svg>
  );
}

export interface WeatherCardProps {
  location?: string;
  themeColor: string;
  status?: "inProgress" | "complete" | "executing";
  result?: any;
}

export function WeatherCard({ location, themeColor, status, result }: WeatherCardProps) {
  // Default values while loading or on error
  let temp = "--";
  let condition = "Checking skies...";
  let precip = "--";
  let high = "--";
  let low = "--";
  let isRaining = false;
  const isLoading = status !== "complete";

  if (result) {
    try {
      let data;
      // Handle CopilotKit wrapping the result in an object like { result: "..." }
      if (typeof result === 'object' && result !== null && 'result' in result) {
        data = typeof result.result === 'string' ? JSON.parse(result.result) : result.result;
      } else if (typeof result === 'string') {
        data = JSON.parse(result);
      } else {
        data = result;
      }

      if (data.current_temp !== undefined && data.current_temp !== "N/A") {
        temp = Math.round(data.current_temp).toString();
      }
      if (data.precipitation !== undefined && data.precipitation !== "N/A") {
        precip = data.precipitation.toString();
        isRaining = parseFloat(precip) > 0;
        condition = isRaining ? "Rain expected" : "Clear skies";
      }
      if (data.daily_high !== undefined && data.daily_high !== "N/A") {
         high = Math.round(data.daily_high).toString();
      }
      if (data.daily_low !== undefined && data.daily_low !== "N/A") {
         low = Math.round(data.daily_low).toString();
      }
    } catch (e) {
      console.error("Failed to parse weather result:", e);
      condition = "Data unavailable";
    }
  }

  return (
    <div
      style={{ backgroundColor: themeColor }}
      className={`rounded-xl shadow-xl mt-6 mb-4 max-w-md w-full transition-opacity duration-300 ${isLoading ? 'opacity-70 animate-pulse' : 'opacity-100'}`}
    >
      <div className="bg-white/20 p-4 w-full">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-xl font-bold text-white capitalize">{location || "Unknown"}</h3>
            <p className="text-white">{isLoading ? "Fetching Forecast..." : "Current Weather"}</p>
          </div>
          {isRaining ? <RainIcon /> : (isLoading ? <CloudIcon /> : <SunIcon />)}
        </div>
        
        <div className="mt-4 flex items-end justify-between">
          <div className="text-3xl font-bold text-white">{temp}°C</div>
          <div className="text-sm text-white">{condition}</div>
        </div>
        
        <div className="mt-4 pt-4 border-t border-white">
          <div className="grid grid-cols-3 gap-2 text-center">
            <div>
              <p className="text-white text-xs">Precipitation</p>
              <p className="text-white font-medium">{precip}mm</p>
            </div>
            <div>
              <p className="text-white text-xs">High</p>
              <p className="text-white font-medium">{high}°C</p>
            </div>
            <div>
              <p className="text-white text-xs">Low</p>
              <p className="text-white font-medium">{low}°C</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
