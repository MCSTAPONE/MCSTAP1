import Head from "next/head";
import { Fragment, useState } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/ai-assistant");
export default function Page({ data, errorMessage }: PageProps) {
  const { answer, history } = data;
  const [question, setQuestion] = useState("");
  if (errorMessage)
    return (
      <main>
        <p role="alert">{errorMessage}</p>
        <a href="/dashboard">Dashboard</a>
      </main>
    );
  return (
    <>
      <Head>
        <title>AI Assistant</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">AI Assistant</div>
      <a href="/dashboard" className="back-btn">
        ← Dashboard
      </a>
      <div style={{ display: "flex", gap: "20px", padding: "20px" }}>
        <div
          style={{
            width: "280px",
            background: "white",
            border: "1px solid #ddd",
            padding: "15px",
            borderRadius: "8px",
            height: "fit-content",
          }}
        >
          <h3>🕒 Recent Commands</h3>
          {history?.length ? (
            <>
              {(history ?? []).length
                ? (history ?? []).map((item: any, index: number) => (
                    <Fragment key={index}>
                      <div
                        style={{
                          padding: "8px",
                          borderBottom: "1px solid #eee",
                          cursor: "pointer",
                        }}
                        onClick={() => setQuestion(item)}
                      >
                        {item}
                      </div>
                    </Fragment>
                  ))
                : null}
            </>
          ) : (
            <>
              <div>No history available</div>
            </>
          )}
          <br />
          <h3>⭐ Suggested Commands</h3>
          <div
            style={{ cursor: "pointer", padding: "6px" }}
            onClick={() => setQuestion("What Should We Automate Next?")}
          >
            What Should We Automate Next?
          </div>
          <div
            style={{ cursor: "pointer", padding: "6px" }}
            onClick={() => setQuestion("Top Automation Opportunities")}
          >
            Top Automation Opportunities
          </div>
          <div
            style={{ cursor: "pointer", padding: "6px" }}
            onClick={() =>
              setQuestion("Build Test Strategy For Purchase Order")
            }
          >
            Build Test Strategy For Purchase Order
          </div>
          <div
            style={{ cursor: "pointer", padding: "6px" }}
            onClick={() => setQuestion("Build Test Plan For Purchase Order")}
          >
            Build Test Plan For Purchase Order
          </div>
          <div
            style={{ cursor: "pointer", padding: "6px" }}
            onClick={() =>
              setQuestion("Show Process Dependencies For Purchase Order")
            }
          >
            Show Process Dependencies For Purchase Order
          </div>
        </div>
        <div className="table-container" style={{ flex: "1" }}>
          <h2>MC STAP AI Assistant</h2>
          <p>Ask questions about:</p>
          <ul>
            <li>Repository Assets</li>
            <li>Business Flows</li>
            <li>Test Cases</li>
            <li>Coverage Analysis</li>
            <li>Risk Analysis</li>
            <li>Build Test Plan</li>
            <li>Build Test Strategy</li>
            <li>Build Test Document</li>
          </ul>
          <form method="post">
            <textarea
              name="question"
              rows={6}
              style={{ width: "100%" }}
              placeholder="Example: Show all CO repository assets"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              onKeyDown={(e) => {
                if (
                  e.key === "Enter" &&
                  !e.shiftKey &&
                  !e.nativeEvent.isComposing
                ) {
                  e.preventDefault();
                  e.currentTarget.form?.requestSubmit();
                }
              }}
            ></textarea>
            <button type="submit" className="back-btn">
              Ask AI
            </button>
            <br />
            <br />
          </form>
          {answer ? (
            <>
              <br />
              <br />
              <div className="card">
                <h3>AI Response</h3>
                <pre>
                  {typeof answer === "object" ? JSON.stringify(answer) : answer}
                </pre>
              </div>
            </>
          ) : null}
        </div>
      </div>
    </>
  );
}
