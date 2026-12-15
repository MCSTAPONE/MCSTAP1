"use client"
import {useRef, useEffect} from "react"
import Chart from "chart.js/auto"

export default function ExecutionChart({success, failed, running}: {
  success: number, failed: number, running: number
}) {
  const canvas = useRef<HTMLCanvasElement>(null)
  useEffect(() => {
    const chart = new Chart(canvas.current!, {
      type: "doughnut",
      data: {
        labels: ["Successful", "Failed", "Running"],
        datasets: [{
          data: [success, failed, running],
          backgroundColor: ["#22c55e", "#ef4444", "#f59e0b"],
          borderColor: "white", borderWidth: 2, hoverOffset: 8
        }]
      },
      options: { maintainAspectRatio: false, plugins: {
        legend: {position: "bottom", labels: {padding: 12, font: {size: 12}}}
      }}
    })
    return () => chart.destroy()
  }, [success, failed, running])
  return <canvas ref={canvas} id="executionChart" aria-label="Execution status" />
}
