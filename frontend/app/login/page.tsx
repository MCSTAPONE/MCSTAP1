"use client";
import { useEffect, useState } from "react";
import {
  Layers,
  UserRound,
  LockKeyhole,
  Eye,
  EyeOff,
  ArrowRight,
} from "lucide-react";

export default function Login() {
  const [show, setShow] = useState(false);
  const [invalid, setInvalid] = useState(false);
  useEffect(
    () => setInvalid(new URLSearchParams(location.search).has("error")),
    [],
  );
  return (
    <main className="signin">
      <form method="post" action="/auth/login">
        <div className="signin-brand">
          <Layers />
          MC STAP
        </div>
        <h1>Sign in</h1>
        <p>SAP Test Automation</p>
        {invalid && <div role="alert">Incorrect username or password.</div>}
        <label htmlFor="username">Username</label>
        <div className="credential">
          <UserRound />
          <input
            id="username"
            name="username"
            autoComplete="username"
            required
            autoFocus
          />
        </div>
        <label htmlFor="password">Password</label>
        <div className="credential">
          <LockKeyhole />
          <input
            id="password"
            name="password"
            type={show ? "text" : "password"}
            autoComplete="current-password"
            required
          />
          <button
            type="button"
            aria-label={show ? "Hide password" : "Show password"}
            onClick={() => setShow(!show)}
          >
            {show ? <EyeOff /> : <Eye />}
          </button>
        </div>
        <button type="submit">
          Sign in <ArrowRight />
        </button>
      </form>
    </main>
  );
}
