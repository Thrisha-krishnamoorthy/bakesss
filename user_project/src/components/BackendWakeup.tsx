import { useEffect, useRef, useState } from "react";
import { Wifi, WifiOff, RefreshCw } from "lucide-react";

const RENDER_URL = "https://tanjore-paintings-1.onrender.com";
const PING_INTERVAL_MS = 14 * 60 * 1000; // every 14 min — keeps Render from sleeping (spins down after 15 min idle)

export default function BackendWakeup() {
  const [backendDown, setBackendDown] = useState(false);
  const [waking, setWaking] = useState(false);
  const [showTooltip, setShowTooltip] = useState(false);
  const intervalRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const checkBackend = async (): Promise<boolean> => {
    try {
      const res = await fetch(`${RENDER_URL}/products`, {
        method: "GET",
        signal: AbortSignal.timeout(6000),
      });
      return res.ok;
    } catch {
      return false;
    }
  };

  const wakeUp = async () => {
    setWaking(true);
    // Give Render a moment to spin up, then recheck
    setTimeout(async () => {
      const alive = await checkBackend();
      setBackendDown(!alive);
      setWaking(false);
    }, 4000);
  };

  const initialize = async () => {
    const alive = await checkBackend();
    setBackendDown(!alive);
  };

  useEffect(() => {
    initialize();

    // Re-ping every hour to keep Render warm
    intervalRef.current = setInterval(() => {
      checkBackend();
    }, PING_INTERVAL_MS);

    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current);
    };
  }, []);

  if (!backendDown) return null;

  return (
    <div className="fixed top-4 right-4 z-[9999] flex items-center gap-2">
      {/* Tooltip */}
      {showTooltip && (
        <div
          className="
            bg-white/90 backdrop-blur-sm text-gray-700 text-xs rounded-xl
            px-3 py-2 shadow-lg border border-gray-100
            animate-fade-in pointer-events-none
            max-w-[180px] text-center leading-snug
          "
        >
          Server is starting up. Click to wake it!
        </div>
      )}

      {/* Button */}
      <button
        onClick={wakeUp}
        disabled={waking}
        onMouseEnter={() => setShowTooltip(true)}
        onMouseLeave={() => setShowTooltip(false)}
        className="
          flex items-center gap-1.5 px-3 py-1.5
          bg-white/70 backdrop-blur-md
          border border-orange-200
          text-orange-500 text-xs font-medium
          rounded-full shadow-md
          hover:bg-orange-50 hover:border-orange-300
          transition-all duration-200
          disabled:opacity-60 disabled:cursor-not-allowed
        "
        style={{
          boxShadow: "0 2px 12px 0 rgba(251,146,60,0.15)",
        }}
      >
        {waking ? (
          <>
            <RefreshCw size={12} className="animate-spin" />
            Waking up…
          </>
        ) : (
          <>
            <WifiOff size={12} />
            Click here
          </>
        )}
      </button>
    </div>
  );
}
