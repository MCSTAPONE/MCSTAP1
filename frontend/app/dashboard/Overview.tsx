"use client";
import { useState } from "react";
import {
  Activity,
  ArrowRight,
  ArrowUpRight,
  CircleCheck,
  CircleX,
  Clock3,
  Loader,
  Plus,
  RefreshCw,
  Unplug,
  Layers,
  FileChartColumn,
  Workflow,
  CodeXml,
  Database,
  ClipboardList,
} from "lucide-react";
import { groups } from "../../ui/navigation";
import ExecutionChart from "./ExecutionChart";

export type Dashboard = {
  total_executions: number;
  success_count: number;
  failed_count: number;
  running_count: number;
  avg_runtime: number;
  latest_execution: [number, string, string, number | null] | null;
};

function StackArt() {
  return (
    <svg
      className="stack-art"
      viewBox="0 0 500 200"
      fill="none"
      aria-hidden="true"
    >
      <defs>
        <linearGradient id="plate" x1="0" y1="0" x2="1" y2="1">
          <stop stopColor="#fff" />
          <stop offset="1" stopColor="#91daff" />
        </linearGradient>
        <linearGradient id="edge">
          <stop stopColor="#7deafa" />
          <stop offset=".5" stopColor="#4399ff" />
          <stop offset="1" stopColor="#0955ca" />
        </linearGradient>
        <pattern id="grid" width="80" height="40" patternUnits="userSpaceOnUse">
          <path
            d="M0 20L40 0l40 20-40 20z"
            stroke="#bfeaff"
            strokeOpacity=".18"
          />
        </pattern>
        <path
          id="chip"
          d="M-83 0Q-91-5-83-9L-9-46Q0-50 9-46L83-9Q91-5 83 0L9 37Q0 41-9 37Z"
        />
      </defs>
      <path fill="url(#grid)" d="M0 0h500v200H0z" />
      <g stroke="#98eaff" opacity=".76">
        <path d="M0 40l108 54 47-24 115 58 116-58 37 19 86-43M78 210l192-96 156 78M390-4l-75 38v44M132 2l62 31v32M380 125l70 35 50-25" />
      </g>
      <g fill="#acfaff">
        {[
          [108, 94],
          [423, 89],
          [450, 160],
          [194, 65],
          [147, 176],
          [380, 125],
          [315, 34],
        ].map(([x, y]) => (
          <circle key={x} cx={x} cy={y} r="3" />
        ))}
      </g>
      {[148, 115, 82].map((y, i) => (
        <g key={y} transform={"translate(270 " + y + ")"}>
          <use href="#chip" y="9" fill="url(#edge)" />
          <use
            href="#chip"
            fill={i === 2 ? "url(#plate)" : "#438dff"}
            stroke="#a7efff"
            strokeWidth="1.5"
          />
          <path d="M-60 0L0-30 60 0 0 30Z" stroke="#fff" opacity=".4" />
        </g>
      ))}
      <path
        d="M243 76l21 11 36-22"
        stroke="#0962d7"
        strokeWidth="9"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}
export default function Overview({ data }: { data: Dashboard | null }) {
  const [category, setCategory] = useState(1);
  const last = data?.latest_execution;
  const metrics = [
    { name: "Total executions", value: data?.total_executions, Icon: Activity },
    { name: "Successful", value: data?.success_count, Icon: CircleCheck },
    { name: "Failed", value: data?.failed_count, Icon: CircleX },
    { name: "Running", value: data?.running_count, Icon: Loader },
    { name: "Avg. runtime", value: data?.avg_runtime, Icon: Clock3 },
  ];
  const quick = [
    { url: "/test-plan", name: "Test plans", Icon: ClipboardList },
    { url: "/script-studio", name: "Script Studio", Icon: CodeXml },
    { url: "/flow-library", name: "Flow library", Icon: Workflow },
    { url: "/tdc", name: "Test data", Icon: Database },
    { url: "/reports", name: "Reports", Icon: FileChartColumn },
  ];
  return (
    <>
      <section className="hero">
        <StackArt />
        <div className="intro">
          <div className="eyebrow">
            <Layers size={15} /> SAP TEST AUTOMATION
          </div>
          <h1>Automation overview</h1>
          <div className="hero-actions">
            <a href="/test-cases#new-case">
              <Plus />
              New test case
            </a>
            <a href="/executions">
              Execution history <ArrowRight />
            </a>
          </div>
        </div>
      </section>
      {data ? (
        <>
          <div className="block-title">
            <h2>Execution analytics</h2>
            <button onClick={() => location.reload()}>
              <RefreshCw />
              Refresh
            </button>
          </div>
          <section className="metrics">
            {metrics.map(({ name, value, Icon }) => (
              <div key={name}>
                <i>
                  <Icon />
                </i>
                <span>{name}</span>
                <strong>
                  {value ?? "�"}
                  {name === "Avg. runtime" && <small> sec</small>}
                </strong>
              </div>
            ))}
          </section>
          <section className="analytics">
            <div className="panel">
              <h3>Execution status</h3>
              <ExecutionChart
                success={data.success_count}
                failed={data.failed_count}
                running={data.running_count}
                total={data.total_executions}
              />
            </div>
            <div className="panel">
              <h3>Latest execution</h3>
              {last ? (
                <>
                  <div className="latest">
                    <strong>#{last[0]}</strong>
                    <span
                      className={
                        "status-badge status-" + String(last[2]).toLowerCase()
                      }
                    >
                      {last[2]}
                    </span>
                  </div>
                  <div className="last-meta">
                    <span>
                      Test case <b>{last[1]}</b>
                    </span>
                    <span>
                      Duration <b>{last[3] == null ? "�" : last[3] + " sec"}</b>
                    </span>
                  </div>
                  <a className="text-link" href={"/executions/" + last[0]}>
                    View execution details <ArrowRight />
                  </a>
                </>
              ) : (
                <p>No execution history available.</p>
              )}
            </div>
          </section>
        </>
      ) : (
        <div className="offline" role="status">
          <Unplug />
          <div>
            <strong>Execution data unavailable</strong>
            <span>
              Check the FastAPI and PostgreSQL connection to load analytics.
            </span>
          </div>
          <button onClick={() => location.reload()}>
            <RefreshCw />
            Retry
          </button>
        </div>
      )}
      <div className="block-title">
        <h2>Quick access</h2>
      </div>
      <div className="quick">
        {quick.map(({ name, url, Icon }) => (
          <a key={url} href={url}>
            <i>
              <Icon />
            </i>
            {name}
            <ArrowUpRight />
          </a>
        ))}
      </div>
      <div className="block-title">
        <h2>Explore modules</h2>
      </div>
      <section className="catalog panel">
        <div className="categories">
          {groups.map(({ name }, i) => (
            <button
              key={name}
              aria-pressed={category === i}
              onClick={() => setCategory(i)}
            >
              {name}
            </button>
          ))}
        </div>
        <div className="module-list">
          {groups[category].links.map(([url, label, Icon]) => (
            <a key={url} href={url}>
              <Icon />
              {label}
              <ArrowRight />
            </a>
          ))}
        </div>
      </section>
    </>
  );
}
