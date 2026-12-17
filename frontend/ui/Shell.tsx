"use client";
import { useState, useEffect, useRef } from "react";
import { usePathname } from "next/navigation";
import {
  LogOut,
  PanelLeft,
  ChevronRight,
  Search,
  Moon,
  Sun,
  Sparkles,
  Menu,
  X,
  ArrowUpRight,
  ChevronDown,
} from "lucide-react";
import { groups, destinations } from "./navigation";

export default function Shell({ children }: { children: React.ReactNode }) {
  const path = usePathname() || "";
  const active = destinations.find(
    ([url]) => path === url || path.startsWith(url + "/"),
  );
  const [compact, setCompact] = useState(false);
  const [mobile, setMobile] = useState(false);
  const [dark, setDark] = useState(false);
  const [query, setQuery] = useState("");
  const search = useRef<HTMLDialogElement>(null);
  const menu = useRef<HTMLButtonElement>(null);
  const [mounted, setMounted] = useState(false);
  useEffect(() => {
    setCompact(localStorage.getItem("mc-nav") === "compact");
    setDark(localStorage.getItem("mc-theme") === "dark");
    setMounted(true);
    function key(e: KeyboardEvent) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        search.current?.showModal();
      }
      if (e.key === "Escape") {
        setMobile(false);
        menu.current?.focus();
      }
    }
    document.addEventListener("keydown", key);
    return () => document.removeEventListener("keydown", key);
  }, []);
  if (path === "/login") return <>{children}</>;
  const matches = destinations.filter(([url, label]) =>
    (url + " " + label).toLowerCase().includes(query.trim().toLowerCase()),
  );
  return (
    <div
      className={
        "studio" +
        (compact ? " compact" : "") +
        (mobile ? " mobile-open" : "") +
        (dark ? " night" : "")
      }
    >
      {mobile && (
        <button
          aria-label="Close navigation"
          className="veil"
          onClick={() => setMobile(false)}
        />
      )}
      <aside className="rail" aria-label="Workspace navigation">
        <div className="brand">
          <a href="/dashboard" aria-label="MC STAP home">
            <svg
              width="34"
              height="36"
              viewBox="0 0 36 36"
              fill="none"
              aria-hidden="true"
            >
              <path d="M2 9 18 1l16 8-16 8z" fill="#8bcaff" />
              <path d="M2 14l16 8 16-8v7l-16 8-16-8z" fill="#398aff" />
              <path d="M2 25l16 8 16-8" stroke="#69dded" strokeWidth="4" />
            </svg>
            <span>
              MC STAP<small>SAP Test Automation</small>
            </span>
          </a>
          <button
            className="phone-only"
            onClick={() => setMobile(false)}
            aria-label="Close menu"
          >
            <X />
          </button>
        </div>
        <nav>
          {groups.map(({ name, links }, i) => {
            const inside = links.some(([url]) => url === active?.[0]);
            const list = links.map(([url, label, Icon]) => (
              <a
                key={url}
                href={url}
                title={label}
                aria-current={url === active?.[0] ? "page" : undefined}
              >
                <Icon />
                <span>{label}</span>
              </a>
            ));
            return (
              <section key={name}>
                {i < 3 || compact ? (
                  <>
                    <h3>{name}</h3>
                    {list}
                  </>
                ) : (
                  <details open={inside}>
                    <summary>
                      {name}
                      <ChevronDown />
                    </summary>
                    {list}
                  </details>
                )}
              </section>
            );
          })}
        </nav>
        <a className="assistant-link" href="/ai-assistant" title="AI Assistant">
          <Sparkles />
          <span>AI Assistant</span>
          <ArrowUpRight />
        </a>
      </aside>
      <div className="stage">
        <header className="mast">
          <button
            ref={menu}
            className="phone-only"
            aria-expanded={mobile}
            aria-label="Open navigation"
            onClick={() => setMobile(true)}
          >
            <Menu />
          </button>
          <button
            className="desktop-only"
            aria-label="Toggle sidebar"
            title="Toggle sidebar"
            onClick={() => {
              localStorage.setItem("mc-nav", compact ? "full" : "compact");
              setCompact(!compact);
            }}
          >
            <PanelLeft />
          </button>
          <div className="crumb">
            <a href="/dashboard">Workspace</a>
            <ChevronRight />
            <strong>{active?.[1] || "Automation"}</strong>
          </div>
          <button
            className="find"
            aria-label="Search modules"
            onClick={() => search.current?.showModal()}
          >
            <Search />
            <span>Search modules</span>
            <kbd>Ctrl K</kbd>
          </button>
          <button
            aria-label="Toggle theme"
            title={dark ? "Light mode" : "Dark mode"}
            onClick={() => {
              localStorage.setItem("mc-theme", dark ? "light" : "dark");
              setDark(!dark);
            }}
          >
            {dark ? <Sun /> : <Moon />}
          </button>
          <form action="/auth/logout" method="post">
            <button className="logout" aria-label="Sign out" title="Sign out">
              <LogOut />
              <span>Sign out</span>
            </button>
          </form>
        </header>
        <div
          className={"content " + (path === "/dashboard" ? "home" : "module")}
          data-ready={mounted}
        >
          {children}
        </div>
      </div>
      <dialog
        className="finder"
        ref={search}
        aria-label="Find a module"
        onClose={() => setQuery("")}
        onClick={(e) => {
          if (e.target === search.current) search.current.close();
        }}
      >
        <div>
          <div className="finder-input">
            <Search />
            <input
              autoFocus
              aria-label="Module name"
              placeholder="Find a module"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && matches.length)
                  location.assign(matches[0][0]);
              }}
            />
            <button
              aria-label="Close search"
              onClick={() => search.current?.close()}
            >
              <X />
            </button>
          </div>
          <div className="matches">
            {matches.map(([url, label, Icon]) => (
              <a href={url} key={url}>
                <Icon />
                {label}
                <ChevronRight />
              </a>
            ))}
            {!matches.length && <p>No matching modules</p>}
          </div>
        </div>
      </dialog>
    </div>
  );
}
