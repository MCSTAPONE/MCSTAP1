"use client";
import { useRef, useEffect, useState } from "react";
import Chart from "chart.js/auto";

export default function ExecutionChart({
  success,
  failed,
  running,
  total,
}: {
  success: number;
  failed: number;
  running: number;
  total: number;
}) {
  const canvas = useRef<HTMLCanvasElement>(null);
  const [hidden, setHidden] = useState<number[]>([]);
  const counts = [success, failed, running];
  const labels = ["Successful", "Failed", "Running"];
  const colors = ["#11ad83", "#f36272", "#5486fa"];
  const other = total - success - failed - running;
  if (other > 0) {
    counts.push(other);
    labels.push("Other");
    colors.push("#a1adbf");
  }
  useEffect(() => {
    const chart = new Chart(canvas.current!, {
      type: "doughnut",
      data: {
        labels,
        datasets: [
          {
            data: counts.map((n, i) => (hidden.includes(i) ? 0 : n)),
            backgroundColor: colors,
            borderWidth: 0,
            spacing: 2,
            hoverOffset: 5,
          },
        ],
      },
      options: {
        cutout: "78%",
        animation: false,
        plugins: { legend: { display: false } },
      },
    });
    return () => chart.destroy();
  }, [success, failed, running, total, hidden]);
  return (
    <div className="distribution">
      <div className="ring">
        <canvas ref={canvas} aria-label="Execution status distribution" />
        <strong>
          {counts.reduce((a, n, i) => (hidden.includes(i) ? a : a + n), 0)}
        </strong>
      </div>
      <div>
        {labels.map((label, i) => (
          <button
            key={label}
            aria-pressed={!hidden.includes(i)}
            onClick={() =>
              setHidden(
                hidden.includes(i)
                  ? hidden.filter((v) => v !== i)
                  : [...hidden, i],
              )
            }
          >
            <span style={{ backgroundColor: colors[i] }} />
            {label}
            <b>{counts[i]}</b>
          </button>
        ))}
      </div>
    </div>
  );
}
